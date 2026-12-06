from pathlib import Path
import re
p=Path(r'P:\Users\asasa\Documents\Codex\2026-12-05\referenced-chatgpt-conversation-this-is-an\work\rafaela-claude')
f=p/'src/main.js'
s=f.read_text(encoding='utf-8')
def sub(a,b):
 global s
 assert a in s,a[:80]
 s=s.replace(a,b,1)
def between(a,b,new):
 global s
 i=s.index(a); j=s.index(b,i)
 s=s[:i]+new+s[j:]
i=s.index('const A =')
j=s.index("document.querySelector('#app')")
c=s[i:j].replace("const A = location.protocol === 'file:' ? './assets/rafa/' : '/assets/rafa/'","export const A = new URL('assets/rafa/', new URL(import.meta.env.BASE_URL, document.baseURI)).href").replace('const photos','export const photos').replace('const memories','export const memories')
c=c.replace("Brownie, ônibus, um quadro que não saiu exatamente como a gente imaginou e aquele banco perto da praia. Eu gosto de lembrar de como um dia simples virou uma memória enorme.","Você levou brownie, a gente pegou o ônibus depois da escola e tentou pintar uns quadros. No fim, pintamos um pouco daquele gato de Minecraft que eu fiz de papelão. Eu te dei uma aliança, e depois ficamos juntos no banco perto da praia até anoitecer. Eu ainda lembro daquela lua enorme.")
c=c.replace("Você no meu ombro, eu te carregando, você me carregando também. Depois a chuva caiu e a gente continuou ali. É difícil explicar, mas foi muito bom.","Depois de buscar o boletim, a gente comeu nuggets e pão de queijo e foi pra piscina. Você sentou nos meus ombros, eu te carreguei nos braços e depois você me carregou também. A chuva começou e a gente ficou ali mesmo. Foi um dia muito feliz pra mim.")
c=c.replace("photo: photos[0], accent: 'blue'","accent: 'blue'").replace("photo: photos[1], accent: 'pink'","accent: 'pink'")
c+="""
// Carta provisória. O autor pode substituir o texto completo.
export const letter = [
  'Hoje você faz 18 anos, e eu espero muito que essa nova fase da sua vida te traga coisas boas.',
  'Espero que você consiga fazer as coisas que gosta, conquistar o que deseja e ter tempo pra aproveitar tudo isso também.',
  'Eu gosto muito de conhecer cada vez mais sobre você. Do seu jeito de pensar, das coisas que você gosta, das suas brincadeiras e até dos pequenos detalhes que talvez você nem perceba.',
  'Gosto de como a gente consegue transformar coisas tão simples em dias que eu fico lembrando depois.',
  'Espero que você tenha gostado desse presentinho. Eu fiz tudo pensando em você e nas coisas que eu sei que você gosta.',
  'Ainda quero viver muita coisa boa com você.',
]
export const notes = [
  'Ainda gosto de lembrar da gente pintando aquele gato de papelão.',
  'Gosto de quando você me conta o que pensa e eu acabo olhando pra mesma coisa de outro jeito.',
  'Quando você me mostra um desenho seu, eu sempre fico querendo ver o próximo.',
  'Eu acho incrível como você é ótima decorando assim. Fico ansioso pra ver como vai ficar quando a gente finalmente for morar junto.',
  'Espero que você tenha tempo pra fazer as coisas que ama.',
]
export const music = [] // { title, artist, file, cover } com caminhos relativos a public
"""
s=s[:i]+"import { A, photos, memories, letter, notes, music } from './content.js'\nimport './styles/present.css'\n\nconst asset = path => new URL(path, new URL(import.meta.env.BASE_URL, document.baseURI)).href\n\n"+s[j:]
between('  <header','    <section class="days',"""  <main>
    <section class="hero" id="inicio">
      <div class="hero-copy">
        <h1>Rafa, preparei uma coisinha pra você.</h1>
        <p class="hero-lede">Espero que você goste.</p>
        <a class="button button-primary" id="openGift" href="#seiscentos">abrir <span aria-hidden="true">↘</span></a>
      </div>
      <div class="gift-art" aria-hidden="true">
        <div class="gift-envelope">
          <figure class="gift-photo"><img src="DOLLAR{photos[41].src}" alt="" fetchpriority="high" /></figure>
          <div class="gift-pocket"></div><div class="gift-flap"></div>
          <span class="gift-address">Para a Rafa</span>
        </div>
      </div>
    </section>

""")
sub('<div class="section-number">01</div>','')
sub('data-target="600">0','data-target="600">600')
between('      <div class="memory-stack"', '\n    </section>', """      <div class="memory-stack">DOLLAR{memories.map((m, i) => TICK<article class="memory memory-DOLLAR{i+1} DOLLAR{m.accent}"><div class="memory-copy"><p class="memory-date">DOLLAR{m.eyebrow}</p><h3>DOLLAR{m.title}</h3><p>DOLLAR{m.copy}</p>DOLLAR{i === 0 ? TICK<details class="gift-note"><summary>O gato de papelão</summary><p>DOLLAR{notes[0]}</p></details>TICK : ''}</div>DOLLAR{m.photo ? TICK<figure class="memory-photo picnic-photo"><img src="DOLLAR{m.photo.src}" alt="DOLLAR{m.photo.alt}" loading="lazy" /><figcaption>DOLLAR{m.photo.tag}</figcaption></figure>TICK : TICK<div class="memory-illustration illustration-DOLLAR{m.accent}" aria-hidden="true"></div>TICK}</article>TICK).join('')}</div>""")
sub('E gosto dos detalhes: seu cabelo','Gosto de quando você mexe no meu cabelo. E gosto dos detalhes: seu cabelo')
between('      <div class="secret reveal"', '    <section class="context-board',"""      <details class="gift-note"><summary>Um bilhete entre as páginas</summary><p>DOLLAR{notes[1]}</p></details>
      <div class="secret">
        <button type="button" id="secretButton" aria-expanded="false" aria-controls="storyReply">abrir o story</button>
        <div class="story-reply" id="storyReply" hidden>
          <div class="story-screen"><img src="DOLLAR{A}ig_rrafa_2_story_006_image.webp" alt="O story da Rafaela que eu respondi" loading="lazy" /></div>
          <button class="story-send" id="storySend" type="button">Responder</button>
          <div class="reply-bubble" id="sentReply" role="status"></div>
          <svg class="story-car" viewBox="0 0 120 37" aria-hidden="true"><path fill="#12254b" d="M3 23h15l8-10 27 4 12-11 11 1 8 13 25-4 7 5-2 7H5z"/><path fill="#be3b53" d="m10 19 22 1 18 4 32-7 27-1 9-5v10l-13 5-67 4-25-3z"/><circle cx="27" cy="28" r="8" fill="#131924"/><circle cx="91" cy="28" r="8" fill="#131924"/><circle cx="27" cy="28" r="3" fill="#c8cdd7"/><circle cx="91" cy="28" r="3" fill="#c8cdd7"/></svg>
        </div>
      </div>
    </section>

""")
sub('A gente não conseguiu tirar uma foto naquele dia, mas esta imagem é dele: brownie, toalha xadrez e um dia simples que virou uma memória enorme.', 'O brownie, a toalha xadrez e um dia simples que virou uma memória enorme.')
sub('Gosto de pensar que existe um pedacinho seu em cada detalhe que você inventa.</p>', 'Gosto de pensar que existe um pedacinho seu em cada detalhe que você inventa.</p><details class="gift-note"><summary>Um recado no desenho</summary><p>DOLLAR{notes[2]}</p></details>')
sub('<h3>As fotos de Minecraft são da gente jogando.</h3><p>Não são desenhos — são registros das nossas partidas, das skins e das histórias que a gente inventava no meio do jogo.</p>', '<h3>O nosso save no Minecraft</h3><p>A nossa caverna, as nossas skins e as histórias que a gente inventava no meio do jogo.</p>')
sub('<div class="room-copy reveal">','<div class="room-copy"><a class="room-skip" href="#carta">ir para a carta ↘</a>')
sub('<p class="room-result" id="roomResult">Seu quarto começa a tomar forma.</p>', '<p class="room-result" id="roomResult" role="status">Seu quarto começa a tomar forma.</p><button class="room-done" id="roomDone" type="button" aria-pressed="false">pronto</button><p id="roomNote" hidden>DOLLAR{notes[3]}</p>')
between('    <section class="letter section"', '  </main>',"""    <section class="gallery section" id="galeria">
      <details id="albumDetails">
        <summary><span>Mais fotos nossas</span><small>abrir o álbum</small></summary>
        <div class="gallery-grid" id="albumGrid"></div>
      </details>
    </section>
    DOLLAR{music.length ? TICK<section class="music section" id="musicas"><h2>Músicas pra gente</h2>DOLLAR{music.map(track => TICK<article>DOLLAR{track.cover ? TICK<img src="DOLLAR{asset(track.cover)}" alt="" loading="lazy" />TICK : ''}<h3>DOLLAR{track.title}</h3><p>DOLLAR{track.artist}</p><audio controls preload="none" src="DOLLAR{asset(track.file)}"></audio></article>TICK).join('')}</section>TICK : ''}
    <section class="letter section" id="carta">
      <figure class="rings-photo"><img src="DOLLAR{photos[1].src}" alt="DOLLAR{photos[1].alt}" loading="lazy" /></figure>
      <div class="letter-paper">
        <time datetime="2026-12-08">8 de dezembro de 2026</time>
        <h2>Rafa,</h2>
        <div class="letter-body">DOLLAR{letter.map(paragraph => TICK<p>DOLLAR{paragraph}</p>TICK).join('')}</div>
        <figure class="ending-photo"><img src="DOLLAR{photos[0].src}" alt="DOLLAR{photos[0].alt}" loading="lazy" /></figure>
        <p class="birthday-message">Feliz aniversário, Rafa.<br>Eu te amo.</p>
        <details class="gift-note"><summary>Uma flor pra você</summary><p>DOLLAR{notes[4]}</p></details>
        <a class="revisit" href="#inicio">revisitar o presente ↑</a>
      </div>
    </section>
""")
sub('<dialog class="lightbox" id="lightbox">','<dialog class="lightbox" id="lightbox" aria-label="Foto do álbum">')
sub('<a class="dock-link" href="#seiscentos"><span>600</span><small>dias</small></a>','<a class="dock-link" href="#quarto"><small>quarto</small></a>')
s=re.sub(r'<span>[⌂✦♡]</span>(<small>)',r'\1',s)
between("if (!prefersReduced) addEventListener('scroll'",'const dockLinks',"""const hero = document.querySelector('.hero')
document.querySelector('#openGift').addEventListener('click', () => hero.classList.add('gift-open'))
const secretButton = document.querySelector('#secretButton')
const storyReply = document.querySelector('#storyReply')
const storySend = document.querySelector('#storySend')
const sentReply = document.querySelector('#sentReply')
secretButton.addEventListener('click', () => {
  storyReply.hidden = !storyReply.hidden
  secretButton.textContent = storyReply.hidden ? 'abrir o story' : 'fechar o story'
  secretButton.setAttribute('aria-expanded', String(!storyReply.hidden))
  if (storyReply.hidden) {
    sentReply.replaceChildren()
    storySend.textContent = 'Responder'
  }
})
storySend.addEventListener('click', () => {
  sentReply.textContent = 'turururu Max Verstappen — Eu vi seu story em literalmente um minuto.'
  storySend.textContent = 'ver de novo'
  const car = storyReply.querySelector('.story-car')
  if (!prefersReduced && car.animate) {
    car.getAnimations().forEach(animation => animation.cancel())
    car.animate([{ transform: 'translateX(-120%)', opacity: 1 }, { transform: 'translateX(390%)', opacity: 1 }], { duration: 820, easing: 'ease-in' })
  }
})

const room = document.querySelector('.room-art')
const key = 'rafaela-room-v1'
const roomState = { details: [], furniture: [], wall: '', floor: '' }
try { Object.assign(roomState, JSON.parse(localStorage.getItem(key))) } catch {}
const saveRoom = () => {
  try { localStorage.setItem(key, JSON.stringify(roomState)) } catch {}
}
const selectControl = (button, active) => {
  button.classList.toggle('selected', active)
  button.setAttribute('aria-pressed', String(active))
}
const bindItems = (selector, attribute, group, prefix) => {
  if (!Array.isArray(roomState[group])) roomState[group] = []
  document.querySelectorAll(selector).forEach(button => {
    const item = button.dataset[attribute]
    const apply = active => {
      room.classList.toggle(prefix + item, active)
      selectControl(button, active)
    }
    apply(roomState[group].includes(item))
    button.addEventListener('click', () => {
      const active = !roomState[group].includes(item)
      roomState[group] = roomState[group].filter(entry => entry !== item)
      if (active) roomState[group].push(item)
      apply(active)
      document.querySelector('#roomResult').textContent = active ? 'Item adicionado ao quarto.' : 'Item retirado do quarto.'
      saveRoom()
    })
  })
}
bindItems('[data-room]', 'room', 'details', 'has-')
bindItems('[data-furniture]', 'furniture', 'furniture', 'has-furniture-')
for (const surface of ['wall', 'floor']) {
  const buttons = document.querySelectorAll(TICK[data-DOLLAR{surface}]TICK)
  const apply = () => buttons.forEach(button => {
    const active = button.dataset[surface] === roomState[surface]
    room.classList.toggle(surface + '-' + button.dataset[surface], active)
    selectControl(button, active)
  })
  apply()
  buttons.forEach(button => button.addEventListener('click', () => {
    roomState[surface] = button.dataset[surface]
    apply()
    saveRoom()
  }))
}
document.querySelector('#roomDone').addEventListener('click', event => {
  const note = document.querySelector('#roomNote')
  note.hidden = !note.hidden
  room.classList.toggle('room-finished', !note.hidden)
  event.currentTarget.setAttribute('aria-pressed', String(!note.hidden))
  event.currentTarget.textContent = note.hidden ? 'pronto' : 'continuar decorando'
})

const album = [...new Map(photos.map(photo => [photo.src, photo])).values()]
const albumDetails = document.querySelector('#albumDetails')
const albumGrid = document.querySelector('#albumGrid')
const lightbox = document.querySelector('#lightbox')
const lightboxImage = document.querySelector('#lightboxImage')
const lightboxCaption = document.querySelector('#lightboxCaption')
let lastPhoto
const openAlbum = () => {
  albumDetails.open = true
  if (albumGrid.childElementCount) return
  albumGrid.innerHTML = album.map((photo, i) => TICK<button class="gallery-item" type="button" data-photo="DOLLAR{i}" aria-label="Ampliar foto: DOLLAR{photo.alt}"><img src="DOLLAR{photo.src}" alt="" loading="lazy" /><span>DOLLAR{photo.tag}</span></button>TICK).join('')
}
albumDetails.addEventListener('toggle', () => { if (albumDetails.open) openAlbum() })
document.querySelector('a[href="#galeria"]').addEventListener('click', openAlbum)
const showAlbumFromHash = () => { if (location.hash === '#galeria') openAlbum() }
addEventListener('hashchange', showAlbumFromHash)
showAlbumFromHash()
albumGrid.addEventListener('click', event => {
  const item = event.target.closest('[data-photo]')
  if (!item) return
  const photo = album[Number(item.dataset.photo)]
  lastPhoto = item
  lightboxImage.src = photo.src
  lightboxImage.alt = photo.alt
  lightboxCaption.textContent = photo.tag
  lightbox.showModal()
})
document.querySelector('.lightbox-close').addEventListener('click', () => lightbox.close())
lightbox.addEventListener('click', event => { if (event.target === lightbox) lightbox.close() })
lightbox.addEventListener('close', () => lastPhoto?.focus({ preventScroll: true }))

""")
s=s.replace("if (entry.target.matches('.counter')) animateCounter(entry.target)","if (entry.target.matches('.counter')) animateCounter(entry.target)\n  observer.unobserve(entry.target)")
s=s.replace('document.documentElement.scrollHeight - innerHeight','Math.max(1, document.documentElement.scrollHeight - innerHeight)')
(p/'src/content.js').write_text(c,encoding='utf-8')
f.write_text(s.replace('TICK',chr(96)).replace('DOLLAR',chr(36)),encoding='utf-8')
