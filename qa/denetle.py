#!/usr/bin/env python3
"""Hatim metin denetimi. Kullanım: python3 qa/denetle.py

--uygula  acik.tsv satırlarını veriye işler ve duzeltmeler.tsv dosyasına taşır
--kilitle bilerek değiştirilen metinlerin yeni özetini kilit.json dosyasına yazar
"""
import collections, difflib, hashlib, json, os, re, sys, urllib.request

QA = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(QA)
sys.path.insert(0, QA)
import kurallar

MORF = 'https://raw.githubusercontent.com/mustafa0x/quran-morphology/8f38b39016824284f9ed16ae15069ff9102c4acf/quran-morphology.txt'
MORF_OZET = '742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f'
DUZ_BAS = ['dil', 'yer', 'arapça', 'eski', 'yeni', 'neden']; BAK_BAS = ['kural', 'yer', 'karşılık']
yol = lambda *a: os.path.join(KOK, *a)
oku = lambda p: json.load(open(yol(p), encoding='utf-8'))
hata = []


def tsv(ad, bas):
    s = open(os.path.join(QA, ad), encoding='utf-8').read().split('\n')
    assert s[0].split('\t') == bas, f'{ad}: başlık satırı bozuk'
    r = [x.split('\t') for x in s[1:] if x]
    for x in r: assert len(x) == len(bas), f'{ad}: sütun sayısı yanlış: {x}'
    return r

def tsv_yaz(ad, bas, r): open(os.path.join(QA, ad), 'w', encoding='utf-8').write('\n'.join('\t'.join(x) for x in [bas] + r) + '\n')
def sira(y): return tuple(map(int, y.split(':')))

def yukle():
    S = oku('sureler.json'); B = S['sure'] + [6236]
    K = [x for j in range(30) for x in oku(f'k/{j}.json')]; E = [x for j in range(30) for x in oku(f'e/{j}.json')]
    key = [(s + 1, i - B[s] + 1) for s in range(114) for i in range(B[s], B[s + 1])]
    return S, K, E, key

def morfoloji():
    p = os.path.join(QA, '.onbellek', 'morfoloji.txt')
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        d = urllib.request.urlopen(MORF, timeout=60).read()
        if hashlib.sha256(d).hexdigest() == MORF_OZET: open(p, 'wb').write(d)
        else: raise SystemExit('Dilbilgisi dosyasının özeti tutmuyor.')
    d = open(p, 'rb').read()
    if hashlib.sha256(d).hexdigest() != MORF_OZET: raise SystemExit('Dilbilgisi dosyası bozulmuş. qa/.onbellek klasörünü silip yeniden dene.')
    Q = collections.defaultdict(lambda: collections.defaultdict(list))
    for l in d.decode().splitlines():
        a, f, p, t = l.split('\t'); s, v, w, _ = map(int, a.split(':')); Q[s, v][w].append((f, p, t.split('|')))
    return Q

HARF = str.maketrans({'ی': 'ي', 'ى': 'ي', 'ک': 'ك', 'ٱ': 'ا', 'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٲ': 'ا', 'ٳ': 'ا', 'ؤ': 'و', 'ئ': 'ي'})
iskelet = lambda t: re.sub('[^ب-غف-نهة]', '', t.translate(HARF))   # yalnızca ünsüzler

def hizala(key, K, Q):
    G = []
    for i, k in enumerate(key):
        q = [Q[k][w] for w in sorted(Q[k])]; n = len(K[i][0])
        if len(q) != n:                       # bizde ayrı yazılan "ba'de mâ" ve "il yâsîn"
            r = []
            for w in q:
                t = ''.join(f for f, _, _ in w)
                r += [w, w] if k == (37, 130) and ' ' in t else [w[:-1], w[-1:]] if re.search('بَعْدَ ?مَا$', t) else [w]
            q = r
        if len(q) != n: hata.append(f'{k[0]}:{k[1]} kelime sayısı dilbilgisi dosyasıyla uyuşmuyor'); q = (q + [[]] * n)[:n]
        G.append(q)
    return G

