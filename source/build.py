from pathlib import Path
p=Path(__file__).resolve().parent
(p.parent/'index.html').write_text((p/'template.html').read_text(encoding='utf-8').replace('/*CSS*/',(p/'style.css').read_text(encoding='utf-8')).replace('/*JS*/',(p/'data.js').read_text(encoding='utf-8')+'\n'+(p/'app.js').read_text(encoding='utf-8').replace('/* BUILD_CATALOG */','const BUILDS='+ (p/'build_catalog.json').read_text(encoding='utf-8')+';')),encoding='utf-8')
