from pathlib import Path
import sys
sys.path.insert(0,str(Path('work/pylibs').resolve()))
from PIL import Image
p=Path(r'P:\Users\asasa\Documents\Codex\2026-12-05\referenced-chatgpt-conversation-this-is-an\work\rafaela-claude')
dest=p/'public/site/assets/packs'
with Image.open(p/'public/assets/packs/room-surfaces.png') as im:
 w,h=im.size
 for k,(label,x,y) in enumerate([('wall-blue',8,9),('wall-pink',180,9),('wall-sage',352,9),('floor-wood',8,179),('floor-blue',180,179),('floor-rose',352,179)]):
  tile=im.crop((round((x+2)/520*w),round((y+2)/346*h),round((x+158)/520*w),round((y+156)/346*h)))
  tile.thumbnail((360,360))
  tile.save(dest/(label+'.webp'),quality=86)
f=p/'src/main.js'
s=f.read_text(encoding='utf-8')
s=s.replace('<div class="gift-art" aria-hidden="true">','<div class="gift-art" aria-hidden="true"><img class="gift-lilies" src="DOLLAR{asset(\'assets/art/lirios.webp\')}" alt="" />')
s=s.replace('<figure class="memory-photo picnic-photo"><img src="DOLLAR{m.photo.src}" alt="DOLLAR{m.photo.alt}" loading="lazy" /><figcaption>DOLLAR{m.photo.tag}</figcaption></figure>','<figure class="memory-photo picnic-photo"><img src="DOLLAR{asset(\'assets/art/piquenique.webp\')}" width="1440" height="960" alt="Ilustração do piquenique, com o gato de papelão, brownie, uma aliança e o banco sob a lua" loading="lazy" /><figcaption>naquela noite, a lua estava enorme</figcaption></figure>')
s=s.replace('<figure class="rings-photo">','<figure class="rings-photo"><img class="ending-lilies" src="DOLLAR{asset(\'assets/art/lirios.webp\')}" alt="" loading="lazy" />')
s=s.replace('<img src="DOLLAR{photo.src}" alt="" loading="lazy" />','<img src="DOLLAR{photo.src.replace(A, A + \'album-\')}" alt="" loading="lazy" />')
s=s.replace('<strong class="counter" data-target="600">600</strong>','<strong class="counter" data-target="600" aria-hidden="true">600</strong><span class="visually-hidden">600</span>')
s=s.replace("const roomState = { details: [], furniture: [], wall: '', floor: '' }","const roomState = { details: [], furniture: [], wall: 'blue', floor: 'wood' }")
s=s.replace("track.file","track.file")
f.write_text(s.replace('DOLLAR',chr(36)),encoding='utf-8')
