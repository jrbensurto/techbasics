from pathlib import Path
from bs4 import BeautifulSoup as B
import json,re,html
root=Path(__file__).resolve().parent.parent; src=root/'source'; g=root/'guides';g.mkdir(exist_ok=True)
a=(src/'app.js').read_text();d=(src/'data.js').read_text();t=B((src/'template.html').read_text(),'html.parser'); course=json.loads(re.search(r'const COURSE=(\[.*?\]);',a).group(1));parts=json.loads(re.search(r'const PARTS = (\[.*?\]);',d,re.S).group(1));images=json.loads(re.search(r'const IMAGES = (\{.*?\});',d).group(1));gloss=json.loads(re.search(r'const GLOSSARY=(\[.*?\]);',a).group(1)); e=html.escape
notes={'quiz':'Practice with ten randomized questions drawn from the selected difficulty level. Read the feedback after submitting; retry to reinforce weak areas. The course final assessment requires at least seven correct answers.','builder':'Select a purpose and budget, choose new or used components, and check CPU socket, memory type, power supply and physical clearance. Enter actual quotes when a reference price is unavailable. The course challenge requires SSD storage, at least 8 GB memory, working graphics, complete prices, no detected incompatibilities and a budget of ₱35,000. Prices are dated examples, not live quotes.','anatomy':'A desktop motherboard mounts on case standoffs. The CPU sits in its socket under the cooler, RAM fits in DIMM slots, and the graphics card usually sits in a PCIe slot. The power supply powers the components; case fans move air through the chassis. Storage can be mounted separately or in an M.2 slot. The interactive model illustrates a representative layout, not every case.'}
style='''*{box-sizing:border-box}body{margin:0;background:#f6f8fc;color:#172a42;font:17px/1.65 system-ui,sans-serif}header,footer{background:#11253f;color:white;padding:18px max(5vw,20px)}header a,footer a{color:#b8d8ff}main{max-width:1050px;margin:auto;padding:36px 22px}h1{font-size:clamp(28px,4vw,42px);line-height:1.2}h2,h3{line-height:1.3}a{color:#1257ae}a:focus-visible{outline:3px solid #165fc4;outline-offset:4px}header a:focus-visible,footer a:focus-visible{outline-color:#93c5fd}.button{display:inline-block;background:#165fc4;color:white;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:700}.panel,article{background:white;border:1px solid #dce5ef;border-radius:12px;padding:18px;margin:14px 0}table{border-collapse:collapse;min-width:100%;font-size:15px}td,th{border:1px solid #dce5ef;padding:9px;text-align:left;vertical-align:top}.table-scroll{overflow-x:auto}summary{font-weight:bold}figure{margin:0}.small{font-size:.9rem;color:#52657b}.thumb-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}.thumb-grid img{width:100%;height:auto;display:block}.thumb-grid h2{font-size:18px}.eyebrow{font-size:.85rem;font-weight:bold;color:#165fc4;text-transform:uppercase;letter-spacing:.08em}'''
(g/'guide.css').write_text(style)

