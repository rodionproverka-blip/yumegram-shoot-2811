from pathlib import Path
import subprocess,json
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parents[1]
for key,name,duration in [('a','video_2026-11-27_17-59-27.mp4',210.75),('b','video_2026-11-27_17-46-46.mp4',144.5)]:
 src=Path('/Users/qerg/Downloads')/name
 sheet=Image.new('RGB',(1200,2160),'#222');d=ImageDraw.Draw(sheet)
 for i in range(36):
  t=i*(duration-.5)/35;p=root/'sources/analysis'/f'{key}-{i:02d}.png'
  subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(src),'-frames:v','1','-vf','scale=200:-2',str(p)],check=True)
  im=Image.open(p);im.thumbnail((195,330));x=i%6*200;y=i//6*360;sheet.paste(im,(x,y));d.text((x+4,y+335),f'{key} {t:.1f}',fill='white')
 sheet.save(root/'sources/analysis'/f'{key}-sheet.jpg')
