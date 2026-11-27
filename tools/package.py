from pathlib import Path
import json,shutil,html,hashlib
R=Path(__file__).resolve().parents[1];D=R/'dist'
p=D/'plan.js';plan=json.loads(p.read_text().split('=',1)[1].strip().rstrip(';'))
for i,v in enumerate(plan['videos'][2:],1):v['originalFile']=f'assets/scripts/original-{i}.docx'
plan['props']['phone']=['Смартфон для селфи, статуса заказа и фонарика','Зарядить, протереть камеру. Подготовить фронтальную съёмку, постановочный статус заказа без личных данных и фонарик для «Коллекционера Паши».']
plan['props']['turntable']=['Крутилка и метки положения','Плавные небольшие повороты. Перед раскладкой аксессуаров и сменой головы остановить. Проверить устойчивость каждой базы.']
plan['props']['censor']=['Небольшие накладки для Ренни','Если подходящих накладок нет, закрыть нужные участки непрозрачными масками в монтаже.']
plan['props']['censor-edit']=['Маски с отслеживанием движения','На общем плане Ренни и всех переходах проверить закрытие нужных участков покадрово.']
rv=next(v for v in plan['videos'] if v['id']=='ranni')
if 'censor-edit' not in rv['props']:rv['props'].append('censor-edit')
plan['propTypes']={'audio':'edit-graphic','gta-ui':'edit-graphic','dune-inserts':'archive','voice':'edit-graphic','censor-edit':'edit-graphic'}
plan['shared'][3][2]='Для «Третьей Дюны» и финала «Коллекционера Паши» проверить запись голоса и тишины. Товарные ролики и короткие скетчи собираются под музыку и монтажные звуки.'
for v in plan['videos'][:2]:
 if not v['setup'].startswith('Товарный музыкальный ролик'):v['setup']='Товарный музыкальный ролик, без реплик. Короткие склейки по биту, движения спокойные. '+v['setup']
 if not v['script'].startswith('Формат: товарный'):v['script']='Формат: товарный музыкальный ролик без реплик. Портретные акценты и склейки в бит; спокойные движения по 2–3 секунды в итоговом монтаже.\n\n'+v['script']
# Each visual caption is distinct and informative.
labels={'medicine':['Усталый селфи-портрет','Поворот к витрине'], 'investment':['Довольный селфи-портрет','Фигурка ближе к объективу'], 'stars':['Рука гостя у фигурки','Реакция Паши','Кадр под колесо выбора','Шаг и финальный стоп'], 'preorder':['Игра с геймпадом','Телефон — статус заказа','Реакция на перенос','Коробка YumeGram']}
for v in plan['videos']:
 if v['id'] in labels:
  for im,label in zip([im for f in v['frames'] for im in f['visuals']],labels[v['id']]):im['label']=label
 if v['id']=='stars':
  if 'Уровень розыска' not in v['frames'][1]['text']:v['frames'][1]['text']+=' Текст «Уровень розыска в квартире: максимальный ⭐⭐⭐⭐⭐».'

scene_names={'medicine':['Взрослый день','Дома ждёт коллекция'],'investment':['Своя версия инвестиций','Лимитка ближе'],'stars':['Рука гостя','Пять звёзд','Выбор коллекционера'],'preorder':['Наконец-то GTA','Снова перенос','В наличии в YumeGram']}
visual_checks={
 'medicine':['Лицо и выбранная витрина хорошо видны. До поворота сохранить 4 секунды усталого взгляда; большой палец ещё опущен.','Высота камеры сохраняется, полки открываются плавно. На финале одновременно видны улыбка, большой палец через плечо и коллекция.'],
 'investment':['В кадре лицо и полки, пустой рукой ещё не тянемся к предмету. Перед дублем снять пробу полного титра — текст помещается в безопасную зону.','Фигурка полностью на ладони под основанием. Автофокус успевает перейти на предмет, лицо остаётся узнаваемым, пальцы не закрывают детали.'],
 'stars':['Рука проходит перед тонкой деталью, останавливается до касания. Статуя и подставка остаются неподвижными на всём дубле.','Ледяной взгляд направлен к гостю. В правом верхнем углу остаётся место под пять звёзд; пауза реакции не обрезана.','Кисти и лицо остаются в кадре. Вокруг плеч есть место для колеса из четырёх иконок; записан чистый фон для наложения.','Шаг начинается из прежней позы. Выбор тапка уже показан, серый стоп и WASTED попадают на окончание шага.'],
 'preorder':['Геймпад или пустой хват видны целиком. Пальцы стабильны, между ладонями постоянное расстояние. Короткий взгляд на экран предшествует движению к телефону.','Статус «Дата релиза перенесена на следующий год» читается с телефона за секунду. В кадре нет реальных данных заказа.','Направление взгляда и положение телефона сохранены. Геймпад опускается на колени, при пустом хвате кисти двигаются как единый корпус.','Логотип YumeGram обращён к зрителю и не закрыт ладонью. Коробка стоит устойчиво; улыбка появляется с первой секунды после склейки.']}
