from pathlib import Path
import json,re,html
R=Path(__file__).resolve().parents[1];D=R/'dist'
p=R/'tools/build.py';s=p.read_text();s=s.replace(",pending=['Дополнительный сценарий 1','Дополнительный сценарий 2']",'');p.write_text(s)
p=D/'plan.js';plan=json.loads(p.read_text().split('=',1)[1].strip().rstrip(';'));plan.pop('pending',None)
for v in plan['videos']:
 v.pop('note',None);v.pop('scriptSource',None)
p.write_text('window.SHOOT_PLAN = '+json.dumps(plan,ensure_ascii=False,indent=2)+';\n')
p=D/'app.js';s=p.read_text();s=re.sub(r"\(plan\.pending\?\.length \?.*?: ''\) \+ (?=\(edit\.length)",'',s)
if '    const source = video.scriptSource' in s:
 a=s.index('    const source = video.scriptSource');b=s.index('    content = ',a);s=s[:a]+"    const source = '';\n"+s[b:]
s=s.replace("'Отметки сохранены на этом Mac · общие для открытых вкладок'","'Общие отметки сохранены'").replace("'Whalesong Studio · каталог для сверки'","'Страница товара'")
p.write_text(s)
# Keep packaging from restoring presentation-only service notes.
p=R/'tools/package.py';s=p.read_text();s=s.replace("p.write_text('window.SHOOT_PLAN = '","plan.pop('pending',None)\nfor v in plan['videos']:\n v.pop('note',None);v.pop('scriptSource',None)\np.write_text('window.SHOOT_PLAN = '")
s=s.replace('Шесть документов и два видео сохранены внутри проекта. Ещё два сценария ожидаются.','Сценарии и видео к съёмке 28.11.').replace('Локальная карта: 8 готовых роликов, 2 ожидают сценариев. Ничего не публикуется.','Съёмочная карта: 8 роликов. Сайт опубликован на GitHub Pages.')
p.write_text(s)
# Clean production materials page: only actual useful materials.
escape=html.escape
scripts=''.join(f'<article class="prop"><h3>{escape(v["title"])}</h3><a class="btn" href="{v["originalFile"]}" download>Скачать .docx</a><a class="btn" href="index.html#/video/{v["id"]}/frames">Открыть карту</a></article>' for v in plan['videos'][2:])
vids=''.join(f'<article class="panel"><h2>{title}</h2><video controls playsinline preload="none" src="assets/video/{key}.mp4" style="width:100%;max-height:520px"></video></article>' for key,title in [('a','Sylus'),('b','Ranni')])
(D/'sources.html').write_text(f'''<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Материалы смены · YumeGram</title><link rel="stylesheet" href="style.css?v=2811p1"><body><header class="masthead"><div class="mast-inner"><a class="brand" href="index.html">YUMEGRAM · 28.11</a><a class="btn" href="index.html">К съёмочной карте</a></div></header><main class="shell"><div class="page-head"><h1>Материалы смены</h1></div><section class="section"><h2>Видео фигурок</h2><div class="setup-grid">{vids}</div></section><section class="section"><h2>Документы сценариев</h2><div class="prop-list">{scripts}</div></section></main><footer class="footer shell">YUMEGRAM · 28.11</footer></body></html>''')
(D/'.nojekyll').touch()
p=D/'index.html';p.write_text(re.sub(r'\?v=2811(?:p[0-9]+)?', '?v=2811p2', p.read_text()))
p=R/'README.md';s=p.read_text().replace('Локальная карта: 8 готовых роликов, 2 ожидают сценариев. Ничего не публикуется.','Съёмочная карта 28.11: 8 роликов.\n\nСайт: https://rodionproverka-blip.github.io/yumegram-shoot-2811/');p.write_text(s)
print('Removed placeholders and production notes')
