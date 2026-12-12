#!/usr/bin/env python3
"""PAGINA PER LE SPONSORIZZATE (test A/B, 12 dic 2026, Giorgio): kaopsicologia.it/scegli/
Chi clicca la sponsorizzata «KAO – C – chiodo» trova PER PRIMO «Parole che non fanno più male» (stessa promessa dell'annuncio),
sotto il pacchetto che lo contiene e poi tutti gli altri ebook. Nessun link verso YouTube o altre pagine: si resta qui e si compra.
- pixel Meta KAO (1871809283939165) caricato SOLO dopo il consenso ai cookie (GDPR); eventi: PageView, ViewContent, ClickEbook
- ogni link Gumroad porta utm_source=sito-ads, utm_campaign=kao-test-sito, utm_content=<ebook> e il fbclid dell'annuncio
  -> su Gumroad le vendite di questa pagina si distinguono da quelle della landing, e l'invio a Meta (meta_capi.py) collega la vendita all'annuncio
- noindex: non deve comparire su Google (e' una pagina solo per le sponsorizzate)
Uso: python3 scegli.py -> scrive scegli/index.html"""
import ast, html, json, os, re, datetime

R = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(R, 'dati', 'ebook.json')))
BUNDLE = json.load(open(os.path.join(R, 'dati', 'bundle.json')))
# stesso stile del sito: prendo il CSS da genera.py senza eseguirlo
CSS = next(ast.literal_eval(n.value) for n in ast.parse(open(os.path.join(R, 'genera.py')).read()).body
           if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'CSS')
PIXEL = '1871809283939165'
PRIMO = 'parole-che-feriscono'
e = html.escape
li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
testo = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

x = next(y for y in E if y['slug'] == PRIMO)
t = x['t']; tit = f"{t['titolo1']} {t['titolo2']}"
altri = [y for y in E if y['slug'] != PRIMO]
pacc = [b for b in BUNDLE if PRIMO in b['ebook']]


def link(url, nome, carrello=False):
    return f'{url}{"?wanted=true" if carrello else ""}" data-ebook="{e(nome)}'


corpo = f"""<div class="wrap hero"><div>
  <div class="eyebrow">Ebook · KAO Psicologia</div>
  <h1>{e(t['titolo1'])} <i>{e(t['titolo2'])}</i></h1>
  <p class="lead">{t['lead']}</p>
  <div class="price">9,99 €<small>Ebook PDF · download immediato</small></div>
  <a class="btn" href="{link(x['link'], tit, True)}" rel="noopener">Compra adesso →</a>
</div><div class="cover"><img src="/img/{x['slug']}.webp" alt="Copertina dell'ebook {e(tit)}" width="600" height="849"></div></div>
<section class="alt"><div class="wrap narrow"><h2>{e(t['riconosci_titolo'])}</h2><ul class="check">{li(t['riconosci'])}</ul><p class="mt">{t['riconosci_nota']}</p></div></section>
<section><div class="wrap narrow"><h2>Dentro l'ebook</h2><p class="lead">{t['dentro']}</p>
<ol class="chap">{''.join(f'<li><b>{e(c["t"])}</b><span>Esercizio: {e(c["ex"])}</span></li>' for c in t['capitoli'])}</ol>
<p class="center mt"><a class="btn" href="{link(x['link'], tit, True)}" rel="noopener">Compra adesso · 9,99 €</a></p></div></section>
<section class="alt"><div class="wrap narrow center"><h2>Acquisto sicuro, ricevi subito l'ebook</h2>
<p class="lead">Paghi con carta, PayPal, Apple Pay o Google Pay. Il PDF arriva subito via email e lo leggi anche sul telefono.</p></div></section>
{''.join(f'<section><div class="wrap narrow center"><h2>Oppure prendi i {b["n"]} ebook insieme</h2><p class="lead">{e(b["testo"])}</p>'
         f'<p class="lead"><s>{b["pieno"]}</s> <b>{b["prezzo"]}</b></p><a class="btn" href="{link(b["link"], b["titolo"])}" rel="noopener">Vedi il pacchetto da {b["n"]} ebook →</a></div></section>' for b in pacc)}
<section class="alt"><div class="wrap"><h2 class="center">Non è il tema che cerchi? <i>Scegli il tuo ebook</i></h2>
<p class="lead center">Ogni ebook è un percorso pratico di KAO Psicologia, 9,99 €, da leggere anche sul telefono.</p>
<div class="grid mt">{''.join(f'<a class="item" href="{link(y["link"], y["t"]["titolo1"] + " " + y["t"]["titolo2"])}" rel="noopener"><img src="/img/{y["slug"]}.webp" alt="Copertina: {e(y["t"]["titolo1"])}" loading="lazy"><div><h3>{e(y["t"]["titolo1"])} {e(y["t"]["titolo2"])}</h3><p>{e(testo(y["t"]["lead"])[:110])}…</p><div class="cta"><span class="prezzo">9,99 €</span><span class="btn mini">Scopri e compra →</span></div></div></a>' for y in altri)}</div></div></section>
<section class="final"><div class="wrap narrow"><h2>{e(t['chiusura'])}</h2><p class="lead">Ebook PDF · download immediato · 9,99 €</p><a class="btn" href="{link(x['link'], tit, True)}" rel="noopener">Compra «{e(tit)}» →</a></div></section>"""