for v in plan['videos']:
 if v['id'] not in scene_names:continue
 for f,new_name in zip(v['frames'],scene_names[v['id']]):
  v['script']=v['script'].replace(f['time']+' · '+f['title'],f['time']+' · '+new_name);f['title']=new_name
 for im,check in zip([im for f in v['frames'] for im in f['visuals']],visual_checks[v['id']]):im['check']=check
 if v['id']=='stars':
  v['frames'][2]['visuals'][1]['setup']='Та же камера и метка ног. После выбора иконки тапка Паша делает один шаг к объективу. Снять движение с секундой запаса до и после; финальный серый стоп делаем в монтаже.'
 if v['id']=='preorder':
  v['frames'][1]['visuals'][1]['setup']='Вернуться на средний план с первой метки. Паша держит телефон, медленно опускает геймпад или пустой хват на колени и замирает взглядом в стену. При ИИ-дорисовке сохранить форму и угол кистей.'
  v['frames'][0]['visuals'][0]['label']='Игра · реальный или воображаемый геймпад'

# New stable identifiers, independent of sorting/positions.
for v in plan['videos']:
 for i,f in enumerate(v['frames']):
  f['id']=f'{v["id"]}-scene-{i}'
  for j,im in enumerate(f['visuals']):im['id']=f'{v["id"]}-visual-{i}-{j}'
plan.pop('pending',None)
for v in plan['videos']:
 v.pop('note',None);v.pop('scriptSource',None)
p.write_text('window.SHOOT_PLAN = '+json.dumps(plan,ensure_ascii=False,indent=2)+';\n')
# Materials page is local and preserves all supplied source files.
escape=html.escape
scripts=''.join(f'<article class="prop"><h3>{escape(v["title"])}</h3><p>Прикреплённый исходник, без изменений.</p><a class="btn" href="{v["originalFile"]}" download>Скачать .docx</a><a class="btn" href="index.html#/video/{v["id"]}/frames">Открыть карту</a></article>' for v in plan['videos'][2:])
videos=''
for key,title,description in [('a','Sylus — YUNYU Studio · версия A','Зеркало только в коротком вступлении, наручник на одном запястье, закрытый конверт и раскладка аксессуаров.'),('b','Ranni the Witch — Whalesong Studio','Обе головы, временное крепление шляпы, кольцо, глаза, волосы и чёрно-золотое основание. Общий план с масками.')]:
 videos+=f'<article class="panel"><h2>{title}</h2><p>{description}</p><video controls preload="none" playsinline src="/media/{key}" style="width:100%;max-height:520px"></video><p class="muted">Полная запись с комментариями. В карте время у картинки указывает момент исходной записи.</p></article>'
