"""Generate absolute canonicals and a valid sitemap for the real published site URL."""
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import Element,SubElement,ElementTree,register_namespace
from html import escape
import argparse,re
parser=argparse.ArgumentParser();parser.add_argument('site_url');parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent);args=parser.parse_args()
base=args.site_url.rstrip('/')+'/';u=urlsplit(base)
if u.scheme!='https' or not u.netloc or u.query or u.fragment:parser.error('Use your real HTTPS GitHub Pages URL, including repository path if any.')
root=args.root;paths=[root/'index.html',*sorted((root/'guides').glob('*.html'))];ns='http://www.sitemaps.org/schemas/sitemap/0.9';register_namespace('',ns);s=Element('{'+ns+'}urlset')
for p in paths:
 rel=p.relative_to(root).as_posix();url=base+('' if rel=='index.html' else rel);t=p.read_text(encoding='utf-8');t=re.sub(r'<link rel="canonical" href="[^"]*">','',t);t=t.replace('</head>',f'<link rel="canonical" href="{escape(url,quote=True)}"></head>',1);p.write_text(t,encoding='utf-8');SubElement(SubElement(s,'{'+ns+'}url'),'{'+ns+'}loc').text=url
ElementTree(s).write(root/'sitemap.xml',encoding='utf-8',xml_declaration=True)
print(f'Generated sitemap for {len(paths)} public pages at {base}')
