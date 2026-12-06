#!/usr/bin/env python3
"""SITO KAO PSICOLOGIA (2 dic 2026, Giorgio): una pagina per ogni ebook, con il video incorporato e l'invito a comprare.
Obiettivo: farsi trovare da Google (testo vero per ogni tema), portare visite al canale YouTube e vendere gli ebook.
Chi arriva da YouTube va invece sulla pagina di vendita Gumroad (senza distrazioni).
Dati: dati/ebook.json (generato dal motore degli ebook). Uso: python3 genera.py -> scrive le pagine nella cartella del sito.
Niente cookie e niente servizi esterni finche' non si clicca il video: font nel sito, acquisto su Gumroad."""
import html, json, os, re, datetime

R = os.path.dirname(os.path.abspath(__file__))
DOM = 'https://kaopsicologia.it'
CANALE = 'https://www.youtube.com/@KAOPSICOLOGIA'
E = json.load(open(os.path.join(R, 'dati', 'ebook.json')))
BUNDLE = json.load(open(os.path.join(R, 'dati', 'bundle.json'))) if os.path.exists(os.path.join(R, 'dati', 'bundle.json')) else []   # 6 dic (Giorgio): i pacchetti si devono vedere
for _x in E:
    _x['checkout'] = _x['link'] + '?wanted=true'   # 2 dic (Giorgio): dal sito si va DIRETTI al carrello, senza ripassare dalla landing
CAN = json.load(open(os.path.join(R, 'dati', 'canale.json')))   # iscritti reali del canale, arrotondati per difetto (riprova sociale onesta)
ISCR = f"{(CAN['iscritti'] // 100) * 100:,}".replace(',', '.')
FASCIA = (f'<div class="social"><img src="/img/icona.png" alt="" width="44" height="44"><div><b>Oltre {ISCR} persone</b> seguono KAO Psicologia su YouTube'
          f'<span>Ogni giorno un nuovo video sulla psicologia di tutti i giorni</span></div>'
          f'<a class="btn yt" href="{CANALE}?sub_confirmation=1" rel="noopener" aria-label="Iscriviti al canale YouTube"><svg width="26" height="18" viewBox="0 0 26 18" aria-hidden="true"><rect width="26" height="18" rx="5" fill="#fff"/><path d="M10.5 5v8l7-4z" fill="#ff0000"/></svg><span>ISCRIVITI</span></a></div>')
e = html.escape
OGGI = datetime.date.today().isoformat()