def ozetler(S, K, E):
    h = lambda x: hashlib.sha256(json.dumps(x, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()
    return {'arapça': h([x[0] for x in K]), 'okunuş tr': h([x[1] for x in K]), 'okunuş en': h([x[0] for x in E]), 'anlam tr': h([x[3] for x in K]), 'anlam en': h([x[2] for x in E]),
            'meal diyanet': h([x[4] for x in K]), 'meal vakıf': h([x[5] for x in K]), 'meal saheeh': h([x[3] for x in E]), 'meal pickthall': h([x[4] for x in E]), 'sureler': h(S)}

EN_VERI = {'okunuş en', 'anlam en', 'meal saheeh', 'meal pickthall'}
def surum(): return dict(re.findall(r"\b(KABUK|EN)='([^']+)'", open(yol('sw.js'), encoding='utf-8').read()))

def kilitle():
    p = os.path.join(QA, 'kilit.json'); yeni = {**ozetler(*yukle()[:3]), 'sürüm': surum()}
    if os.path.exists(p):   # metin değiştiyse telefondaki eski kopya da yenilensin
        eski = json.load(open(p, encoding='utf-8')); fark = {a for a in yeni if a != 'sürüm' and yeni[a] != eski.get(a)}; e = eski.get('sürüm', {})
        for ad, deg in (('EN', fark & EN_VERI), ('KABUK', fark - EN_VERI)):
            if deg and e.get(ad) == yeni['sürüm'][ad]: raise SystemExit(f'Metin değişmiş ({", ".join(sorted(deg))}). Önce sw.js içindeki {ad} sürümünü artır.')
    json.dump(yeni, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('Kilit yazıldı.')


def uygula():
    S, K, E, key = yukle(); ix = {f'{a}:{b}': i for i, (a, b) in enumerate(key)}; D = tsv('duzeltmeler.tsv', DUZ_BAS); A = tsv('acik.tsv', DUZ_BAS)
    for dil, y, ar, eski, yeni, neden in A:
        assert dil in ('tr', 'en') and yeni, f'{y}: dil ya da yeni karşılık eksik'
        a, w = y.rsplit(':', 1); i, w = ix[a], int(w) - 1; g = K[i][3] if dil == 'tr' else E[i][2]
        assert K[i][0][w] == ar, f'{y}: Arapça kelime {K[i][0][w]}, dosyada {ar}'
        assert g[w] == eski, f'{y}: şu anki karşılık "{g[w]}", dosyada "{eski}"'
        g[w] = yeni; o = [x for x in D if x[:2] == [dil, y]]; D = [x for x in D if x[:2] != [dil, y]]
        D.append([dil, y, ar, o[0][3] if o else eski, yeni, neden])
    juz = S['juz'] + [6236]
    for d, X in (('k', K), ('e', E)):
        for j in range(30): json.dump(X[juz[j]:juz[j + 1]], open(yol(d, f'{j}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    tsv_yaz('duzeltmeler.tsv', DUZ_BAS, sorted(D, key=lambda x: (x[0] != 'tr', sira(x[1])))); tsv_yaz('acik.tsv', DUZ_BAS, [])
    print(f'{len(A)} düzeltme işlendi. sw.js içindeki sürüm numaralarını artır, sonra --kilitle çalıştır.')


def denetle():
    S, K, E, key = yukle(); AR = [x[0] for x in K]; TR = [x[3] for x in K]; EN = [x[2] for x in E]
    # 1. bütünlük
    if len(K) != 6236 or len(E) != 6236 or len(S['sure']) != 114: hata.append('ayet ya da sure sayısı yanlış')
    if sum(map(len, AR)) != 77433: hata.append(f'kelime sayısı {sum(map(len, AR))}, 77433 olmalı')
    for i, k in enumerate(key):
        if not len(AR[i]) == len(TR[i]) == len(EN[i]) == len(K[i][2]) == len(E[i][1]): hata.append(f'{k[0]}:{k[1]} kelime ile karşılık sayısı farklı')
        for x in (K[i][1], K[i][4], K[i][5], E[i][0], E[i][3], E[i][4]):
            if not x.strip(): hata.append(f'{k[0]}:{k[1]} boş metin')
    if hata: return
    # 2. kilit: metin habersiz değişmesin
    kilit = json.load(open(os.path.join(QA, 'kilit.json'), encoding='utf-8'))
    for a, h in ozetler(S, K, E).items():
        if kilit.get(a) != h: hata.append(f'kilit: "{a}" değişmiş')
    if kilit.get('sürüm') != surum(): hata.append('kilit: sw.js sürümü değişmiş')
    if surum()['EN'] not in open(yol('index.html'), encoding='utf-8').read(): hata.append('index.html ile sw.js içindeki EN sürümü farklı')
    # 3. görülüp düzeltilmemiş hata kalmasın
    for x in tsv('acik.tsv', DUZ_BAS): hata.append(f'açık hata: {x[0]} {x[1]} "{x[3]}"')
    # 4. düzeltmeler yerinde mi
    ix = {f'{a}:{b}': i for i, (a, b) in enumerate(key)}; D = tsv('duzeltmeler.tsv', DUZ_BAS)
    for dil, y, ar, eski, yeni, _ in D:
        a, w = y.rsplit(':', 1); i, w = ix[a], int(w) - 1; g = (TR if dil == 'tr' else EN)[i][w]
        if AR[i][w] != ar: hata.append(f'düzeltme: {y} Arapça kelime farklı')
        if g != yeni: hata.append(f'düzeltme geri gelmiş: {dil} {y} "{g}", "{yeni}" olmalı')
    # 5. yazım
    for s, y, g in kurallar.bicim(TR, EN, key): hata.append(f'{s}: {y} "{g}"')
    # 6. Arapça kelimeler dilbilgisi dosyasıyla aynı sırada mı
    G = hizala(key, K, morfoloji())
    for i, k in enumerate(key):
        for j, w in enumerate(G[i]):
            a, b = iskelet(''.join(f for f, _, _ in w)), iskelet(AR[i][j])
            if a != b and k != (37, 130) and difflib.SequenceMatcher(None, a, b).ratio() < .6: hata.append(f'{k[0]}:{k[1]}:{j+1} Arapça kelime dilbilgisi dosyasında {"".join(f for f, _, _ in w)}, bizde {AR[i][j]}')
    # 7. dilbilgisi kuralları: her şüpheli satırın yazılı kararı olmalı
    F = kurallar.tara(key, AR, TR, EN, G, [x[3] + ' ' + x[4] for x in E]); B = {tuple(x) for x in tsv('bakildi.tsv', BAK_BAS)}
    for q, y, g in F:
        if (q, y, g) not in B: hata.append(f'bakılmamış ({q}): {y} {AR[ix[y.rsplit(":", 1)[0]]][int(y.rsplit(":", 1)[1]) - 1]} "{g}"')
    for q, y, g in sorted(B - set(F)): hata.append(f'bakildi.tsv eskimiş satır ({q}): {y} "{g}"')
    print(f'{len(K)} ayet, {sum(map(len, AR))} kelime, {len(D)} düzeltme, {len(B)} bakılmış satır')


if __name__ == '__main__':
    if '--uygula' in sys.argv: uygula(); sys.exit()
    if '--kilitle' in sys.argv:
        kilitle(); sys.exit()
    denetle()
    for h in hata[:80]: print('HATA', h)
    print(f'{len(hata)} hata' if hata else 'Hata yok')
    sys.exit(bool(hata))
