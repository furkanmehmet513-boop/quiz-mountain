#!/usr/bin/env python3
"""Quiz Mountain statik doğrulama: soru bankası şeması + yerel kaynak bağlantıları.

Kullanım: python tools/validate.py   (depo kökünden çalıştırın)
Harici bağımlılığı yoktur.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


# ---------- 1) sorular.json ----------
data = json.loads((ROOT / 'assets' / 'sorular.json').read_text(encoding='utf-8'))
check('games' in data, 'sorular.json: "games" anahtarı eksik')
for game, prefix in (('flappy', 'FQ-'), ('grammar', 'GC-'), ('knight_rush', 'KR-')):
    qs = data.get('games', {}).get(game)
    check(isinstance(qs, list) and len(qs) == 500, f'{game}: 500 soru bekleniyordu, {len(qs) if isinstance(qs, list) else "yok"} bulundu')
    if not isinstance(qs, list):
        continue
    seen = set()
    for q in qs:
        qid = q.get('id', '?')
        check(isinstance(q.get('id'), str) and q['id'].startswith(prefix), f'{game}/{qid}: id öneki hatalı')
        check(qid not in seen, f'{game}/{qid}: yinelenen id')
        seen.add(qid)
        check(q.get('difficulty') in ('kolay', 'orta', 'zor'), f'{qid}: geçersiz zorluk {q.get("difficulty")!r}')
        opts = q.get('options')
        check(isinstance(opts, list) and len(opts) >= 2 and len(set(opts)) == len(opts), f'{qid}: seçenekler geçersiz')
        ci = q.get('correct')
        check(isinstance(ci, int) and 0 <= ci < len(opts or []), f'{qid}: correct indeksi aralık dışında')
        check(isinstance(q.get('question'), str) and q['question'].strip(), f'{qid}: boş soru')
        check(isinstance(q.get('topic'), str) and q['topic'].strip(), f'{qid}: boş konu')

# ---------- 2) HTML dosyalarında yerel kaynaklar var mı ----------
class RefParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        for key in ('src', 'href'):
            if key in attrs:
                self.refs.append(attrs[key])


SKIP_SCHEMES = ('http://', 'https://', 'mailto:', 'tel:', 'data:', 'javascript:')
for html_file in ROOT.rglob('*.html'):
    if any(part.startswith('.') for part in html_file.relative_to(ROOT).parts):
        continue
    parser = RefParser()
    parser.feed(html_file.read_text(encoding='utf-8'))
    base = html_file.parent
    for ref in parser.refs:
        ref = unquote(ref.split('#', 1)[0].split('?', 1)[0])
        if not ref or ref.startswith(SKIP_SCHEMES):
            continue
        if ref.startswith('/'):
            target = ROOT / ref.lstrip('/')
        else:
            target = (base / ref)
        check(target.exists(), f'{html_file.relative_to(ROOT)}: bulunamayan yerel kaynak: {ref}')
    # index.html'deki <link id="style-x"> için css dosyası var mı
    if html_file.name == 'index.html' and html_file.parent == ROOT:
        for sid in re.findall(r'<link id="(style-[a-z]+)"', html_file.read_text(encoding='utf-8')):
            css = ROOT / 'assets' / 'css' / (sid.replace('style-', '') + '.css')
            check(css.exists(), f'index.html: {sid} için {css.relative_to(ROOT)} bulunamadı')

if errors:
    print(f'BAŞARISIZ: {len(errors)} hata')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print('OK: sorular şeması ve yerel kaynaklar doğrulandı.')