CSS = """@font-face{font-family:PF;font-weight:700;src:url(/font/playfair-700.woff2) format('woff2');font-display:swap}
@font-face{font-family:PF;font-style:italic;font-weight:400;src:url(/font/playfair-400i.woff2) format('woff2');font-display:swap}
:root{--bg:#fdfcfa;--card:#fff;--ink:#24201d;--soft:#615851;--acc:#c0177f;--acc2:#8a0f5b;--line:#ebe4d9;--gold:#b8892f}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.7 -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--acc)}img{max-width:100%;height:auto;display:block}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}.narrow{max-width:760px}
header.top{border-bottom:1px solid var(--line);background:#fff}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;height:64px}
.logo{font:700 15px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;letter-spacing:.28em;color:var(--ink);text-decoration:none}.logo b{color:var(--acc)}
nav a{font:600 14px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--ink);text-decoration:none;margin-left:22px}nav a:hover{color:var(--acc)}
h1,h2,h3{font-family:PF,"Playfair Display",Georgia,"Times New Roman",serif;font-weight:700;line-height:1.2;margin:0 0 .5em}
h1{font-size:clamp(32px,5vw,50px)}h1 i,h2 i{font-weight:400;color:var(--acc)}h2{font-size:clamp(25px,3.4vw,34px)}h3{font-size:21px}
.eyebrow{font:600 12px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:12px}
.lead{font-size:19px;color:var(--soft)}
section{padding:56px 0}.alt{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.hero{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center;padding-top:48px;padding-bottom:56px}
.hero .cover img{border-radius:6px;box-shadow:0 18px 50px rgba(60,30,60,.18)}
.btn{display:inline-flex;align-items:center;gap:10px;background:var(--acc);color:#fff;text-decoration:none;font:700 17px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;padding:16px 28px;border-radius:12px;box-shadow:0 10px 24px -8px rgba(192,23,127,.55);transition:.2s}
.btn:hover{background:var(--acc2);transform:translateY(-1px)}
.btn.sec{background:#fff;color:var(--ink);border:1.5px solid var(--line);box-shadow:none}
.price{font-size:44px;font-weight:800;letter-spacing:-.02em;margin:18px 0 14px}.price small{font:500 14px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--soft);margin-left:8px}
.check{list-style:none;padding:0;margin:0}.check li{padding-left:30px;position:relative;margin:10px 0}
.check li:before{content:"";position:absolute;left:4px;top:9px;width:12px;height:7px;border-left:2.5px solid var(--acc);border-bottom:2.5px solid var(--acc);transform:rotate(-45deg)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:26px}
.video{position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#000;cursor:pointer;box-shadow:0 14px 40px rgba(0,0,0,.18)}
.video img{width:100%;height:100%;object-fit:cover;opacity:.9}.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.video .play{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.video .play span{width:84px;height:84px;border-radius:50%;background:var(--acc);display:flex;align-items:center;justify-content:center;box-shadow:0 8px 30px rgba(0,0,0,.35)}
.video .play span:after{content:"";border-left:26px solid #fff;border-top:16px solid transparent;border-bottom:16px solid transparent;margin-left:7px}
.video .nota{position:absolute;left:0;right:0;bottom:0;padding:10px 14px;font-size:12px;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.7))}
.chap{counter-reset:c;list-style:none;padding:0;margin:0}
.chap li{counter-increment:c;background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px 16px 64px;position:relative;margin:10px 0}
.chap li:before{content:counter(c);position:absolute;left:18px;top:14px;font:700 24px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--acc)}
.chap b{display:block;font-weight:600}.chap span{font-size:15px;color:var(--soft)}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin:10px 0}
summary{font-weight:600;cursor:pointer}details p{margin:.6em 0 0;color:var(--soft)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:26px}
.item{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;transition:.2s}
.item:hover{transform:translateY(-3px);box-shadow:0 14px 34px rgba(60,30,60,.12)}
.item img{aspect-ratio:600/849;object-fit:cover;width:100%}.item>div{padding:16px 18px 20px;display:flex;flex-direction:column;flex:1}
.cta{margin-top:auto;padding-top:16px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}.prezzo{font-size:34px;font-weight:800;letter-spacing:-.02em;line-height:1;white-space:nowrap;color:var(--ink)}.cta .btn{width:100%;justify-content:center}
.btn.mini{font-size:13px;padding:10px 14px;box-shadow:none;white-space:nowrap}.item:hover .btn.mini{background:var(--acc2)}
.item h3{font-size:19px;margin:0 0 6px}.item p{font-size:14px;color:var(--soft);margin:0}
.filtri{max-width:760px;margin:22px auto 0;text-align:center}#cerca{width:100%;font:500 17px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;padding:15px 20px;border:1.5px solid var(--line);border-radius:999px;background:#fff;outline:none}#cerca:focus{border-color:var(--acc)}
.chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:14px}.chip{font:600 14px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;padding:9px 16px;border-radius:999px;border:1.5px solid var(--line);background:#fff;cursor:pointer;color:var(--ink)}.chip.on{background:var(--acc);border-color:var(--acc);color:#fff}
[hidden]{display:none!important}\n.tag{display:inline-block;font:600 11px -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);margin-bottom:6px}
.social{display:flex;align-items:center;gap:14px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px;text-align:left;max-width:620px;margin:0 auto}.social img{border-radius:50%}.social div{flex:1;font-size:15px;line-height:1.4}.social span{display:block;color:var(--soft);font-size:13px;margin-top:2px}.btn.yt{background:#ff0000;font:600 15px Roboto,Arial,sans-serif;letter-spacing:.03em;padding:10px 16px;border-radius:4px;box-shadow:0 2px 6px rgba(0,0,0,.2);white-space:nowrap;gap:9px}.btn.yt:hover{background:#cc0000}.social .btn.yt span{display:inline;color:#fff;font-size:15px;margin:0}
@media(max-width:520px){.social{flex-wrap:wrap}.social .btn{width:100%;justify-content:center}}
.bottoni{display:flex;flex-wrap:wrap;gap:14px;justify-content:center}\n.center{text-align:center}.mt{margin-top:26px}
.final{background:linear-gradient(135deg,#2a1830,#5b1745);color:#fff;text-align:center}.final .lead{color:#f1dbe8}
footer{padding:36px 0;font-size:14px;color:var(--soft);border-top:1px solid var(--line)}footer a{color:var(--soft)}
.crumb{font-size:14px;color:var(--soft);padding-top:22px}.crumb a{color:var(--soft)}
.pacc{grid-template-columns:repeat(2,1fr)!important}.pacc .item img{aspect-ratio:16/9!important;height:auto!important;width:100%!important;object-fit:cover!important}
@media(max-width:820px){.pacc{grid-template-columns:1fr!important}.hero,.two{grid-template-columns:1fr}.hero .cover{max-width:250px;margin:0 auto;order:-1}nav a{margin-left:14px}section{padding:40px 0}}"""

