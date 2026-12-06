from pathlib import Path
import sys,re,urllib.request
sys.path.insert(0,str(Path('work/pylibs').resolve()))
from PIL import Image, ImageOps
p=Path(r'P:\Users\asasa\Documents\Codex\2026-12-05\referenced-chatgpt-conversation-this-is-an\work\rafaela-claude')
public=p/'public'
dest=public/'site'/'assets'
for group in ['rafa','packs','art','fonts']: (dest/group).mkdir(parents=True,exist_ok=True)
def convert(src,target,cap,q=83):
 with Image.open(src) as f:
  im=ImageOps.exif_transpose(f)
  im.thumbnail((cap,cap),Image.Resampling.LANCZOS)
  im.convert('RGBA' if 'A' in im.getbands() else 'RGB').save(target,format='WEBP',quality=q,method=5)
content=p/'src/content.js'
source=p/'src/main.js'
text=content.read_text(encoding='utf-8')
main=source.read_text(encoding='utf-8')
for name in sorted(set(re.findall(r'\$\{A\}([^"\x60]+\.(?:jpg|webp))',text+main,re.I))):
 file=public/'assets'/'rafa'/name
 if not file.is_file(): print('MISSING',name); continue
 web=Path(name).stem+'.webp'
 convert(file,dest/'rafa'/web,1440)
 convert(file,dest/'rafa'/('album-'+web),440,79)
 text=text.replace('${A}'+name,'${A}'+web)
 main=main.replace('${A}'+name,'${A}'+web)
for name in ['paper-decorations','room-sprites','room-furniture','room-surfaces']:
 convert(public/'assets'/'packs'/(name+'.png'),dest/'packs'/(name+'.webp'),1600,90)
gen=Path(r'C:\Users\luiz\.codex\generated_images\01a24817-e8df-7f33-adfe-b61386fb2646')
convert(gen/'exec-c8a2a467-4eeb-499f-8e55-819ff3aa41dc.png',dest/'art'/'piquenique.webp',1440,87)
convert(gen/'exec-16b8a487-1e0f-48a9-97ba-ef6dd70b24cb.png',dest/'art'/'lirios.webp',850,84)
style=p/'src/styles/main.css'
stylesheet=style.read_text(encoding='utf-8')
stylesheet=re.sub(r"\.\./assets/packs/([a-z-]+)\.png",r"/assets/packs/\1.webp",stylesheet)
fonts=[]
for slug,query,family,weight in [('dm-sans','DM+Sans:wght@400..600','DM Sans','400 600'),('fraunces','Fraunces:opsz,wght@9..144,400..600','Fraunces','400 600'),('nanum-pen','Nanum+Pen+Script','Nanum Pen Script','400')]:
 req=urllib.request.Request('https://fonts.googleapis.com/css2?family='+query+'&display=swap',headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36'})
 try:
  with urllib.request.urlopen(req,timeout=12) as response: data=response.read().decode()
  url=re.findall(r'url\((https://[^)]+\.woff2)\)',data)[-1]
  with urllib.request.urlopen(url,timeout=12) as response: (dest/'fonts'/(slug+'.woff2')).write_bytes(response.read())
  fonts.append("@font-face{font-family:'"+family+"';font-style:normal;font-weight:"+weight+";font-display:swap;src:url('/assets/fonts/"+slug+".woff2') format('woff2')}")
  license_repo={'dm-sans':'dmsans','fraunces':'fraunces','nanum-pen':'nanumpenscript'}[slug]
  url='https://raw.githubusercontent.com/google/fonts/main/ofl/'+license_repo+'/OFL.txt'
  try:
   with urllib.request.urlopen(url,timeout=12) as response: (dest/'fonts'/(slug+'-OFL.txt')).write_bytes(response.read())
  except Exception as e:
   print('LICENSE',slug,e)
   fonts.pop()
   (dest/'fonts'/(slug+'.woff2')).unlink()
 except Exception as e: print('FONT',slug,e)
stylesheet=re.sub(r"^@import url\('[^']+'\);",'\n'.join(fonts)+'\n',stylesheet)
style.write_text(stylesheet,encoding='utf-8')
source.write_text(main,encoding='utf-8')
content.write_text(text,encoding='utf-8')
cfg=p/'vite.config.js'
cfg.write_text(cfg.read_text().replace("base: './',","base: './',\n  publicDir: 'public/site',").replace('open: true','open: false'),encoding='utf-8')
html=p/'index.html'
markup=html.read_text(encoding='utf-8')
markup=re.sub(r'    <script>\n.*?    </script>\n','',markup,flags=re.S)
markup=markup.replace('Para a Rafa — 600 dias','Para a Rafa').replace('#f5f0e8','#10182F').replace('#17324b','#10182F')
html.write_text(markup,encoding='utf-8')