JS = """(function(){
var q=new URLSearchParams(location.search),fb=q.get('fbclid')||'';try{if(fb)sessionStorage.setItem('fbclid',fb);fb=fb||sessionStorage.getItem('fbclid')||''}catch(e){}
document.querySelectorAll('a[href*="gumroad.com"]').forEach(function(a){var n=a.getAttribute('data-ebook')||'';var s=n.toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,40);
a.href+=(a.href.indexOf('?')<0?'?':'&')+'utm_source=sito-ads&utm_medium=paid&utm_campaign=kao-test-sito&utm_content='+s+(fb?'&fbclid='+encodeURIComponent(fb):'');
a.addEventListener('click',function(){if(window.fbq)fbq('trackCustom','ClickEbook',{content_name:n})})});
function px(){if(window.fbq)return;!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','PIXEL');fbq('track','PageView');fbq('track','ViewContent',{content_name:'TITOLO',content_type:'product',value:9.99,currency:'EUR'})}
var k=null;try{k=localStorage.getItem('cookie_kao')}catch(e){}
var bn=document.getElementById('cookie');if(k==='si')px();else if(k!=='no')bn.hidden=false;
document.getElementById('c_si').onclick=function(){try{localStorage.setItem('cookie_kao','si')}catch(e){}bn.hidden=true;px()};
document.getElementById('c_no').onclick=function(){try{localStorage.setItem('cookie_kao','no')}catch(e){}bn.hidden=true};
})();""".replace('PIXEL', PIXEL).replace('TITOLO', tit.replace("'", "\\'"))

BANNER = """<div id="cookie" hidden style="position:fixed;left:12px;right:12px;bottom:12px;z-index:9;max-width:640px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 10px 40px rgba(0,0,0,.18);padding:16px 18px;font-size:14px;line-height:1.5">
Usiamo i cookie di Meta solo per misurare l'efficacia delle nostre pubblicità. Puoi accettarli o rifiutarli: l'acquisto funziona comunque. <a href="/privacy/">Privacy</a>
<div style="display:flex;gap:10px;margin-top:12px"><button id="c_si" class="btn mini" style="border:0;cursor:pointer">Accetta</button><button id="c_no" class="btn mini sec" style="cursor:pointer">Rifiuta</button></div></div>"""

pagina = f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tit)} – Ebook | KAO Psicologia</title><meta name="description" content="{e(testo(t['lead'])[:155])}"><meta name="robots" content="noindex,nofollow">
<link rel="icon" href="/img/icona.png"><link rel="preload" href="/font/playfair-700.woff2" as="font" type="font/woff2" crossorigin><style>{CSS}@media(max-width:620px){{.grid{{grid-template-columns:1fr 1fr!important;gap:12px}}.item>div{{padding:10px 10px 14px}}.item h3{{font-size:15px}}.item p{{display:none}}.prezzo{{font-size:22px}}.btn.mini{{font-size:12px;padding:8px 8px}}}}</style></head><body>
<header class="top"><div class="wrap"><span class="logo">KAO <b>PSICOLOGIA</b></span></div></header>
{corpo}
<footer><div class="wrap">© {datetime.date.today().year} KAO Psicologia · Contenuti di divulgazione: non sostituiscono il parere di uno psicologo · <a href="/privacy/">Privacy</a> · <a href="/termini/">Termini</a></div></footer>
{BANNER}<script>{JS}</script></body></html>"""

os.makedirs(os.path.join(R, 'scegli'), exist_ok=True)
open(os.path.join(R, 'scegli', 'index.html'), 'w').write(pagina)
print('scritto scegli/index.html', len(pagina), 'byte; altri ebook:', len(altri), '; pacchetti:', len(pacc))