JS = """var F='',Q='';function fl(){var n=0;document.querySelectorAll('#lista .item').forEach(function(i){var ok=(!F||i.dataset.arg==F)&&(!Q||Q.split(' ').every(function(w){return i.dataset.cerca.indexOf(w)>-1}));i.hidden=!ok;if(ok)n++});var z=document.getElementById('nessuno');if(z)z.hidden=n>0}
var c=document.getElementById('cerca');if(c)c.addEventListener('input',function(){Q=c.value.toLowerCase().trim();fl()});
document.querySelectorAll('.chip').forEach(function(b){b.addEventListener('click',function(){document.querySelectorAll('.chip').forEach(function(x){x.classList.remove('on')});b.classList.add('on');F=b.dataset.f;fl()})});
document.querySelectorAll('.video[data-id]').forEach(function(v){v.addEventListener('click',function(){
v.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+v.dataset.id+'?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="Video KAO Psicologia"></iframe>';});});"""
# 3 dic (Giorgio): sapere da dove arriva ogni acquisto. Chi entra dal link in bio di Instagram/TikTok/Facebook porta ?utm_source=...;
# il sito lo ricorda e lo passa ai link Gumroad (che registrano la fonte della vendita). Senza fonte = "sito".
JS += """;(function(){try{var u=new URLSearchParams(location.search).get('utm_source');if(u)sessionStorage.setItem('fonte',u);var f=sessionStorage.getItem('fonte')||'sito';document.querySelectorAll('a[href*="gumroad.com"]').forEach(function(a){if(a.href.indexOf('utm_source=')<0)a.href+=(a.href.indexOf('?')<0?'?':'&')+'utm_source='+encodeURIComponent(f)+'&utm_medium=social&utm_campaign=kao'})}catch(e){}})();"""



