#!/usr/bin/env python3
"""3 dic 2026 (Giorgio): il sito sempre aggiornato DA SOLO. Gli ebook pronti aspettano in dati/in_attesa.json (con la copertina
gia' in img/<slug>.webp). Appena la pagina Gumroad risulta pubblicata (controllo pubblico, niente token), l'ebook passa in
dati/ebook.json e il sito viene rigenerato. Stampa AGGIUNTO <titolo> per ogni ebook entrato."""
import json, os, subprocess, urllib.request

R = os.path.dirname(os.path.abspath(__file__))
A, B = os.path.join(R, 'dati', 'in_attesa.json'), os.path.join(R, 'dati', 'ebook.json')
attesa = json.load(open(A)) if os.path.exists(A) else []
ebook = json.load(open(B))
gia = {x['slug'] for x in ebook}
resta, nuovi = [], []
for x in attesa:
    if x['slug'] in gia:
        continue
    try:
        pag = urllib.request.urlopen(urllib.request.Request(x['link'], headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'ignore')
        pubblicato = 'is_published&quot;:false' not in pag and '"is_published":false' not in pag
    except Exception as e:
        print('non ancora online:', x['titolo'], str(e)[:60]); pubblicato = False
    if pubblicato and os.path.exists(os.path.join(R, 'img', x['slug'] + '.webp')):
        ebook.append(x); nuovi.append(x['titolo'])
    else:
        resta.append(x)
if nuovi:
    json.dump(ebook, open(B, 'w'), ensure_ascii=False, indent=1)
    json.dump(resta, open(A, 'w'), ensure_ascii=False, indent=1)
    subprocess.run(['python3', os.path.join(R, 'genera.py')], check=True)
    for t in nuovi:
        print('AGGIUNTO', t)
else:
    print('nessun ebook nuovo pubblicato')
