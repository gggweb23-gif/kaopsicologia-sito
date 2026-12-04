#!/usr/bin/env python3
"""4 dic 2026 (Giorgio): /oggi porta subito all'ebook del video di oggi (link del messaggio automatico «EBOOK» e della bio).
Legge strategia/promo_video.json del repository ambience (pubblico): l'ultima riga e' l'ebook del video piu' recente."""
import json, urllib.request
righe = json.load(urllib.request.urlopen('https://raw.githubusercontent.com/gggweb23-gif/ambience/main/strategia/promo_video.json', timeout=60))
link = [r['link'] for r in righe if r.get('link')][-1].split('?')[0]
# 4 dic: se l'ultimo post/Reel uscito sui social porta un ebook preciso, /oggi segue quello (stesso tema del post appena visto)
try:
    coda = json.load(urllib.request.urlopen('https://raw.githubusercontent.com/gggweb23-gif/ambience/main/social/coda_kao.json', timeout=60))
    usciti = [x for x in coda if x.get('ig') and x.get('ebook') and x.get('tipo') in ('reel', 'immagine', 'carosello')]
    if usciti:
        link = max(usciti, key=lambda x: x.get('dopo', ''))['ebook'].split('?')[0]
except Exception as e:
    print('coda social non letta', e)
pag = f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>L'ebook di oggi · KAO Psicologia</title><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0;url={link}?utm_source=instagram&utm_medium=dm&utm_campaign=kao">
<script>(function(){{var f=new URLSearchParams(location.search).get('utm_source')||'instagram';location.replace('{link}?utm_source='+encodeURIComponent(f)+'&utm_medium=dm&utm_campaign=kao')}})()</script>
</head><body style="font:16px system-ui;padding:24px"><p><a href="{link}">Apri l'ebook di oggi</a></p></body></html>
"""
vecchia = open('oggi/index.html').read() if __import__('os').path.exists('oggi/index.html') else ''
if vecchia != pag:
    open('oggi/index.html', 'w').write(pag); print('oggi ->', link)