def pagina(titolo, descr, url, corpo, ld=None, img=None):
    ld_html = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ''
    og = f'<meta property="og:image" content="{DOM}{img}">' if img else ''
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titolo)}</title><meta name="description" content="{e(descr)}"><link rel="canonical" href="{DOM}{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(titolo)}"><meta property="og:description" content="{e(descr)}"><meta property="og:url" content="{DOM}{url}">{og}
<link rel="icon" href="/img/icona.png"><link rel="preload" href="/font/playfair-700.woff2" as="font" type="font/woff2" crossorigin><style>{CSS}</style>{ld_html}</head><body>
<header class="top"><div class="wrap"><a class="logo" href="/">KAO <b>PSICOLOGIA</b></a><nav><a href="/#ebook">Ebook</a>{'<a href="/#pacchetti">Pacchetti</a>' if BUNDLE else ''}<a href="{CANALE}" rel="noopener">YouTube</a></nav></div></header>
{corpo}
<footer><div class="wrap">© {datetime.date.today().year} KAO Psicologia · Contenuti di divulgazione: non sostituiscono il parere di uno psicologo · <a href="/privacy/">Privacy</a> · <a href="/termini/">Termini</a> · <a href="{CANALE}" rel="noopener">Canale YouTube</a></div></footer>
<script>{JS}</script></body></html>"""


def scrivi(rel, testo):
    p = os.path.join(R, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(testo)


def testo_puro(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


ARG_NOMI = {'coppia': 'Coppia e amore', 'famiglia': 'Famiglia e infanzia', 'carattere': 'Conoscersi e carattere'}
li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)   # testi gia' in HTML semplice (<b>)
url_ebook = lambda x: f"/ebook/{x['slug']}/"

for x in E:
    t = x['t']; tit = f"{t['titolo1']} {t['titolo2']}"; url = url_ebook(x)
    box = 'Riflessione' if t['tipo'] == 'APPROFONDIMENTO' else 'Esercizio'
    descr = testo_puro(t['lead'])[:155]
    video = (f'<div class="video" data-id="{x["video_id"]}" role="button" aria-label="Guarda il video">'
             f'<img src="https://i.ytimg.com/vi/{x["video_id"]}/hqdefault.jpg" alt="Video: {e(x["video"])}" loading="lazy">'
             f'<div class="play"><span></span></div><div class="nota">Il video si apre da YouTube quando lo avvii</div></div>') if x.get('video_id') else ''
    ld = {"@context": "https://schema.org", "@type": "Book", "name": tit, "bookFormat": "https://schema.org/EBook", "inLanguage": "it",
          "author": {"@type": "Organization", "name": "KAO Psicologia", "url": CANALE}, "image": f"{DOM}/img/{x['slug']}.webp",
          "description": descr, "url": DOM + url,
          "offers": {"@type": "Offer", "price": "9.99", "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": x['checkout']}}
    altri = [y for y in E if y is not x][:3]
    # 6 dic: gli ebook nati dai social non hanno un video YouTube (due binari separati)
    sez_video = (f"""<section><div class="wrap narrow"><h2>Guarda il video: <i>{e(x['video'])}</i></h2><p class="lead">{t['video_nota']}</p>{video}
<div class="mt">{FASCIA}</div></div></section>""" if x.get('video_id') else
                 f"""<section><div class="wrap narrow"><h2>Nasce dal contenuto più amato di KAO Psicologia: <i>{e(x['video'])}</i></h2><p class="lead">{t['video_nota']}</p></div></section>""")
    pacc = [b for b in BUNDLE if x['slug'] in b['ebook']]
    sez_pacc = ''.join(f'<section class="alt"><div class="wrap narrow center"><h2>Oppure prendi i {b["n"]} ebook insieme</h2><p class="lead">{e(b["testo"])}</p>'
                       f'<p class="lead"><s>{b["pieno"]}</s> <b>{b["prezzo"]}</b></p><a class="btn" href="{b["link"]}" rel="noopener">Vedi il pacchetto da {b["n"]} ebook →</a></div></section>' for b in pacc)
    corpo = f"""<div class="wrap crumb"><a href="/">KAO Psicologia</a> › <a href="/#ebook">Ebook</a> › <a href="/argomenti/{x['argomento']}/">{e(ARG_NOMI[x['argomento']])}</a> › {e(tit)}</div>
<div class="wrap hero"><div>
  <div class="eyebrow">Ebook · KAO Psicologia</div>
  <h1>{e(t['titolo1'])} <i>{e(t['titolo2'])}</i></h1>
  <p class="lead">{t['lead']}</p>
  <div class="price">9,99 €<small>Ebook PDF · download immediato</small></div>
  <a class="btn" href="{x['checkout']}" rel="noopener">Compra adesso →</a>