body=f'''<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Материалы смены 28.11 · YumeGram</title><link rel="stylesheet" href="style.css?v=2811"><body><header class="masthead"><div class="mast-inner"><a class="brand" href="index.html">YUMEGRAM · 28.11</a><a class="btn" href="index.html">К съёмочной карте</a></div></header><main class="shell"><div class="page-head"><div class="eyebrow">Исходники и решения</div><h1>Материалы смены</h1><p class="page-intro">Сценарии и видео к съёмке 28.11.</p></div><section class="section"><h2>Две фигурки</h2><div class="setup-grid">{videos}</div><p class="note">Sylus сверён с <a href="https://yumegram.ru/catalog/mobilnye-igry/love-and-deepspace/sylus/sylus-ot-yunyu-studio-8968-01/" target="_blank" rel="noopener">карточкой YumeGram</a>. Ranni — с <a href="https://avol.sg/products/whale-song-studio-ranni" target="_blank" rel="noopener">каталогом Whalesong Studio</a>; точная карточка этого исполнения в YumeGram не найдена.</p></section><section class="section"><h2>Сценарии</h2><div class="prop-list">{scripts}</div></section><section class="panel"><h2>Что учтено</h2><p>Свет: три источника включены, слева 50–60%, белый CCT 5600–6000 К. WB по карте: холодный светлый образ при естественной покраске статуи и цвете кожи.</p><p>«Коллекционер Паша» и «Третья Дюна» повторены из прежних карт. Сцены и рисунки сохранены, свет приведён к этой смене. У «Дюны» оставлен подготовленный тайминг около 47 секунд для полного текста.</p><p>В «5 звёздах» хват тонкого клинка имитируется ракурсом и склейкой. В «Инвестициях» исходный титр сохранён; короткий альтернативный вариант указан как предложение. Оригинальный звук к «Лекарству» не приложен — дорожку нужно выбрать до записи.</p><p>Геймпад можно держать воображаемый и добавить через ИИ. Сохранить пустой хват и его положение на склейках.</p><p>Изображения новых скетчей сгенерированы по фотографиям Паши и комнаты. Точные промты, оригинальный лист, фото, контрольные суммы и привязки кадров находятся в sources/ и tools/ проекта.</p><p>Общие отметки этой локальной карты записываются в data/checklists.sqlite3. Карта 28.11 отделена от отметок прежних съёмок. Ничего не опубликовано.</p></section></main><footer class="footer shell">YUMEGRAM · 28.11</footer></body></html>'''
(D/'sources.html').write_text(body)
# Portable media copy paths for frame rebuilds.
p=R/'tools/build.py';s=p.read_text().replace("Path('/Users/qerg/Downloads/video_2026-11-27_17-59-27.mp4')","R/'sources/videos/a.mp4'").replace("Path('/Users/qerg/Downloads/video_2026-11-27_17-46-46.mp4')","R/'sources/videos/b.mp4'");p.write_text(s)
# Preserve provenance of reused approved visuals and all document sources.
provenance=json.loads((R/'sources/visual-manifest.json').read_text())
for v in plan['videos']:
 for f in v['frames']:
  for im in f['visuals']:
   if not any(x['output']==im['src'] for x in provenance):provenance.append(dict(video=v['id'],visual=im['id'],output=im['src'],reusedFrom='yumegram-shoot-'+('0711' if v['id']=='photo' else '2011')))
(R/'sources/visual-manifest.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2))
manifest=[dict(file=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted((D/'assets/scripts').glob('*.docx'))]
(R/'sources/document-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
(R/'README.md').write_text('''# YumeGram · съёмочная карта 28.11.2026

Съёмочная карта: 8 роликов. Сайт опубликован на GitHub Pages.

Запуск из этой папки:

```sh
python3 serve.py --port 8781
```

Открыть http://127.0.0.1:8781/ . Для просмотра видео нужен именно сервер, открытие index.html напрямую не поддерживается.

- dist/ — сайт, тексты сценариев и реквизит в dist/plan.js; исходные DOCX в dist/assets/scripts/.
- sources/videos/ — обе полные видеозаписи с комментариями, sources/text/ — извлечённый текст и автоматическая расшифровка с таймкодами.
- sources/references/ — фото Паши и комнаты и каталожные фото для определения статуй.
- sources/generations/ — точные промты, исходные результаты генерации и контрольные суммы.
- sources/visual-manifest.json — происхождение, таймкоды и кадрирование каждого изображения.
- tools/ — сборка и обработка. После tools/build.py выполнить tools/package.py; готовый dist/ самодостаточен с данным serve.py и sources/videos.json.
- data/checklists.sqlite3 — постоянная база общих отметок. Не удалять и не заменять при обновлении содержимого. Браузер хранит кэш и ещё не отправленные операции; сервер принимает операции идемпотентно.

Карта изолирована от чек-листов 07.11 и 20.11. Эта версия доступна только локально на Mac. Для совместного доступа с других устройств позднее понадобится отдельно настроенное размещение.

У «Раньше, чем твой предзаказ» допускается воображаемый геймпад с последующей ИИ-дорисовкой. В «Инвестициях» исходный титр оставлен, короткая версия указана отдельно. В «Лекарстве» исходный звук не был приложен.
''')
print('Sources and package saved')
