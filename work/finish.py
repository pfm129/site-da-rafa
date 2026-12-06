from pathlib import Path
import sys
sys.path.insert(0,str(Path('work/pylibs').resolve()))
from PIL import Image
p=Path(r'P:\Users\asasa\Documents\Codex\2026-12-05\referenced-chatgpt-conversation-this-is-an\work\rafaela-claude')
dest=p/'public/site/assets'
gen=Path(r'C:\Users\luiz\.codex\generated_images\01a24817-e8df-7f33-adfe-b61386fb2646')
for out,src in [('quebra-coco','2652afd8-8998-4918-bbff-49472f8efb94'),('piscina-chuva','2d7f75a8-2510-4d83-a74f-1f829d942056')]:
 with Image.open(gen/('exec-'+src+'.png')) as im:
  im.thumbnail((1300,900))
  im.save(dest/'art'/(out+'.webp'),quality=87)
with Image.open(gen/'exec-108a1134-cccd-4d3c-b3a0-e0aae3a4e206.png').convert('RGBA') as im:
 w,h=im.size
 for name,l,r in [('gato-preto',0,w//2),('golden',w//2,w)]:
  crop=im.crop((l,0,r,h))
  crop=crop.crop(crop.getchannel('A').point(lambda v:255 if v>32 else 0).getbbox())
  crop.thumbnail((200,150))
  crop.save(dest/'packs'/(name+'.webp'),lossless=True)
with Image.open(p/'public/assets/packs/room-furniture.png').convert('RGBA') as im:
 w,h=im.size
 for name,(l,t,r,b) in {'bed':(0,0,146,156),'desk':(154,0,308,157),'shelf':(310,0,445,162),'rug':(257,168,435,301),'plant':(599,164,719,311),'heart':(285,306,407,433),'chest':(574,301,720,442),'console':(268,450,421,573)}.items():
  crop=im.crop((round(l*w/720),round(t*h/574),round(r*w/720),round(b*h/574)))
  crop=crop.crop(crop.getchannel('A').point(lambda v:255 if v>44 else 0).getbbox())
  crop.thumbnail((250,230))
  crop.save(dest/'packs'/('m-'+name+'.webp'),lossless=True)
f=p/'src/main.js'
s=f.read_text(encoding='utf-8')
a=s.index('      <div class="memory-stack">')
b=s.index('\n    </section>',a)
s=s[:a]+"""      <div class="memory-stack">DOLLAR{memories.map((m, i) => TICK
        <article class="memory memory-DOLLAR{i+1} DOLLAR{m.accent}">
          <div class="memory-copy">
            <p class="memory-date">DOLLAR{m.eyebrow}</p>
            <h3>DOLLAR{m.title}</h3><p>DOLLAR{m.copy}</p>
            DOLLAR{i === 0 ? TICK<details class="gift-note"><summary>O gato de papelão</summary><p>DOLLAR{notes[0]}</p></details>TICK : ''}
          </div>
          <figure class="memory-photo memory-art">
            <img src="DOLLAR{asset('assets/art/' + m.art + '.webp')}" alt="DOLLAR{m.artAlt}" width="1440" height="960" loading="lazy" />
            <figcaption>DOLLAR{m.artNote}</figcaption>
          </figure>
        </article>TICK).join('')}</div>"""+s[b:]
s=s.replace('<div class="about-card reveal"><div class="about-mark">✳</div><p class="kicker">coisas que eu admiro</p><h2>Seu jeito de pensar.<br>Seu jeito de se soltar.<br>Seu jeito de ser você.</h2>','<div class="about-card"><h2>Coisas que eu gosto em você.</h2>')
s=s.replace('<p class="kicker">as partes que ficam</p><h2>Algumas cenas que ainda moram aqui.</h2><p>Não porque foram perfeitas. Porque foram nossas.</p>','<h2>Três dias que eu gosto de lembrar.</h2>')
s=s.replace('<p class="kicker">por trás das fotos</p><h2>Quando uma imagem guarda uma história.</h2><p>Alguns arquivos merecem mais do que uma legenda rápida.</p>','<h2>Mais um pouquinho da gente.</h2>')
s=s.replace('<p class="kicker">o começo de tudo</p><h2>Quando eu percebi, você já fazia parte de quase todos os meus dias.</h2>','<h2>O começo de tudo.</h2>')
s=s.replace('<span class="scribble">e eu gosto muito disso.</span>','<span class="scribble">e eu gosto muito disso.</span><svg class="days-thread" viewBox="0 0 190 16" aria-hidden="true"><path pathLength="1" d="M2 12C54 1 112 3 185 7M81 12c30-3 62-2 93 0" /></svg>')
s=s.replace('id="seiscentos">','id="seiscentos" tabindex="-1">',1)
a=s.index('<div class="room-window">',s.index('    <section class="room section"'))
b=s.index('<div class="room-copy">',a)
s=s[:a]+"""<div class="room-window"><span></span><span></span><span></span></div>
        <div class="room-wall-shelf"><i></i><i></i><i></i></div><div class="room-asset-sprite room-asset-sunflower" aria-hidden="true"></div>
        DOLLAR{['bed','desk','shelf','rug','plant','heart','chest','console'].map(item => TICK<img class="room-furniture furniture-DOLLAR{item}" data-item="DOLLAR{item}" src="DOLLAR{asset('assets/packs/m-' + item + '.webp')}" alt="" loading="lazy" />TICK).join('')}
        <img class="room-pet room-cat" src="DOLLAR{asset('assets/packs/gato-preto.webp')}" alt="" loading="lazy" />
        <img class="room-pet room-dog" src="DOLLAR{asset('assets/packs/golden.webp')}" alt="" loading="lazy" />
      </div>"""+s[b:]
s=s.replace('Um quarto aconchegante inspirado em Stardew Valley','Quarto interativo em pixel art')
s=s.replace("const roomState = { details: [], furniture: [], wall: 'blue', floor: 'wood' }","const roomState = { details: [], furniture: ['bed', 'desk', 'rug'], wall: 'blue', floor: 'wood' }")
s=s.replace('rafaela-room-v1','rafaela-room-v2')
s=s.replace("document.querySelector('#openGift').addEventListener('click', () => hero.classList.add('gift-open'))","""const firstChapter = document.querySelector('#seiscentos')
document.querySelector('#openGift').addEventListener('click', event => {
  if (prefersReduced || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
  event.preventDefault()
  hero.classList.add('gift-open')
  setTimeout(() => {
    if (hero.getBoundingClientRect().bottom < 0) return
    if (location.hash !== '#seiscentos') history.pushState(null, '', '#seiscentos')
    firstChapter.focus({ preventScroll: true })
    firstChapter.scrollIntoView({ behavior: 'smooth' })
  }, 420)
})
const bottomDock = document.querySelector('.bottom-dock')
const dockVisibility = new IntersectionObserver(([entry]) => {
  bottomDock.classList.toggle('dock-at-cover', entry.intersectionRatio > .55)
}, { threshold: .55 })
dockVisibility.observe(hero)
addEventListener('hashchange', () => {
  if (location.hash === '#inicio') hero.classList.remove('gift-open')
})""")
s=s.replace('class="bottom-dock"','class="bottom-dock dock-at-cover"')
s=s.replace("room.classList.toggle('room-finished', !note.hidden)","room.classList.toggle('room-finished', !note.hidden)\n  document.querySelector('.furniture-builder').hidden = !note.hidden\n  document.querySelector('.room-options').hidden = !note.hidden")
s=s.replace('img src="DOLLAR{photo.src}" alt="" loading="lazy"','img src="DOLLAR{photo.src.replace(A, A + \'album-\')}" alt="" loading="lazy"')
f.write_text(s.replace('TICK',chr(96)).replace('DOLLAR',chr(36)),encoding='utf-8')
c=p/'src/content.js'
s=c.read_text(encoding='utf-8')
for old,new in [
 ("photo: photos[40], accent: 'red'","art: 'piquenique', artAlt: 'O gato de papelão, o brownie, a aliança e o banco sob a lua', artNote: 'naquela noite, a lua estava enorme', accent: 'red'"),
 ("accent: 'blue'","art: 'quebra-coco', artAlt: 'A água calma na praia do Quebra Coco', artNote: 'no Quebra Coco, abraçados dentro da água', accent: 'blue'"),
 ("accent: 'pink'","art: 'piscina-chuva', artAlt: 'Gotas de chuva caindo sobre a piscina', artNote: 'a chuva na piscina', accent: 'pink'")]:
 assert old in s
 s=s.replace(old,new,1)
c.write_text(s,encoding='utf-8')