</div><div class="cover"><img src="/img/{x['slug']}.webp" alt="Copertina dell'ebook {e(tit)}" width="600" height="849"></div></div>
<section class="alt"><div class="wrap narrow"><h2>{e(t['riconosci_titolo'])}</h2><ul class="check">{li(t['riconosci'])}</ul><p class="mt">{t['riconosci_nota']}</p></div></section>
{sez_video}
<section class="alt"><div class="wrap"><div class="two">
  <div class="card"><h3>{'Nel video' if x.get('video_id') else 'Nel contenuto'}</h3><ul class="check">{li(t['nel_video'])}</ul></div>
  <div class="card" style="border-color:var(--acc)"><h3>{e(t.get('nel_manuale_titolo', "Nell'ebook, in più"))}</h3><ul class="check">{li(t['nel_manuale'])}</ul></div>
</div></div></section>
<section><div class="wrap narrow"><h2>Dentro l'ebook</h2><p class="lead">{t['dentro']}</p>
<ol class="chap">{''.join(f'<li><b>{e(c["t"])}</b><span>{box}: {e(c["ex"])}</span></li>' for c in t['capitoli'])}</ol>
<p class="center mt"><a class="btn" href="{x['checkout']}" rel="noopener">Compra adesso →</a></p></div></section>
<section class="alt"><div class="wrap two"><div class="card"><h3>È per te se…</h3><ul class="check">{li(t['per_te'])}</ul></div>
<div class="card"><h3>Cosa non è</h3><p>{t['non_e']}</p></div></div></section>
{sez_pacc}<section><div class="wrap narrow"><h2 class="center">Domande frequenti</h2>{''.join(f'<details><summary>{e(f["q"])}</summary><p>{f["a"]}</p></details>' for f in t['faq'])}</div></section>
<section class="final"><div class="wrap narrow"><h2>{e(t['chiusura'])}</h2><p class="lead">Ebook PDF da leggere anche sul telefono · 9,99 €</p><a class="btn" href="{x['checkout']}" rel="noopener">Compra adesso →</a></div></section>
<section><div class="wrap"><h2 class="center">Altri ebook di KAO Psicologia</h2><div class="grid mt">{''.join(f'<a class="item" href="{url_ebook(y)}"><img src="/img/{y["slug"]}.webp" alt="" loading="lazy"><div><h3>{e(y["t"]["titolo1"])} {e(y["t"]["titolo2"])}</h3><div class="cta"><span class="prezzo">9,99 €</span><span class="btn mini">Scopri l\'ebook →</span></div></div></a>' for y in altri)}</div></div></section>"""
    scrivi(f"ebook/{x['slug']}/index.html", pagina(f"{tit} – Ebook | KAO Psicologia", descr, url, corpo, ld, f"/img/{x['slug']}.webp"))

# 2 dic (Giorgio): collane per argomento, con ricerca e filtro, per far trovare subito l'ebook giusto (anche da Google, ricerca a coda lunga)
ARG = {'coppia': ('Coppia e amore', "Intimità, amori che si spengono, legami che restano: capire cosa succede nella coppia e ritrovare vicinanza."),
       'famiglia': ('Famiglia e infanzia', "Quello che portiamo dall'infanzia: genitori difficili, litigi, distanza, sentirsi amati e la calma di chi ha vissuto troppo."),
       'carattere': ('Conoscersi e carattere', "Tratti, abitudini e sensibilità che raccontano chi sei: capirli per viverli meglio, senza sentirti sbagliato.")}
ARG_EXTRA = {k: v for k, v in ARG.items()}
for x in E:
    if x.get('argomento') not in ARG:
        ARG[x['argomento']] = (x['argomento'].capitalize(), '')


def scheda(x):
    tit = f"{x['t']['titolo1']} {x['t']['titolo2']}"
    cerca = (tit + ' ' + x['video'] + ' ' + testo_puro(x['t']['lead']) + ' ' + ' '.join(c['t'] for c in x['t']['capitoli'])).lower()
    return (f'<a class="item" href="{url_ebook(x)}" data-arg="{x["argomento"]}" data-cerca="{e(cerca)}"><img src="/img/{x["slug"]}.webp" alt="Copertina: {e(tit)}" loading="lazy">'
            f'<div><span class="tag">{e(ARG[x["argomento"]][0])}</span><h3>{e(tit)}</h3><p>{e(testo_puro(x["t"]["lead"])[:110])}…</p>'
            f'<div class="cta"><span class="prezzo">9,99 €</span><span class="btn mini">Scopri l\'ebook →</span></div></div></a>')


PACCHETTI = (f'<section id="pacchetti"><div class="wrap"><h2 class="center">Risparmia con i pacchetti</h2><p class="center lead">Più ebook insieme, a un prezzo più basso.</p><div class="grid mt pacc">'
             + ''.join(f'<a class="item" href="{b["link"]}" rel="noopener"><img src="/img/{b["slug"]}.webp" alt="I {b["n"]} ebook del pacchetto {e(b["titolo"])}" loading="lazy"><div><span class="tag">Pacchetto da {b["n"]} ebook</span><h3>{e(b["titolo"])}</h3><p>{e(b["testo"])}</p>'
                       f'<div class="cta"><span class="prezzo"><s style="font-size:18px;color:var(--soft);font-weight:600">{b["pieno"]}</s> {b["prezzo"]}</span><span class="btn mini">Vedi il pacchetto →</span></div></div></a>' for b in BUNDLE)
             + '</div></div></section>') if BUNDLE else ''

FILTRO = (f'<div class="filtri"><input id="cerca" type="search" placeholder="Cerca un tema: ansia, coppia, genitori, casa…" aria-label="Cerca un ebook">'
          f'<div class="chips"><button class="chip on" data-f="">Tutti</button>' + ''.join(f'<button class="chip" data-f="{k}">{e(v[0])}</button>' for k, v in ARG.items()) + '</div>'
          '<p id="nessuno" hidden>Nessun ebook su questo tema, per ora. Prova un\'altra parola o guarda tutti gli ebook.</p></div>')

corpo = f"""<div class="wrap hero" style="grid-template-columns:1fr"><div class="narrow" style="margin:0 auto;text-align:center">
<div class="eyebrow">KAO Psicologia</div><h1>Psicologia dell'amore, <i>relazioni e autostima</i></h1>
<p class="lead">Ogni video del canale ha il suo ebook: l'approfondimento scritto con lo sguardo di uno psicologo, con capitoli chiari, riflessioni o esercizi guidati e un piano con i tempi.</p>
<p class="mt bottoni"><a class="btn" href="#ebook">Scopri gli ebook</a>{' <a class="btn" href="#pacchetti" style="background:#fff;color:var(--acc);border:2px solid var(--acc)">Risparmia con i pacchetti</a>' if BUNDLE else ''}</p></div></div>
{PACCHETTI}
<section class="alt" id="ebook"><div class="wrap"><h2 class="center">Gli ebook</h2>{FILTRO}<div class="grid mt" id="lista">
{''.join(scheda(x) for x in E)}
</div>
<h2 class="center mt" style="margin-top:56px">Le collane per argomento</h2><div class="grid mt">
{''.join(f'<a class="item" href="/argomenti/{k}/"><div><h3>{e(v[0])}</h3><p>{e(v[1])}</p><p class="mt"><b>{sum(1 for x in E if x["argomento"] == k)} ebook →</b></p></div></a>' for k, v in ARG.items())}
</div></div></section>
<section><div class="wrap">{FASCIA}</div></section>"""
for k, v in ARG.items():
    xs = [x for x in E if x['argomento'] == k]
    c = f"""<div class="wrap crumb"><a href="/">KAO Psicologia</a> › <a href="/#ebook">Ebook</a> › {e(v[0])}</div>
