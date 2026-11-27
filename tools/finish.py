from pathlib import Path
import json,shutil,hashlib,html
R=Path(__file__).resolve().parents[1];D=R/'dist'
p=R/'tools/build.py';s=p.read_text()
s=s.replace("('Открываем силуэт',3,6,48,", "('Открываем силуэт',3,6,108.1,")
s=s.replace("(170,80,500,350)","(25,190,690,470)").replace("(130,30,520,350)","(120,110,600,660)").replace("(140,20,500,350)","(0,170,460,410)").replace("(120,70,560,330)","(70,310,620,400)").replace("(0,760,720,500)","(0,600,720,600)").replace("(100,15,550,350)","(60,240,660,670)").replace("24,28,90.5,","24,28,53.5,").replace("[(140,390,440,260),(160,680,420,250)]","[(300,300,310,120),(340,560,220,160)]")
s=s.replace("Взять брендированную коробку либо наклеить готовый логотип из комплекта печати.","Взять готовую брендированную коробку. Печатный логотип для этой сцены не требуется.")
s=s.replace("Слитки золота и последний айфон — это, безусловно, круто. Но вы видели мою полку с лимитками?", "слитки золота и последний айфон это безусловно круто, но попробуйте попросить лимитные фигурки на эту же сумму )) после закрытия тиража на вторичке вырастают в цене в 2–3 раза")
s=s.replace("note='Предложена короткая редакция титра. Исходник с утверждением о росте цены в 2–3 раза сохранён в материалах смены, это утверждение требует подтверждения для конкретных товаров.'", "note='Исходный титр сохранён. Предложение для более короткого монтажа: «Слитки золота и последний айфон — это, безусловно, круто. Но вы видели мою полку с лимитками?» Эта версия не обещает рост цены у любой фигурки.'")
# Separate visual for each of the two heads.
s=s.replace("add('ranni','Ranni the Witch", "f[2]['visuals'].append(src('b',74.1,'Вторая голова — ответный портрет', 'Сохранить высоту глаза и крупность первого портрета. Снять вариант с подмигиванием.', 'Отличие выражений видно. Глаза находятся на одной высоте при склейке.',crop=(60,240,660,670)))\nadd('ranni','Ranni the Witch")
# Two separate compositions for accessory layout.
s=s.replace("add('sylus','Sylus", "f[7]['visuals'].append(src('a',168.2,'Аксессуары — низкая деталь', 'Камера у основания. Миниатюрный пистолет, плётка и перья разложены рядом с обувью. Этот стоп показывает уровень базы, готовую раскладку собираем перед дублем.', 'Низкая камера выделяет аксессуары, обувь и фактуру базы. Рука вышла из кадра, каждый предмет виден.'))\nadd('sylus','Sylus")
# Harmonize repetition text without changing dialogue or actions.
s=s.replace("videos.append(v)\n\nsource=", """def relight(value):
  if isinstance(value,dict):return {k:relight(x) for k,x in value.items()}
  if isinstance(value,list):return [relight(x) for x in value]
  if isinstance(value,str):
   return value.replace('5000–5600','5600–6000').replace('5200 К','5600 К').replace('Тёплое студийное освещение, верхний свет приглушён.',light).replace('Свет в комнате полностью выключен','Для эффекта темноты затемнить фон в монтаже, рабочие источники остаются включены').replace('Свет в комнате гаснет','В монтаже фон затемняется').replace('свет в комнате выключен','эффект темноты создан в монтаже').replace('Свет выключен','Эффект темноты в монтаже').replace('Тёмная комната','Фон затемнён в монтаже')
  return value
 v=relight(v)
 videos.append(v)

source=""")
p.write_text(s)
# UI adaptation, preserving established visual design.
p=D/'app.js';s=p.read_text().replace('20.11','28.11').replace('5000–5600','5600–6000').replace('5200 К','5600 К')
s=s.replace("['makima-08','Макима']", "['sylus-02','Sylus']").replace("['favorite-02','Диалоги']", "['stars-02','5 звёзд']").replace("['reze-07','Резе']", "['ranni-02','Ranni']").replace("['mitsuri','reze','makima']", "['sylus','ranni']")
s=s.replace("Нейтральный белый 5600–6000 К", "Светлый холодный белый 5600–6000 К")
s=s.replace("'Реквизит и печать'", "'Реквизит'")
s=s.replace("'Общие отметки синхронизированы'", "'Отметки сохранены на этом Mac · общие для открытых вкладок'")
s=s.replace("'<div id=\"video-content\">' + content", "(video.productUrl ? '<div class=\"product-link\">' + external(video.productUrl, video.id === 'sylus' ? 'Товар в YumeGram' : 'Whalesong Studio · каталог для сверки') + '</div>' : '') + '<div id=\"video-content\">' + content")
s=s.replace("(edit.length ? '<section", "(plan.pending?.length ? '<section class=\"section pending\"><div class=\"section-head\"><div><h2>Ещё два сценария</h2><p>Добавим после получения. В готовность смены пока не входят.</p></div></div><div class=\"prop-list\">' + plan.pending.map(title => '<article class=\"prop\"><span class=\"eyebrow\">Ожидает сценария</span><h3>' + escape(title) + '</h3></article>').join('') + '</div></section>' : '') + (edit.length ? '<section")
# Source file for every supplied script.
s=s.replace("'<div class=\"script-text\">' + escape(video.script)", "(video.originalFile ? '<p>' + link(video.originalFile, 'Скачать исходный сценарий .docx') + '</p>' : '') + '<div class=\"script-text\">' + escape(video.script)")
p.write_text(s)
p=D/'index.html';p.write_text(p.read_text().replace('20.11','28.11').replace('20 / 11','28 / 11').replace('?v=2','?v=2811').replace('?v=3','?v=2811'))
p=D/'checklist-sync.js';s=p.read_text().replace('yumegram-shoot-2011-shared-v1','yumegram-shoot-2811-local-v1')
s=s.replace("location.hostname === '127.0.0.1' ? '/api/checklists' : 'https://yumegram-shoot-0711-checklists.rodionproverka393682.chatgpt.site/api/checklists'", "'/api/checklists'")
s=s.replace('edits.map(edit => ({...edit, key: location.hostname === "127.0.0.1" ? edit.key : "2011-" + edit.key}))','edits.map(({id,key,checked}) => ({id,key,checked}))')
s=s.replace('snapshot = {...next, checked: location.hostname === "127.0.0.1" ? next.checked : next.checked.filter(key => key.startsWith("2011-")).map(key => key.slice(5))};','snapshot = next;')
p.write_text(s)
p=R/'serve.py';p.write_text(p.read_text().replace('default=8780','default=8781'))
(R/'sources/videos').mkdir(exist_ok=True)
for key,name in [('a','video_2026-11-27_17-59-27.mp4'),('b','video_2026-11-27_17-46-46.mp4')]:shutil.copy2(Path('/Users/qerg/Downloads')/name,R/f'sources/videos/{key}.mp4')
(R/'sources/videos.json').write_text(json.dumps([dict(id=k,file=f'sources/videos/{k}.mp4') for k in ['a','b']]))
# Exact generation prompt and immutable source hashes.
p=R/'sources/generations/prompt.json';data=json.loads(p.read_text());data['outputFile']='new-grid.png';data['outputSha256']=hashlib.sha256((p.parent/'new-grid.png').read_bytes()).hexdigest();data['referenceHashes']={q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in (R/'sources/references').glob('room-*.png')};data['tool']='image_gen.imagegen';p.write_text(json.dumps(data,ensure_ascii=False,indent=2))
print('UI and data prepared')
