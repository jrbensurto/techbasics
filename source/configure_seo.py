"""Prepare deployed SEO metadata. Cloudflare is the canonical public site."""
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import Element,SubElement,ElementTree,register_namespace
from html import escape
import argparse,re,json

parser=argparse.ArgumentParser()
parser.add_argument('site_url', help='HTTPS deployment URL (Cloudflare or GitHub backup)')
parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent)
args=parser.parse_args()
base=args.site_url.rstrip('/')+'/'
u=urlsplit(base)
if u.scheme!='https' or not u.netloc or u.query or u.fragment:parser.error('Use a valid HTTPS deployment URL.')
primary='https://techbasics.pages.dev/'
root=args.root
cloudflare=u.netloc=='techbasics.pages.dev'
paths=[root/'index.html',*sorted((root/'guides').glob('*.html'))]
ns='http://www.sitemaps.org/schemas/sitemap/0.9';register_namespace('',ns);s=Element('{'+ns+'}urlset')
def clean(rel):
    if rel=='index.html':return ''
    if rel=='guides/index.html':return 'guides/'
    return rel.removesuffix('.html')
def tag(n,v,prop=False):return f'<meta {"property" if prop else "name"}="{n}" content="{escape(v,quote=True)}">'
def ld(obj):return '<script type="application/ld+json" id="techbasics-seo">'+json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script>'
for p in paths:
    rel=p.relative_to(root).as_posix();url=primary+clean(rel);t=p.read_text(encoding='utf-8')
    t=re.sub(r'<link\b[^>]*\brel=["\']canonical["\'][^>]*>','',t,flags=re.I)
    t=re.sub(r'<meta\b[^>]*(?:property|name)="(?:og:(?:url|site_name|image(?::(?:width|height|alt))?)|twitter:(?:card|title|description|image))"[^>]*>','',t,flags=re.I)
    t=re.sub(r'<script\b[^>]*id="techbasics-seo"[^>]*>.*?</script>','',t,flags=re.S)
    # On Cloudflare, internal links match the canonical extensionless URLs.
    # Backup keeps file links so GitHub Pages and offline copies still work.
    if cloudflare:
        if rel=='index.html':
            t=re.sub(r'href="guides/([a-z-]+)\.html"',lambda m:'href="guides/'+('' if m[1]=='index' else m[1])+'"',t)
        else:
            t=t.replace('href="../index.html','href="../')
            t=re.sub(r'href="([a-z-]+)\.html"',lambda m:'href="'+('./' if m[1]=='index' else m[1])+'"',t)
    title=re.search(r'<title>(.*?)</title>',t,re.S).group(1)
    from html import unescape
    title=unescape(title)
    description=unescape(re.search(r'<meta name="description" content="([^"]*)"',t).group(1))
    img=primary+'guides/techbasics-social.png'
    extra=f'<link rel="canonical" href="{escape(url,quote=True)}">'+tag('og:url',url,True)+tag('og:site_name','TechBasics',True)+tag('og:image',img,True)+tag('og:image:width','1200',True)+tag('og:image:height','630',True)+tag('og:image:alt','TechBasics — Computer hardware made simple.',True)+tag('twitter:card','summary_large_image')+tag('twitter:title',title)+tag('twitter:description',description)+tag('twitter:image',img)
    if rel=='index.html':
        schema={'@context':'https://schema.org','@type':'WebSite','@id':primary+'#website','url':primary,'name':'TechBasics','alternateName':'TechBasics Hardware Learning Hub','description':description,'inLanguage':'en'}
    else:
        schema={'@context':'https://schema.org','@graph':[{'@type':'WebPage','@id':url+'#webpage','url':url,'name':title,'description':description,'isPartOf':{'@id':primary+'#website'},'inLanguage':'en'},{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'TechBasics','item':primary}]+([{'@type':'ListItem','position':2,'name':'Lesson library','item':primary+'guides/'}] if rel!='guides/index.html' else [])+[{'@type':'ListItem','position':2 if rel=='guides/index.html' else 3,'name':title.split(' | TechBasics')[0],'item':url}]}]}
    t=t.replace('</head>',extra+ld(schema)+'</head>',1);p.write_text(t,encoding='utf-8')
    SubElement(SubElement(s,'{'+ns+'}url'),'{'+ns+'}loc').text=url
ElementTree(s).write(root/'sitemap.xml',encoding='utf-8',xml_declaration=True)
# Generate an alternative Google-supported plain-text sitemap from the same URL set.
urls=[item.text for item in s.findall('{'+ns+'}url/{'+ns+'}loc')]
assert len(urls)==len(paths) and len(set(urls))==len(urls), 'Sitemap URLs missing or duplicated'
(root/'sitemap.txt').write_text('\n'.join(urls)+'\n',encoding='utf-8')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+primary+'sitemap.xml\nSitemap: '+primary+'sitemap.txt\n',encoding='utf-8')
# Avoid Cloudflare returning a successful homepage for missing URLs.
(root/'404.html').write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found | TechBasics</title><meta name="robots" content="noindex"><style>body{font:18px/1.6 system-ui,sans-serif;background:#11253f;color:white;max-width:650px;margin:12vh auto;padding:24px}a{color:#93c5fd}</style></head><body><h1>Page not found</h1><p>This lesson may have moved. Return to TechBasics or browse the lesson library.</p><p><a href="https://techbasics.pages.dev/">TechBasics home</a> · <a href="https://techbasics.pages.dev/guides/">Lesson library</a></p></body></html>''',encoding='utf-8')
print(f'Generated {len(paths)} canonical pages, XML/text sitemaps, robots.txt and 404 for {base}. Primary site: {primary}')

# Publish IndexNow ownership key on the canonical host only.
if cloudflare:
    (root/'d8f722c5ea9948fca565856cf9abf07e.txt').write_text('d8f722c5ea9948fca565856cf9abf07e',encoding='utf-8')