<div class="wrap hero" style="grid-template-columns:1fr"><div class="narrow"><div class="eyebrow">Collana · KAO Psicologia</div><h1>{e(v[0])}</h1><p class="lead">{e(v[1])}</p></div></div>
<section class="alt"><div class="wrap"><div class="grid">{''.join(scheda(x) for x in xs)}</div></div></section>"""
    scrivi(f'argomenti/{k}/index.html', pagina(f'{v[0]} – Ebook di psicologia | KAO Psicologia', v[1][:155], f'/argomenti/{k}/', c))
ld = {"@context": "https://schema.org", "@type": "Organization", "name": "KAO Psicologia", "url": DOM, "sameAs": [CANALE]}
scrivi('index.html', pagina("KAO Psicologia – Psicologia dell'amore, relazioni e autostima", "Gli ebook di KAO Psicologia: l'approfondimento di ogni video, scritto con lo sguardo di uno psicologo, con capitoli chiari e riflessioni guidate.", '/', corpo, ld))

scrivi('privacy/index.html', pagina('Privacy | KAO Psicologia', 'Informativa privacy del sito KAO Psicologia.', '/privacy/', f"""<section><div class="wrap narrow"><h1>Privacy</h1>
<p>Questo sito non usa cookie di profilazione né strumenti di statistica, e non raccoglie dati personali.</p>
<p><b>Video:</b> le anteprime dei video sono immagini; il video YouTube si carica solo se lo avvii tu, dal dominio youtube-nocookie.com. Da quel momento vale l'informativa di Google/YouTube.</p>
<p><b>Acquisti:</b> il pulsante di acquisto ti porta su Gumroad, che gestisce pagamento, fattura e invio dell'ebook secondo la sua informativa privacy. Noi riceviamo solo i dati necessari alla vendita.</p>
<p><b>Provenienza della visita:</b> se arrivi da un nostro link sui social (es. Instagram, Facebook, TikTok), il sito ricorda solo per la durata della visita da quale social arrivi e lo passa al link di acquisto, per sapere quale canale funziona meglio. Non è un dato personale e non viene salvato.</p>
<p><b>App KAO Social:</b> usiamo un'applicazione nostra (KAO Social) solo per pubblicare i nostri contenuti e rispondere ai commenti sui nostri profili Instagram, Facebook e TikTok. Non raccoglie, vende o condivide dati degli utenti; legge solo i commenti pubblici ai nostri post per poter rispondere.</p>
<p><b>Font:</b> i caratteri sono caricati da questo sito, senza servizi esterni.</p>
<p>Per qualsiasi domanda puoi scriverci dai commenti del <a href="{CANALE}" rel="noopener">canale YouTube</a>.</p></div></section>"""))
scrivi('termini/index.html', pagina('Termini di utilizzo | KAO Psicologia', 'Termini di utilizzo del sito e dei profili social di KAO Psicologia.', '/termini/', f"""<section><div class="wrap narrow"><h1>Termini di utilizzo</h1>
<p>KAO Psicologia pubblica contenuti di divulgazione psicologica su YouTube, Instagram, Facebook, TikTok e su questo sito. I contenuti hanno scopo informativo e non sostituiscono il parere di uno psicologo o di un medico.</p>
<p><b>Ebook:</b> gli ebook si acquistano su Gumroad, che gestisce pagamento, fattura, consegna del file ed eventuali rimborsi secondo le proprie condizioni. L'ebook è per uso personale: non può essere rivenduto né ridistribuito.</p>
<p><b>App KAO Social:</b> è lo strumento con cui pubblichiamo i nostri video e post sui nostri profili social e rispondiamo ai commenti. È usata solo dai gestori di KAO Psicologia sui propri account.</p>
<p><b>Commenti:</b> ci riserviamo di nascondere o rimuovere commenti offensivi o spam sotto i nostri contenuti.</p>
<p>Per domande puoi scriverci dai commenti del <a href="{CANALE}" rel="noopener">canale YouTube</a> o con un messaggio alla Pagina Facebook KAO Psicologia. Vedi anche l'<a href="/privacy/">informativa privacy</a>.</p></div></section>"""))

scrivi('404.html', pagina('Pagina non trovata | KAO Psicologia', 'Pagina non trovata.', '/404.html', '<section><div class="wrap narrow center"><h1>Pagina non trovata</h1><p><a class="btn" href="/">Vai agli ebook</a></p></div></section>'))
scrivi('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
       + ''.join(f'<url><loc>{DOM}{u}</loc><lastmod>{OGGI}</lastmod></url>' for u in ['/'] + [url_ebook(x) for x in E] + [f'/argomenti/{k}/' for k in ARG] + ['/privacy/', '/termini/']) + '</urlset>\n')
scrivi('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n')
scrivi('CNAME', 'kaopsicologia.it\n')
print('sito generato:', len(E), 'ebook')
