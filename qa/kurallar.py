"""Kelime anlamlarını Arapça dilbilgisiyle karşılaştıran kurallar.

Her kural şüpheli satırları (kural, anahtar, karşılık) olarak verir. Şüpheli olmak yanlış
olmak demek değildir. Karar bakildi.tsv ya da duzeltmeler.tsv dosyasında durur.
"""
import collections, re

kucuk = lambda s: s.replace('İ', 'i').replace('I', 'ı').lower().replace('â', 'a').replace('î', 'i').replace('û', 'u').replace('’', "'").replace('i̇', 'i')
parantezsiz = lambda g: re.sub(r'\([^)]*\)', '', g)

TR_ZAMIR = {'1P': r"\b(biz|bize|bizi|bizim|bizden|bizimle|bizde)\b", '1S': r"\b(ben|bana|beni|benim|benden|benimle|bende)\b",
            '2S': r"\b(sen|sana|seni|senin|senden|seninle|sende)\b", '2P': r"\b(siz|size|sizi|sizin|sizden|sizinle|sizde|sizler\w*)\b", '3P': r"\b(onlar\w*)\b"}
TR_EK = {'2P': r"(s[ıiuü]n[ıiuü]z|d[ıiuü]n[ıiuü]z|t[ıiuü]n[ıiuü]z|[ıiuü]n[ıiuü]z(\w{0,3}|dan|den|la|le))\b",
         '1P': r"([dt][ıiuü]k|y[ıiuü]z|r[ıiuü]z|[ıiuü]m[ıiuü]z\w{0,4}|acağız|eceğiz|sak|sek)\b",
         '1S': r"([dt][ıiuü]m|r[ıiuü]m|yorum|acağım|eceğim|[ıi]m[ıi]|[ıi]mda|[ıi]mdan)\b"}
TR_BEKLE = {'1P': r"\bbiz|[dt][ıiuü]k\b|[dt][ıiuü][kğ]|(ız|iz|uz|üz)\b|[ıiuü]?m[ıiuü]z|[ae]l[ıi]m\b|yız|[sr][ae]k\b",
            '1S': r"\bben|\bban|m\b|[ıiuü]m\w{1,4}\b|m[ıiuüae]\b|m['’]|ım\b",
            '2P': r"\bsiz|n[ıiuü]z|[ıiuü]n\b|\byın|kendiniz|iniz", '2S': r"\bsen|\bsan|s[ıiuü]n|n\b|n[ıiuüae]\w{0,3}\b|[ıiuü]n\w{0,4}"}
EN_ZAMIR = {'1S': r"\b(I|me|my|Me|My|myself|mine|Mine)\b", '1P': r"\b(we|us|our|We|Us|Our|ourselves|ours)\b",
            '2': r"\b([Yy]ou|[Yy]our|[Yy]ourself|[Yy]ourselves|[Yy]ours)\b", '3S': r"\b([Hh]e|[Hh]im|[Hh]is|[Ss]he|[Hh]er|[Ii]t|[Ii]ts|[Hh]imself|[Hh]erself|[Ii]tself)\b",
            '3P': r"\b([Tt]hey|[Tt]hem|[Tt]heir|[Tt]hemselves)\b"}
DURTR = set('ve bir bu şu o ki da de için olan oldu olarak ise ile her çok gibi eğer onu ona onun ondan onlar onları onların onlara size sizi sizin biz bize bizi bizim sana seni senin ben beni bana var yok mi mı mu mü daha en ol olur idi değil artık hem'.split())
DUREN = set('the a an and of to in for with that who which is are was were be been has have had do does did not you your they them their he him his it its we us our i my me she her on at by from as or if so then will would shall may can could when those this these what whom whoever whoever one ones any all no but indeed surely certainly verily between among upon over into let'.split())
OLUM_EN = r"\b(not|no|never|none|nor|neither|cannot|without|nothing|lest|besides|[Uu]nless|un\w+|dis\w+)\b"


def etiketler(w): return [t for _, _, x in w for t in x]
def kisi(w):
    P = set()
    for t in etiketler(w):
        m = re.fullmatch(r'([123])(M|F)?([SDP])?', t)
        if m: P.add(m[1] + ('S' if m[3] in ('S', None) else 'P'))
    return P