seo={
 'start':('Computer Hardware Basics for Beginners','Learn hardware versus software, input, processing, output and storage with simple examples.'),
 'types':('Types of Computers and Their Uses','Compare desktop PCs, laptops, servers and other computer types to understand their purposes.'),
 'hardware':('Computer Parts and Their Functions','Explore 44 computer hardware topics, including internal components, storage and external peripherals.'),
 'anatomy':('Computer Anatomy: Inside a Desktop PC','Understand the placement and role of the motherboard, processor, RAM, GPU, storage and power supply.'),
 'gallery':('Computer Hardware Gallery and Illustrations','Identify common computer parts with visual examples and links to the interactive hardware gallery.'),
 'ports':('Computer Ports and Connectors Explained','Identify USB, HDMI, DisplayPort, Ethernet and other common ports and learn what they connect.'),
 'processors':('CPU Guide: Intel and AMD Processor Generations','Understand CPU model names, Intel and AMD processor families, generations and basic specifications.'),
 'graphics':('GPU Guide: Graphics Cards and Generations','Learn integrated and dedicated graphics, GPU families, generations, VRAM and performance basics.'),
 'glossary':('Computer Hardware Terms and Definitions','Review common computer hardware terms and specifications in a beginner-friendly glossary.'),
 'rankings':('CPU and GPU Benchmarks: 2026 Examples','Explore dated CPU and GPU benchmark examples and learn how to interpret performance comparisons.'),
 'comparisons':('Compare Computer Hardware Specifications','Compare processors and other computer specifications and learn which differences matter for your workload.'),
 'buying':('Computer Buying Guide for Beginners','Learn to choose a desktop or laptop, compare specifications and inspect new or second-hand hardware.'),
 'assembly':('How to Assemble a PC: Beginner Guide','Learn safe PC assembly, required tools, component installation and first-start checks.'),
 'maintenance':('Computer Maintenance Tips for Beginners','Learn safe cleaning, cooling, storage health, battery care and preventive computer maintenance.'),
 'troubleshooting':('Computer Hardware Troubleshooting Guide','Learn how to diagnose common PC startup, display, performance, storage and connection problems.'),
 'upgrade':('PC Upgrade Guide: What to Upgrade First','Identify performance bottlenecks and check compatibility before upgrading memory, storage, CPU or GPU.'),
 'quiz':('Computer Hardware Quiz for Students','Practice computer hardware knowledge with randomized questions and feedback at three difficulty levels.'),
 'builder':('PC Build Simulator Philippines: Beginner Guide','Plan a PC in Philippine pesos, compare new and used parts, check basic compatibility and calculate a budget.'),
 'roadmap':('Computer Hardware Learning Roadmap','Follow eight self-paced modules from computer fundamentals to assembly, troubleshooting and a PC build challenge.'),
 'index':('Computer Hardware Lessons for Beginners','Explore 18 computer hardware lessons across eight self-paced modules with practical examples and quizzes.')}
related={'start':['types','hardware','roadmap'],'types':['start','hardware','buying'],'hardware':['anatomy','gallery','ports'],'anatomy':['hardware','assembly','gallery'],'gallery':['hardware','ports','anatomy'],'ports':['hardware','troubleshooting','glossary'],'processors':['graphics','rankings','comparisons'],'graphics':['processors','rankings','builder'],'glossary':['hardware','processors','graphics'],'rankings':['processors','graphics','comparisons'],'comparisons':['rankings','buying','builder'],'buying':['builder','comparisons','upgrade'],'assembly':['anatomy','maintenance','builder'],'maintenance':['troubleshooting','upgrade','assembly'],'troubleshooting':['maintenance','ports','upgrade'],'upgrade':['maintenance','builder','comparisons'],'quiz':['roadmap','hardware','builder'],'builder':['buying','assembly','upgrade']}

def page(name,title,desc,body):
 key=Path(name).stem; title,desc=seo.get(key,(title,desc)); ogtype="website" if key=="index" else "article"
 if key in related:
  body+='<section class="panel"><h2>Related lessons</h2><ul>'+''.join(f'<li><a href="{k}.html">{e(seo[k][0])}</a></li>' for k in related[key])+'</ul></section>'
 (g/name).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | TechBasics</title><meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)} | TechBasics"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="{ogtype}"><link rel="stylesheet" href="guide.css"><link rel="icon" type="image/svg+xml" sizes="any" href="../favicon.svg"></head><body><header><a href="../index.html">TechBasics</a> · <a href="index.html">Lesson library</a></header><main>{body}</main><footer><a href="../index.html#learning-path">Interactive learning roadmap</a> · TechBasics educational reference</footer></body></html>',encoding='utf-8')