def kok(w):
    r = [t[5:] for t in etiketler(w) if t.startswith('ROOT:')]
    l = [t[4:] for _, _, x in w for t in x if t.startswith('LEM:') and 'PREF' not in x]
    return r[0] if r else ('L:' + l[-1] if l else None)
def olumsuz_tr(g):
    return bool(re.search(r"değil|\byok|\basla\b|\bsakın|\bne\b|\bhiçbir|m[ae]z|m[ae]d[ıi]|m[ae]y|m[ae]m|m[ae]s[ıi]|\w\W?m[ae]\W?($|[ )(;!?])|m[ıiuü]\)?y[oe]|m[ıi]yor|\(m[ae]|\(m[ıiuü]|m[ae]\)|m[ae]n|m[ae]k?s[ıi]z|\bhiç\b|m[ae]l", g))


def tara(key, AR, TR, EN, G, MEAL):
    """key: (sure, ayet) listesi. AR/TR/EN: ayet ayet kelime listeleri. G: dilbilgisi. MEAL: İngilizce mealler."""
    out = []
    TG = [[kucuk(g) for g in x] for x in TR]
    N = len(key)
    def ek(k, i, j, dil='tr'): out.append((k, f'{key[i][0]}:{key[i][1]}:{j+1}', (TR if dil == 'tr' else EN)[i][j]))
    KISI = [[kisi(w) for w in x] for x in G]; KOK = [[kok(w) for w in x] for x in G]
    for i in range(N):
        n = len(TG[i])
        for j, g in enumerate(TG[i]):
            w = G[i][j]; P = KISI[i][j]; T = etiketler(w); d = parantezsiz(g); neden = set()
            # şahıs ve sayı
            for p, r in TR_ZAMIR.items():
                if p not in P and re.search(r, d): neden.add(p)
            for p, r in TR_EK.items():
                m = re.search(r, d)
                if m and p not in P and not re.search(r'(sız|siz|suz|süz)(lar|ler)?$', m[0]): neden.add(p)
            for p in P:
                if p in TR_BEKLE and not re.search(TR_BEKLE[p], g) and not (p == '2S' and 'IMPV' in T): neden.add('-' + p)
            zam = [t for _, _, x in w if 'PRON' in x for t in x if re.fullmatch('3[MF]?[SPD]', t)]
            if zam and all(t[-1] != 'S' for t in zam) and re.search(r"\b(onu|onun|ona|ondan|onda|onunla|onundur)\b", d): neden.add('3P')
            if '2P' in P and '3P' not in P and re.search(r'(yor|mış|miş|muş|müş|r|cak|cek|kte|kta|mez|maz)\(?l[ae]r\)?$', g): neden.add('lar')
            if neden: ek('şahıs', i, j)
            # olumsuzluk
            if any(t in ('NEG', 'PRO') for t in T):
                if not any(olumsuz_tr(TG[i][q]) for q in range(j, min(n, j + 2))): ek('olumsuzluk', i, j)
            elif re.search(r"\b(değil\w*|yok\w*|asla|sakın)\b|m[ae]z(l[ae]r|s[ıi]n|s[ıi]n[ıi]z)?$|m[ıi]yor|m[ae]d[ıi]|m[ae]yın|m[ae]yin|m[ae]yan|m[ae]yen", d):
                if not any(t in ('NEG', 'PRO', 'INTG', 'EXP', 'LEM:لَّيْسَ', 'LEM:لَيْسَ', 'LEM:غَيْر', 'ROOT:غير', 'LEM:كَلَّا', 'ROOT:دون', 'LEM:إِن', 'LEM:لَوْلَا') for q in range(max(0, j - 4), min(n, j + 3)) for t in etiketler(G[i][q])): ek('olumsuzluk', i, j)
            # İngilizce şahıs
            e = parantezsiz(EN[i][j]); Q = {'2' if p[0] == '2' else p for p in P}; S = {p for p, r in EN_ZAMIR.items() if re.search(r, e)}
            if any(p not in Q and not (p in ('3S', '3P') and Q & {'3S', '3P'}) for p in S) or (S == {'3S'} and '3P' in P and '3S' not in P) or (S == {'3P'} and '3S' in P and '3P' not in P): ek('en-şahıs', i, j, 'en')
            if any(t in ('NEG', 'PRO') for t in T) and not any(re.search(OLUM_EN, EN[i][q].lower()) for q in range(j, min(n, j + 2))): ek('en-olumsuzluk', i, j, 'en')
    # kök ile karşılık: aynı kökün başka hiçbir yerde almadığı karşılıklar
    def govde(g): return {t[:4] for t in re.findall(r"[a-zçğıöşü]+", g.replace('(', '').replace(')', '')) if t not in DURTR and len(t) > 2}
    def egovde(g):
        f = lambda s: {re.sub(r'(ing|ed|es|s|e|y|ies|ied|ly)$', '', t)[:5] for t in re.findall(r"[a-z]+", s) if t not in DUREN and len(t) > 1}
        return f(parantezsiz(g.lower())) or f(g.lower())
    for ad, X, gv in (('kök', TG, govde), ('en-kök', EN, egovde)):
        S = [[gv(g) for g in x] for x in X]; V = collections.defaultdict(collections.Counter); c = collections.Counter()
        for i in range(N):
            for j, k in enumerate(KOK[i]):
                c[k] += 1
                for t in S[i][j]: V[k][t] += 1
        for i in range(N):
            L = len(KOK[i])
            for j, k in enumerate(KOK[i]):
                if not k or not S[i][j] or any(V[k][t] >= 2 for t in S[i][j]): continue
                if ad == 'en-kök':
                    if k.startswith('L:'): continue
                    yan = any(0 <= j + e < L and KOK[i][j + e] != k and EN[i][j + e] != EN[i][j] and any(V[KOK[i][j + e]][t] - (t in S[i][j + e]) >= 2 for t in S[i][j]) for e in (-3, -2, -1, 1, 2, 3))
                    if not yan and S[i][j] & egovde(MEAL[i]): continue
                ek(ad, i, j, 'tr' if ad == 'kök' else 'en')
    # özel adlar
    AD = collections.defaultdict(collections.Counter); yer = collections.defaultdict(list)
    for i in range(N):
        for j, w in enumerate(G[i]):
            for _, _, x in w:
                if 'PN' in x:
                    l = [t for t in x if t.startswith('LEM:')]
                    if l:
                        a = re.sub(r"[^a-zçğıöşü]", '', kucuk(re.sub(r'^(ve|ey) ', '', re.sub(r'[()?!]', '', TR[i][j]), flags=re.I)))[:4]
                        AD[l[0]][a] += 1; yer[l[0]].append((i, j, a))
    for l, X in yer.items():
        for i, j, a in X:
            if AD[l][a] < 3 or AD[l][a] / len(X) < .05: ek('ad', i, j)
    return sorted(set(out))


def bicim(TR, EN, key):
    """Hiç kabul edilmeyen yazım kusurları."""
    k = []
    for i, x in enumerate(key):
        for dil, X in (('tr', TR), ('en', EN)):
            for j, g in enumerate(X[i]):
                s = None
                if not g.strip() or g != g.strip() or '  ' in g: s = 'boş ya da fazla boşluk'
                elif g.count('(') != g.count(')') or re.search(r'\([^)]*\(|\(\s|\s\)|\(\)', g): s = 'parantez'
                elif ';' in g or re.search(r'[.:,]$', g): s = 'noktalama'
                elif dil == 'tr' and re.search(r"[^\w\s()'?!\-,.’]|\w[A-ZÇĞİÖŞÜ]", g): s = 'yabancı harf'
                elif dil == 'tr' and g.endswith("'") and not g.startswith('Tubba'): s = 'sonda kesme'
                elif dil == 'en' and re.search(r"[^\x20-\x7e]|\w\(believe", g): s = 'yabancı harf'
                if s: k.append((s, f'{x[0]}:{x[1]}:{j+1}', g))
    return k