index='<h1>Computer hardware lesson library</h1><p>Explore the lessons below, or open the interactive course for demonstrations, quizzes and progress tracking.</p><p><a href="roadmap.html">See the complete learning roadmap</a></p>'
for i,m in enumerate(course):
 index+=f'<article><p class="eyebrow">Module {i+1} · Level {m["level"]}</p><h2>{e(m["title"])}</h2><p>{e(m["example"])}</p><ul>'
 for l in m['lessons']:
  k=l['id']; title=l['title'];index+=f'<li><a href="{k}.html">{e(title)}</a></li>'
  section=B(str(t.find('section',id=k)),'html.parser'); sec=section.section
  # Extract actual instructional prose and tables, omitting app-only controls and media.
  for el in list(sec.select('script,style,svg,figure,form,button,input,select,textarea,label,canvas,dialog,.generation-controls,.catalog-controls,.catalog-pager,.catalog-count,.pager,.photo-credit,.connector-status,.connector-credit,.eyebrow')):
   if el.parent:el.decompose()
  for el in sec.select('[hidden]'): el.attrs.pop('hidden',None)
  for el in sec.select('details'):el['open']=''
  for el in sec.select('a[href^="#"]'):el['href']='../index.html'+el['href']
  for el in sec.select('[id]'):el.attrs.pop('id',None)
  for el in sec.select('[style]'):el.attrs.pop('style',None)
  # Keep actual authored paragraphs, headings, lists and reference tables; do not expose empty interactive scaffolding.
  if k=='gallery':
   content='<p>These original diagrams are simplified visual references. Open the interactive gallery for credited online photographs.</p><div class="thumb-grid">'+''.join(f'<article><img width="300" height="200" loading="lazy" src="{e(images[p[2]],quote=True)}" alt="Illustration of {e(p[0],quote=True)}"><h2>{e(p[0])}</h2></article>' for p in parts)+'</div>'
  elif k=='hardware':
   content=''.join(f'<article><h2>{e(p[0])}</h2><p class="small">{e(p[1])}</p><p>{e(p[3])}</p><p><strong>What to look for:</strong> {e(p[4])}</p></article>' for p in parts)
  elif k=='glossary':content='<dl>'+''.join(f'<dt><strong>{e(x)}</strong></dt><dd>{e(y)}</dd>' for x,y in gloss)+'</dl>'
  elif k in notes:content=f'<p>{e(notes[k])}</p>'
  else:
   content='';
   for el in sec.find_all(['h3','h4','p','ul','ol','table']):
    if el.find_parent(['table','ul','ol']) or not el.get_text(strip=True):continue
    if el.name=='table':content+='<div class="table-scroll">'+str(el)+'</div>'
    else:content+=str(el)
  desc=f'{title}: a TechBasics computer hardware lesson in module {i+1}. {m["objectives"][0]}'
  body=f'<p class="eyebrow">Module {i+1} · {e(l["time"])}</p><h1>{e(seo[k][0])}</h1><p><a class="button" href="../index.html#{k}">Open interactive lesson →</a></p><h2>Learning objectives</h2><ul>'+''.join(f'<li>{e(x)}</li>' for x in m['objectives'])+f'</ul>{content}<article><h2>Worked example</h2><p>{e(m["example"])}</p></article><p><a href="index.html">All lessons</a> · <a href="../index.html#module-{i+1}">Module practice and knowledge check</a></p>'
  page(k+'.html',title,desc,body)
 index+='</ul></article>'
page('index.html','Computer hardware lesson library','Browse 18 computer hardware lessons across eight self-paced modules.',index)

roadmap='<h1>Computer Hardware Learning Roadmap</h1><p>Learn at your own pace with eight modules across three levels. Suggested total study time: 3–5 hours.</p><p><a class="button" href="../index.html#learning-path">Start the interactive roadmap →</a></p>'
for i,m in enumerate(course):
 roadmap+=f'<article><p class="eyebrow">Module {i+1} · Level {m["level"]}</p><h2>{e(m["title"])}</h2><h3>Learning objectives</h3><ul>'+''.join(f'<li>{e(x)}</li>' for x in m['objectives'])+'</ul><h3>Lessons</h3><ul>'+''.join(f'<li><a href="{l["id"]}.html">{e(l["title"])}</a> · {e(l["time"])}</li>' for l in m['lessons'])+f'</ul><p><a href="../index.html#module-{i+1}">Open module activities and mini-quiz →</a></p></article>'
page('roadmap.html','Learning roadmap','Eight computer hardware learning modules.',roadmap)
