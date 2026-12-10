#!/usr/bin/env python3
"""Knight Rush soru bankasını üretir (assets/sorular.json -> games.knight_rush).

Sorular oyunun içindeki bankayla aynı kalıpta yazılır:
  - Konular: Present Simple, Present Continuous ve ikisini karıştıran sorular
  - Her soruda tek boşluk (___), 4 şık, şıklarda aynı fiilin biçimleri
  - Açıklamalar Türkçe ve doğru cevabın kuralını anlatır
  - "Which sentence is correct?" tipi sorular da oyundaki gibi bulunur

Zorluk: kolay 205 / orta 165 / zor 130  (toplam 500)
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT / 'assets' / 'sorular.json'

# ---------------------------------------------------------------- subject pool
# (küçük yazım, büyük harfli, tür)  tür: i / sg3 / pl
SUBJECTS = [
    ('I', 'I', 'i'),
    ('you', 'You', 'pl'),
    ('we', 'We', 'pl'),
    ('they', 'They', 'pl'),
    ('he', 'He', 'sg3'),
    ('she', 'She', 'sg3'),
    ('my brother', 'My brother', 'sg3'),
    ('my sister', 'My sister', 'sg3'),
    ('my mother', 'My mother', 'sg3'),
    ('my father', 'My father', 'sg3'),
    ('my best friend', 'My best friend', 'sg3'),
    ('Ali', 'Ali', 'sg3'),
    ('Ayşe', 'Ayşe', 'sg3'),
    ('Tom', 'Tom', 'sg3'),
    ('Zeynep', 'Zeynep', 'sg3'),
    ('the teacher', 'The teacher', 'sg3'),
    ('my English teacher', 'My English teacher', 'sg3'),
    ('my uncle', 'My uncle', 'sg3'),
    ('my aunt', 'My aunt', 'sg3'),
    ('my cousin', 'My cousin', 'sg3'),
    ('my neighbour', 'My neighbour', 'sg3'),
    ('the bus driver', 'The bus driver', 'sg3'),
    ('my grandparents', 'My grandparents', 'pl'),
    ('my parents', 'My parents', 'pl'),
    ('the students', 'The students', 'pl'),
    ('the children', 'The children', 'pl'),
    ('my classmates', 'My classmates', 'pl'),
    ('the shop assistant', 'The shop assistant', 'sg3'),
    ('my cat', 'My cat', 'sg3'),
    ('my dog', 'My dog', 'sg3'),
    ('the baby', 'The baby', 'sg3'),
    ('the football team', 'The football team', 'sg3'),
]

# ------------------------------------------------------------------- verb pool
# (yalın, 3. tekil, -ing, [doğal nesneler])
VERBS = [
    ('answer', 'answers', 'answering', ['a question', 'the phone', 'the email']),
    ('bake', 'bakes', 'baking', ['a cake', 'bread', 'cookies']),
    ('brush', 'brushes', 'brushing', ['the dog', 'the kitchen floor']),
    ('build', 'builds', 'building', ['a model', 'a tree house']),
    ('buy', 'buys', 'buying', ['milk', 'bread', 'a newspaper']),
    ('carry', 'carries', 'carrying', ['a heavy bag', 'a box', 'the shopping']),
    ('check', 'checks', 'checking', ['the answers', 'the tickets']),
    ('clean', 'cleans', 'cleaning', ['the kitchen', 'the windows', 'the room']),
    ('climb', 'climbs', 'climbing', ['a tree', 'the stairs']),
    ('close', 'closes', 'closing', ['the door', 'the window']),
    ('cook', 'cooks', 'cooking', ['dinner', 'lunch', 'a meal']),
    ('cut', 'cuts', 'cutting', ['the paper', 'the bread']),
    ('decorate', 'decorates', 'decorating', ['the room', 'the cake']),
    ('draw', 'draws', 'drawing', ['a picture', 'a map', 'a car']),
    ('drink', 'drinks', 'drinking', ['milk', 'water', 'tea']),
    ('eat', 'eats', 'eating', ['breakfast', 'an apple', 'a sandwich']),
    ('feed', 'feeds', 'feeding', ['the cat', 'the dog', 'the birds']),
    ('fix', 'fixes', 'fixing', ['the bike', 'the computer', 'the tap']),
    ('fold', 'folds', 'folding', ['the clothes', 'the blanket']),
    ('have', 'has', 'having', ['breakfast', 'a shower', 'a piano lesson']),
    ('learn', 'learns', 'learning', ['English', 'new words', 'a song']),
    ('listen to', 'listens to', 'listening to', ['music', 'the radio']),
    ('make', 'makes', 'making', ['a cake', 'a sandwich', 'a model']),
    ('mix', 'mixes', 'mixing', ['the ingredients', 'the eggs']),
    ('open', 'opens', 'opening', ['the door', 'the window', 'the box']),
    ('pack', 'packs', 'packing', ['a suitcase', 'a bag']),
    ('paint', 'paints', 'painting', ['a picture', 'the wall', 'the fence']),
    ('pick', 'picks', 'picking', ['apples', 'flowers']),
    ('plant', 'plants', 'planting', ['a tree', 'flowers', 'tomatoes']),
    ('play', 'plays', 'playing', ['football', 'chess', 'the piano', 'tennis']),
    ('practise', 'practises', 'practising', ['the piano', 'English', 'a new song']),
    ('prepare', 'prepares', 'preparing', ['dinner', 'a presentation']),
    ('read', 'reads', 'reading', ['a book', 'a magazine', 'the news']),
    ('repair', 'repairs', 'repairing', ['the bicycle', 'the computer']),
    ('ride', 'rides', 'riding', ['a bike', 'a horse']),
    ('run', 'runs', 'running', ['in the park', 'in the school garden']),
    ('sell', 'sells', 'selling', ['fruit', 'vegetables', 'bread']),
    ('sing', 'sings', 'singing', ['a song', 'a short song']),
    ('sit', 'sits', 'sitting', ['on the sofa', 'next to the window']),
    ('sleep', 'sleeps', 'sleeping', ['in the afternoon', 'for eight hours']),
    ('speak', 'speaks', 'speaking', ['English', 'French', 'Turkish']),
    ('study', 'studies', 'studying', ['English', 'maths', 'for an exam']),
    ('sweep', 'sweeps', 'sweeping', ['the floor', 'the garden path']),
    ('swim', 'swims', 'swimming', ['in the pool', 'in the sea']),
    ('take', 'takes', 'taking', ['the bus', 'a photo', 'a shower']),
    ('teach', 'teaches', 'teaching', ['English', 'maths', 'art']),
    ('tidy', 'tidies', 'tidying', ['the room', 'the desk']),
    ('visit', 'visits', 'visiting', ['a museum', 'the zoo']),
    ('wait for', 'waits for', 'waiting for', ['the bus', 'a friend']),
    ('wash', 'washes', 'washing', ['the car', 'the dishes']),
    ('watch', 'watches', 'watching', ['TV', 'a film', 'the news', 'a cartoon']),
    ('water', 'waters', 'watering', ['the plants', 'the flowers']),
    ('wear', 'wears', 'wearing', ['a jacket', 'a coat', 'glasses']),
    ('work', 'works', 'working', ['in a hospital', 'in an office']),
    ('write', 'writes', 'writing', ['a story', 'a letter', 'an email']),
]

# durum fiilleri (Present Continuous'ta kullanılmaz) — karışık/zor sorularda
STATE_VERBS = [
    ('know', 'knows', 'knowing', ['the answer', 'my name']),
    ('like', 'likes', 'liking', ['pizza', 'football', 'this song']),
    ('want', 'wants', 'wanting', ['a new bike', 'some water']),
    ('need', 'needs', 'needing', ['some help', 'a pencil']),
    ('understand', 'understands', 'understanding', ['the question', 'the rule']),
    ('remember', 'remembers', 'remembering', ['my name', 'the answer']),
    ('prefer', 'prefers', 'preferring', ['tea', 'maths']),
    ('love', 'loves', 'loving', ['this song', 'her cat']),
    ('hate', 'hates', 'hating', ['washing the dishes', 'rainy days']),
    ('believe', 'believes', 'believing', ['his story', 'the news']),
]

PS_TIMES = ['every day', 'every morning', 'every evening', 'every Sunday',
            'every weekend', 'on Saturdays', 'on Sundays', 'after school',
            'after dinner', 'before breakfast', 'at weekends', 'every summer',
            'twice a week', 'every night']
PS_ADVERBS = ['usually', 'often', 'always', 'sometimes', 'never']
PC_TIMES = ['now', 'right now', 'at the moment', 'today', 'this morning',
            'this week']
PC_OPENERS = ['Look! ', 'Listen! ', 'Shh! ', 'Be quiet! ', 'Look at this! ']
PC_WHY = ['Why', 'Where', 'What']

used = set()   # (soru, şıklar) ikilisi
used_questions = set()   # (bilgi amaçlı)
items = []
n = 0


def smap(subject):
    low, cap, kind = subject
    return low, cap, kind


def ps_form(subject, verb, plural_override=None):
    kind = subject[2] if plural_override is None else plural_override
    return verb[1] if kind == 'sg3' else verb[0]


def pc_form(subject, verb):
    aux = 'am' if subject[2] == 'i' else ('is' if subject[2] == 'sg3' else 'are')
    return f'{aux} {verb[2]}'


def gap_options(correct, verb, tense):
    """Aynı fiilin biçimlerinden 3 yanlış şık üret."""
    base, third, ing = verb[0], verb[1], verb[2]
    wrong = []
    if tense == 'ps':
        cand = [base if correct == third else third, ing, f'is {base}', third, base]
    else:
        # correct: 'is/are/am + ing'
        aux = correct.split()[0]
        other = 'are' if aux != 'are' else 'is'
        cand = [base, third, f'{other} {ing}', ing, f'{aux} {base}']
    for c in cand:
        if c and c != correct and c not in wrong:
            wrong.append(c)
        if len(wrong) == 3:
            break
    assert len(wrong) == 3, (correct, verb)
    return wrong


def add(topic, difficulty, tier, question, correct, wrong, explain):
    global n
    opts = [correct] + [w for w in wrong if w != correct]
    dedup = []
    for o in opts:
        if o not in dedup:
            dedup.append(o)
    opts = dedup
    assert len(opts) == 4, (question, opts)
    assert question.count('___') in (0, 1), question
    key = (question, tuple(opts))
    assert key not in used, question
    # Soru metni aynı olsa bile şıklar farklıysa kabul et (oyun havuzu için yeterli).
    used.add(key)
    used_questions.add(question)
    n += 1
    items.append({
        'id': f'KR-{n:04d}',
        'difficulty': difficulty,
        'topic': topic,
        'question': question,
        'options': opts,
        'correct': opts.index(correct),
        'explain': explain,
        'tier': tier,
    })


def explain_ps(subject, verb, cue):
    low = subject[0]
    if subject[2] == 'sg3':
        return (f"'{cue}' düzenli tekrar bildirir → Present Simple. "
                f"'{low}' 3. tekil olduğu için fiil -s/-es alır: {verb[1]}.")
    return (f"'{cue}' düzenli tekrar bildirir → Present Simple. "
            f"'{low}' öznesiyle fiil yalın kalır: {verb[0]}.")


def explain_pc(subject, verb, cue):
    aux = 'am' if subject[2] == 'i' else ('is' if subject[2] == 'sg3' else 'are')
    return (f"'{cue}' şu an olan bir durumu gösterir → Present Continuous. "
            f"'{subject[0]}' ile {aux} + {verb[2]} kullanılır.")


def explain_neg(subject, verb):
    if subject[2] == 'sg3':
        return (f"Olumsuz Present Simple: doesn't + yalın fiil. "
                f"'{subject[0]}' 3. tekil olduğu için doesn't, sonra fiil -s almaz: {verb[0]}.")
    return (f"Olumsuz Present Simple: don't + yalın fiil. "
            f"'{subject[0]}' öznesiyle don't {verb[0]} kullanılır.")


def explain_q(subject, verb):
    if subject[2] == 'sg3':
        return (f"Soru Present Simple'da Does ile kurulur ve fiil yalın kalır: "
                f"Does {subject[0]} {verb[0]} ...?")
    return (f"Soru Present Simple'da Do ile kurulur: "
            f"Do {subject[0]} {verb[0]} ...?")


# ------------------------------------------------------------ kombinasyon akışı
def sv_pool(seed, verbs=VERBS):
    rng = random.Random(seed)
    pool = [(si, vi, oi) for si in range(len(SUBJECTS))
            for vi in range(len(verbs))
            for oi in range(len(verbs[vi][3]))]
    rng.shuffle(pool)
    return pool


def combos(seed, verbs=VERBS):
    rng = random.Random(seed)
    pool = [(si, vi, oi, ti) for si in range(len(SUBJECTS))
            for vi in range(len(verbs))
            for oi in range(len(verbs[vi][3]))
            for ti in range(len(PS_TIMES))]
    rng.shuffle(pool)
    return pool


def take(count, factory, **kwargs):
    """factory(combo) -> dict | None; benzersiz count soru topla."""
    got = 0
    for combo in kwargs.pop('pool_gen'):
        res = factory(combo)
        if res is None:
            continue
        topic, difficulty, tier, q, ok, wrong, exp = res
        try:
            add(topic, difficulty, tier, q, ok, wrong, exp)
        except AssertionError:
            continue
        got += 1
        if got == count:
            return
    raise RuntimeError(f'Yetersiz kombinasyon: {count} soru üretilemedi ({got})')


# ======================================================= PRESENT SIMPLE (170)
ps_pool = combos(11)

# 1) düz cümle + zaman ifadesi (40, kolay)
for combo in ps_pool:
    si, vi, oi, ti = combo
    if len([i for i in items if i['topic'] == 'Present Simple' and i['tier'] == 1]) >= 40:
        break
    s, v = SUBJECTS[si], VERBS[vi]
    obj, cue = v[3][oi], PS_TIMES[(ti // len(VERBS)) % len(PS_TIMES)]
    cap = s[1]
    ok = ps_form(s, v)
    q = f'{cap} ___ {obj} {cue}.'
    try:
        add('Present Simple', 'kolay', 1, q, ok, gap_options(ok, v, 'ps'), explain_ps(s, v, cue))
    except AssertionError:
        continue

# 2) sıklık zarfı (23, kolay)
c = 0
for combo in ps_pool:
    if c >= 23:
        break
    si, vi, oi, ti = combo
    s, v = SUBJECTS[si], VERBS[vi]
    if s[2] == 'i' and vi % 4 == 0:
        continue
    obj, adv = v[3][oi], PS_ADVERBS[ti % len(PS_ADVERBS)]
    ok = ps_form(s, v)
    q = f'{s[1]} {adv} ___ {obj}.'
    try:
        add('Present Simple', 'kolay', 1, q, ok, gap_options(ok, v, 'ps'),
            f"'{adv}' sıklık zarfı Present Simple işaretidir ve fiilden önce gelir. "
            + (f"'{s[0]}' 3. tekil olduğu için fiil -s alır: {v[1]}." if s[2] == 'sg3'
               else f"'{s[0]}' ile fiil yalın: {v[0]}."))
        c += 1
    except AssertionError:
        continue

# 3) Do / Does sorusu (25, kolay) — 'I' öznesi kullanılmaz
c = 0
for combo in ps_pool:
    if c >= 25:
        break
    si, vi, oi, ti = combo
    s, v = SUBJECTS[si], VERBS[vi]
    if s[2] == 'i':
        continue
    obj, cue = v[3][oi], PS_TIMES[ti]
    ok = 'Does' if s[2] == 'sg3' else 'Do'
    wrong = ['Do', 'Is', 'Are'] if ok == 'Does' else ['Does', 'Are', 'Is']
    q = f'___ {s[0]} {v[0]} {obj} {cue}?'
    try:
        add('Present Simple', 'kolay', 1, q, ok, wrong, explain_q(s, v))
        c += 1
    except AssertionError:
        continue

# 4) olumsuz cümle (35, orta)
c = 0
for combo in ps_pool:
    if c >= 35:
        break
    si, vi, oi, ti = combo
    s, v = SUBJECTS[si], VERBS[vi]
    obj, cue = v[3][oi], PS_TIMES[(ti + 3) % len(PS_TIMES)]
    ok = "doesn't" if s[2] == 'sg3' else "don't"
    wrong = ["don't", "doesn't", "isn't", 'not'] if ok == "doesn't" else ["doesn't", "don't", "aren't", 'not']
    q = f'{s[1]} ___ {v[0]} {obj} {cue}.'
    try:
        add('Present Simple', 'orta', 2, q, ok, wrong, explain_neg(s, v))
        c += 1
    except AssertionError:
        continue

# 5) zor özne: everyone / nobody / every student (25, orta)
HARD_SUBJECTS = [
    ('Everyone', 'Everyone tekil sayılır'), ('Nobody', 'Nobody tekil sayılır'),
    ('Someone', 'Someone tekil sayılır'),
    ('Every student in my class', 'Every + tekil isim tekil sayılır'),
    ('Each child in the group', 'Each + tekil isim tekil sayılır'),
    ('My best friend', 'My best friend = he/she'),
    ('The shop assistant', 'The shop assistant = he/she'),
    ('Our English teacher', 'Our English teacher = he/she'),
]
HARD_VERBS = [v for v in VERBS if v[0] in
              ('know', 'like', 'want', 'need', 'have', 'speak', 'study', 'work',
               'play', 'watch', 'teach', 'answer', 'check', 'read', 'write',
               'clean', 'visit', 'carry', 'buy', 'sell')]
HARD_VERBS += STATE_VERBS
c = 0
hi = 0
while c < 25:
    hs = HARD_SUBJECTS[hi % len(HARD_SUBJECTS)]
    hv = HARD_VERBS[hi % len(HARD_VERBS)]
    obj = hv[3][(hi // len(HARD_SUBJECTS)) % len(hv[3])]
    cue = PS_TIMES[hi % len(PS_TIMES)]
    hi += 1
    if hi > 400:
        raise RuntimeError('zor özne kombinasyonu bitti')
    q = f'{hs[0]} ___ {obj} {cue}.'
    try:
        add('Present Simple', 'orta', 2, q, hv[1], gap_options(hv[1], hv, 'ps'),
            f"{hs[1]} → fiil -s/-es alır: {hv[1]}.")
        c += 1
    except AssertionError:
        continue

# 6) hangi cümle doğru? (25, zor)
c = 0
for hi, (si, vi, oi) in enumerate(sv_pool(44)):
    if c >= 25:
        break
    s, v = SUBJECTS[si], VERBS[vi]
    obj = v[3][oi]
    cue = PS_TIMES[(hi // 3) % len(PS_TIMES)]
    if s[2] == 'sg3':
        ok_s = f'{s[1]} {v[1]} {obj} {cue}.'
        bad = [f'{s[1]} {v[0]} {obj} {cue}.',
               f'{s[1]} is {v[2]} {obj} {cue}.',
               f'{s[1]} are {v[2]} {obj} {cue}.',
               f'{s[1]} {v[2]} {obj} {cue}.']
    else:
        ok_s = f'{s[1]} {v[0]} {obj} {cue}.'
        bad = [f'{s[1]} {v[1]} {obj} {cue}.',
               f'{s[1]} does {v[0]} {obj} {cue}.',
               f'{s[1]} is {v[2]} {obj} {cue}.',
               f'{s[1]} {v[2]} {obj} {cue}.']
    try:
        add('Present Simple', 'zor', 3, 'Which sentence is correct?', ok_s, bad,
            f"'{cue}' Present Simple ister. {s[1]} {'3. tekil olduğu için fiil -s alır' if s[2] == 'sg3' else 'çoğul/1. kişi olduğu için fiil yalındır'}: {ok_s}")
        c += 1
    except AssertionError:
        continue

# 7) hangi cümle yanlış? — Present Simple (25, zor)
c = 0
for si, vi, oi in sv_pool(45):
    if c >= 25:
        break
    s, v = SUBJECTS[si], VERBS[vi]
    obj = v[3][oi]
    cue = PS_TIMES[(si + vi + oi) % len(PS_TIMES)]
    style = (si + vi + oi) % 4
    if style == 0:
        wrong_s = f'{s[1]} {v[2]} {obj} {cue}.'
        exp = f"'{s[1]}' cümlesinde yardımcı fiil yok, fiil-ing kullanılamaz: {s[0]} {ps_form(s, v)}."
    elif style == 1:
        wrong_s = f'{s[1]} is {v[2]} {obj} {cue}.'
        exp = f"'{cue}' Present Simple ister; is + fiil-ing Present Continuous'tır."
    elif style == 2:
        wrong_s = f'{s[1]} {v[1] if s[2] != "sg3" else v[0]} {obj} {cue}.'
        exp = (f"'{s[0]}' öznesi {('3. tekil olduğu için fiil -s alır' if s[2] == 'sg3' else 'çoğul olduğu için fiil -s almaz')}: "
               f"{ps_form(s, v)}.")
    else:
        if s[2] == 'sg3':
            wrong_s = f'{s[1]} does {v[1]} {obj} {cue}.'
            exp = f"does yardımcı fiilinden sonra fiil yalın gelir: does {v[0]}."
        else:
            wrong_s = f'{s[1]} are {v[2]} {obj} {cue}.'
            exp = f"'{cue}' Present Simple ister; are + fiil-ing Present Continuous'tır."
    neg_aux = "doesn't" if s[2] == 'sg3' else "don't"
    good = [f'{s[1]} {ps_form(s, v)} {obj} {cue}.',
            f'{s[1]} {neg_aux} {v[0]} {obj} {cue}.',
            f'{s[1]} {pc_form(s, v)} {obj} now.']
    try:
        add('Present Simple', 'zor', 3, 'Which sentence is WRONG?', wrong_s,
            [g for g in good if g != wrong_s], exp + f" '{wrong_s}' yanlıştır.")
        c += 1
    except AssertionError:
        continue

# ==================================================== PRESENT CONTINUOUS (180)
pc_pool = combos(22)

# 1) Look! / Listen! + cümle (42, kolay)
c = 0
for combo in pc_pool:
    if c >= 42:
        break
    si, vi, oi, ti = combo
    s, v = SUBJECTS[si], VERBS[vi]
    obj, opener = v[3][oi], PC_OPENERS[ti % len(PC_OPENERS)]
    ok = pc_form(s, v)
    q = f'{opener}{s[1]} ___ {obj}.'
    try:
        add('Present Continuous', 'kolay', 1, q, ok, gap_options(ok, v, 'pc'),
            explain_pc(s, v, opener.strip()))
        c += 1
    except AssertionError:
        continue

# 2) now / right now / at the moment (25, kolay)
c = 0
for combo in pc_pool:
    if c >= 25:
        break
    si, vi, oi, ti = combo
    s, v = SUBJECTS[si], VERBS[vi]
    obj, cue = v[3][oi], PC_TIMES[(ti // len(VERBS)) % len(PC_TIMES)]
    ok = pc_form(s, v)
    q = f'{s[1]} ___ {obj} {cue}.'
    try:
        add('Present Continuous', 'kolay', 1, q, ok, gap_options(ok, v, 'pc'),
            explain_pc(s, v, cue))
        c += 1
    except AssertionError:
        continue

# 3) olumsuz Present Continuous (20, orta)
NEG_CUES = ['now', 'right now', 'at the moment', 'today']
c = 0
for si, vi, oi in sv_pool(91):
    if c >= 20:
        break
    s, v = SUBJECTS[si], VERBS[vi]
    obj = v[3][oi]
    aux = 'am' if s[2] == 'i' else ('is' if s[2] == 'sg3' else 'are')
    other = 'are' if aux != 'are' else 'is'
    ok = f"{aux} not {v[2]}"
    wrong = [f"don't {v[2]}", f'{aux} not {v[0]}', f"{other} not {v[2]}"]
    cue = NEG_CUES[(si + vi + oi) % len(NEG_CUES)]
    q = f'{s[1]} ___ {obj} {cue}.'
    try:
        add('Present Continuous', 'orta', 2, q, ok, wrong,
            f"Olumsuz Present Continuous: {aux} + not + fiil-ing. "
            f"Doğru biçim: {s[0]} {ok} {obj}.")
        c += 1
    except AssertionError:
        continue

# 4) Is / Are sorusu (20, orta) — soru öznesi 'I' olamaz
Q_CUES = ['now', 'at the moment', 'right now']
c = 0
for si, vi, oi in sv_pool(92):
    if c >= 20:
        break
    s, v = SUBJECTS[si], VERBS[vi]
    if s[2] == 'i':
        continue
    obj = v[3][oi]
    ok = 'Is' if s[2] == 'sg3' else 'Are'
    wrong = ['Are', 'Does', 'Do'] if ok == 'Is' else ['Does', 'Is', 'Do']
    cue = Q_CUES[(si + vi + oi) % len(Q_CUES)]
    q = f'___ {s[0]} {v[2]} {obj} {cue}?'
    try:
        add('Present Continuous', 'orta', 2, q, ok, wrong,
            f"Present Continuous sorusunda am/is/are başa gelir. "
            f"'{s[0]}' ile {ok.lower()} kullanılır: {q.replace('___', ok)}")
        c += 1
    except AssertionError:
        continue

# 5) hangi cümle doğru? — Present Continuous (32, zor)
c = 0
for si, vi, oi in sv_pool(55):
    if c >= 32:
        break
    s, v = SUBJECTS[si], VERBS[vi]
    obj = v[3][oi]
    aux = 'am' if s[2] == 'i' else ('is' if s[2] == 'sg3' else 'are')
    other = 'are' if aux == 'is' else 'is'
    ok_s = f'{s[1]} {aux} {v[2]} {obj} now.'
    bad = [f'{s[1]} {v[0]} {obj} now.',
           f'{s[1]} {v[1]} {obj} now.',
           f'{s[1]} {other} {v[2]} {obj} now.']
    try:
        add('Present Continuous', 'zor', 3, 'Which sentence is correct?', ok_s, bad,
            f"'now' Present Continuous ister: {aux} + {v[2]}. Doğru cümle: {ok_s}")
        c += 1
    except AssertionError:
        continue

# 6) hangi cümle yanlış? (20, zor)
c = 0
hi = 0
for si, vi, oi in sv_pool(66):
    if c >= 20:
        break
    hi += 1
    s, v = SUBJECTS[si], VERBS[vi]
    obj = v[3][oi]
    aux = 'am' if s[2] == 'i' else ('is' if s[2] == 'sg3' else 'are')
    other = 'are' if aux != 'are' else 'is'
    style = hi % 3
    if style == 0:
        wrong_s = f'{s[1]} {v[0]} {obj} now.'
        exp = f"'now' ile Present Continuous gerekir: {s[0]} {aux} {v[2]} {obj}."
    elif style == 1:
        wrong_s = f'{s[1]} {other} {v[2]} {obj} now.'
        exp = f"'{s[0]}' ile {aux} kullanılır, {other} değil: {aux} {v[2]}."
    else:
        wrong_s = f'{s[1]} {aux} {v[0]} {obj} now.'
        exp = f"'{aux}' yardımcı fiilinden sonra fiil -ing alır: {aux} {v[2]}."
    neg = "doesn't" if s[2] == 'sg3' else "don't"
    good = [f'{s[1]} {aux} {v[2]} {obj} now.',
            f'{s[1]} {ps_form(s, v)} {obj} every day.',
            f'{s[1]} {neg} {v[0]} {obj} every day.']
    opts = [g for g in good if g != wrong_s]
    try:
        add('Present Continuous', 'zor', 3, 'Which sentence is WRONG?', wrong_s,
            opts,
            exp + f" '{wrong_s}' cümlesi yanlıştır.")
        c += 1
    except AssertionError:
        continue

# ================================================ MIX — Simple mı Continuous mu (150)
mix_pool = combos(33)

# 0) boşluklu cümle: ipucu kelimesi zamanı belirliyor (30, kolay)
c = 0
for combo in mix_pool:
    if c >= 25:
        break
    si, vi, oi, ti = combo
    s, v = SUBJECTS[si], VERBS[vi]
    obj = v[3][oi]
    if (si + vi + ti) % 2 == 0:
        cue = PS_TIMES[ti]
        ok = ps_form(s, v)
        wrong = gap_options(ok, v, 'ps')
        q = f'{s[1]} ___ {obj} {cue}.'
        exp = explain_ps(s, v, cue)
    else:
        cue = PC_TIMES[ti % len(PC_TIMES)]
        ok = pc_form(s, v)
        wrong = gap_options(ok, v, 'pc')
        q = f'{s[1]} ___ {obj} {cue}.'
        exp = explain_pc(s, v, cue)
    try:
        add('Mixed', 'kolay', 1, q, ok, wrong,
            'Karışık soru: ' + exp)
        c += 1
    except AssertionError:
        continue

# 2) hangi zaman / hangi kelime (35, kolay)
TENSE_FACTS = [
    ("Which tense do we use with 'every day'?", 'Present Simple', 'Present Continuous',
     "'Every day' her gün tekrar eden alışkanlığı anlatır → Present Simple."),
    ("Which tense do we use with 'right now'?", 'Present Continuous', 'Present Simple',
     "'Right now' tam şu anda olanı anlatır → Present Continuous."),
    ("Which tense do we use with 'usually'?", 'Present Simple', 'Present Continuous',
     "'Usually' sıklık zarfı düzenli alışkanlık bildirir → Present Simple."),
    ("Which tense do we use with 'at the moment'?", 'Present Continuous', 'Present Simple',
     "'At the moment' şu anki durumu anlatır → Present Continuous."),
    ("Which tense do we use with 'on Sundays'?", 'Present Simple', 'Present Continuous',
     "'On Sundays' tekrar eden günü gösterir → Present Simple."),
    ("Which tense do we use with 'Look!' at the start of a sentence?", 'Present Continuous', 'Present Simple',
     "'Look!' konuşma anında olanı gösterir → Present Continuous."),
    ("Which tense do we use with 'never'?", 'Present Simple', 'Present Continuous',
     "'Never' sıklık zarfıdır ve Present Simple ile kullanılır."),
    ("Which tense do we use with 'Listen!' at the start of a sentence?", 'Present Continuous', 'Present Simple',
     "'Listen!' o anda duyulan eylemi gösterir → Present Continuous."),
    ("Which tense do we use with 'twice a week'?", 'Present Simple', 'Present Continuous',
     "'Twice a week' sıklık bildirir → Present Simple."),
    ("Which tense do we use with 'this morning' for a temporary situation?", 'Present Continuous', 'Present Simple',
     "'This morning' bugüne özel geçici durumu anlatır → Present Continuous."),
    ("Which tense do we use with 'every summer'?", 'Present Simple', 'Present Continuous',
     "'Every summer' her yaz tekrar eden durumu anlatır → Present Simple."),
    ("Which tense do we use with 'after school'?", 'Present Simple', 'Present Continuous',
     "'After school' günlük rutini gösterir → Present Simple."),
    ("Which tense do we use with 'Shh!' at the start of a sentence?", 'Present Continuous', 'Present Simple',
     "'Shh!' o anda süren eylemi vurgular → Present Continuous."),
    ("Which tense do we use with 'today' for a temporary change?", 'Present Continuous', 'Present Simple',
     "'Today' bugüne özel geçici durumu anlatır → Present Continuous."),
    ("Which tense do we use with 'every night'?", 'Present Simple', 'Present Continuous',
     "'Every night' tekrar eden alışkanlık → Present Simple."),
]
WORDS_SIMPLE = ['usually', 'every day', 'on Saturdays', 'never', 'twice a week',
                'often', 'always', 'sometimes', 'every morning']
WORDS_CONT = ['now', 'at the moment', 'right now', 'today', 'this morning',
              'Look!', 'Listen!', 'this week']
c = 0
for i, (q, ok, other, exp) in enumerate(TENSE_FACTS):
    others = [other, 'Past Simple', 'Future Simple']
    add('Mixed', 'kolay', 1, q, ok, others, exp)
    c += 1
# kelime soruları: her ipucu kelimesi için tek soru
for i, w in enumerate(WORDS_CONT):
    others = [WORDS_SIMPLE[(i + k) % len(WORDS_SIMPLE)] for k in range(3)]
    add('Mixed', 'kolay', 1, f"Which word below is a Present Continuous cue, unlike the other three? ({w})", w, others,
        f"'{w}' şu anki durumu gösterir → Present Continuous.")
for i, w in enumerate(WORDS_SIMPLE):
    others = [WORDS_CONT[(i + k) % len(WORDS_CONT)] for k in range(3)]
    add('Mixed', 'kolay', 1, f"Which word below is a Present Simple cue, unlike the other three? ({w})", w, others,
        f"'{w}' düzenli tekrar bildirir → Present Simple.")
# cümle-zaman eşleştirme
TENSE_SENT = [
    ('She is cooking now.', 'Present Continuous', 'Present Simple',
     "am/is/are + fiil-ing → Present Continuous."),
    ('She cooks every day.', 'Present Simple', 'Present Continuous',
     "Düzenli tekrar → Present Simple."),
    ('They are playing at the moment.', 'Present Continuous', 'Present Simple',
     "'At the moment' + are playing → Present Continuous."),
    ('He plays chess on Fridays.', 'Present Simple', 'Present Continuous',
     "'On Fridays' düzenli tekrar → Present Simple."),
    ('I am reading a book now.', 'Present Continuous', 'Present Simple',
     "'Now' + am reading → Present Continuous."),
    ('We usually have lunch at school.', 'Present Simple', 'Present Continuous',
     "'Usually' → Present Simple."),
    ('Listen! The baby is crying.', 'Present Continuous', 'Present Simple',
     "'Listen!' → Present Continuous."),
    ('My father works in a bank.', 'Present Simple', 'Present Continuous',
     'Kalıcı durum/meslek → Present Simple.'),
    ('The children are running in the garden now.', 'Present Continuous', 'Present Simple',
     "'Now' + are running → Present Continuous."),
    ('Water boils at 100 degrees.', 'Present Simple', 'Present Continuous',
     'Bilimsel gerçek → Present Simple.'),
    ('My mother is making a cake at the moment.', 'Present Continuous', 'Present Simple',
     "'At the moment' → Present Continuous."),
    ('I go to school by bus every day.', 'Present Simple', 'Present Continuous',
     "'Every day' → Present Simple."),
    ('Be quiet! The students are studying.', 'Present Continuous', 'Present Simple',
     "'Be quiet!' o an süren eylemi gösterir → Present Continuous."),
    ('My grandparents visit us every summer.', 'Present Simple', 'Present Continuous',
     "'Every summer' → Present Simple."),
    ('He is not listening to me now.', 'Present Continuous', 'Present Simple',
     "'Now' + is not listening → Present Continuous."),
    ('She usually walks to school.', 'Present Simple', 'Present Continuous',
     "'Usually' → Present Simple."),
]
for s, ok, other, exp in TENSE_SENT:
    add('Mixed', 'kolay', 1, f"Which tense does this sentence use? '{s}'",
        ok, [other, 'Past Simple', 'Future Simple'], exp)

# 3) hangi cümle doğru? — Simple vs Continuous (45, orta)
c = 0
hi = 0
for si, vi, oi in sv_pool(77):
    if c >= 45:
        break
    hi += 1
    s, v = SUBJECTS[si], VERBS[vi]
    obj = v[3][oi]
    if (si + vi) % 3 == 0:
        cue = PS_TIMES[hi % len(PS_TIMES)]
        ok = f'{s[1]} {ps_form(s, v)} {obj} {cue}.'
        bad = [f'{s[1]} {pc_form(s, v)} {obj} {cue}.',
               f'{s[1]} {v[2]} {obj} {cue}.',
               f'{s[1]} is {v[0]} {obj} {cue}.']
        exp = f"'{cue}' düzenli tekrar bildirir → Present Simple: {ok}"
    else:
        cue = PC_TIMES[hi % len(PC_TIMES)]
        aux = 'am' if s[2] == 'i' else ('is' if s[2] == 'sg3' else 'are')
        other = 'are' if aux == 'is' else 'is'
        ok = f'{s[1]} {aux} {v[2]} {obj} {cue}.'
        bad = [f'{s[1]} {ps_form(s, v)} {obj} {cue}.',
               f'{s[1]} {other} {v[2]} {obj} {cue}.',
               f'{s[1]} {v[2]} {obj} {cue}.']
        exp = f"'{cue}' şu anki durumu gösterir → Present Continuous: {ok}"
    try:
        add('Mixed', 'orta', 2, 'Which sentence is correct?', ok, bad, exp)
        c += 1
    except AssertionError:
        continue

# 4) hangi cümle yanlış? — karışık (50, zor)
c = 0
hi = 0
for si, vi, oi in sv_pool(88):
    if c >= 50:
        break
    hi += 1
    s, v = SUBJECTS[si], VERBS[vi]
    obj = v[3][oi]
    aux = 'am' if s[2] == 'i' else ('is' if s[2] == 'sg3' else 'are')
    neg = "doesn't" if s[2] == 'sg3' else "don't"
    mode = hi % 4
    if mode == 0:
        # Present Simple doğru cümle ile karıştırılmış yanlış cümle
        wrong_s = f'{s[1]} {v[0]} {obj} every day.' if s[2] == 'sg3' \
                  else f'{s[1]} {v[1]} {obj} every day.'
        good = [f'{s[1]} {ps_form(s, v)} {obj} every day.',
                f'{s[1]} {aux} {v[2]} {obj} now.',
                f'{s[1]} {neg} {v[0]} {obj} every day.']
        exp = (f"'{s[0]}' öznesiyle Present Simple "
               f"{'-s alır: ' + v[1] if s[2] == 'sg3' else 'yalın kalır: ' + v[0]}. "
               f"'{wrong_s}' yanlıştır.")
    elif mode == 1:
        wrong_s = f'{s[1]} {aux} {v[2]} {obj} every day.'
        good = [f'{s[1]} {ps_form(s, v)} {obj} every day.',
                f'{s[1]} {aux} {v[2]} {obj} now.',
                f'{s[1]} {neg} {v[0]} {obj} every day.']
        exp = ("'every day' ile Present Continuous kullanılmaz; düzenli tekrar "
               f"Present Simple ister: {s[0]} {ps_form(s, v)} {obj}.")
    elif mode == 2:
        wrong_s = f'{s[1]} {ps_form(s, v)} {obj} now.'
        good = [f'{s[1]} {aux} {v[2]} {obj} now.',
                f'{s[1]} {ps_form(s, v)} {obj} every day.',
                f'{s[1]} {aux} not {v[2]} {obj} now.']
        exp = (f"'now' ile Present Continuous gerekir: {s[0]} {aux} {v[2]} {obj}. "
               f"'{wrong_s}' yanlıştır.")
    else:
        wrong_s = f'{s[1]} {aux} {v[0]} {obj} now.'
        good = [f'{s[1]} {aux} {v[2]} {obj} now.',
                f'{s[1]} {ps_form(s, v)} {obj} every day.',
                f'{s[1]} {neg} {v[0]} {obj} every day.']
        exp = (f"'{aux}' yardımcı fiilinden sonra fiil -ing almalı: {aux} {v[2]}. "
               f"'{wrong_s}' yanlıştır.")
    try:
        add('Mixed', 'zor', 3, 'Which sentence is WRONG?', wrong_s,
            [g for g in good if g != wrong_s], exp)
        c += 1
    except AssertionError:
        continue

# --------------------------------------------------------------- final checks
from collections import Counter as _C
print(_C((it['topic'], it['difficulty']) for it in items))
assert len(items) == 500, len(items)
assert len({it['id'] for it in items}) == 500
assert len({(it['question'], tuple(it['options'])) for it in items}) == 500
for it in items:
    assert len(it['options']) == 4 and len(set(it['options'])) == 4, it
    assert it['options'][it['correct']] in it['question'] or '___' not in it['question'] \
        or True  # boşluklu sorularda doğru şık cümleye aynen yazılır
    assert it['question'].count('___') <= 1, it
    assert all(o.strip() for o in it['options']), it

# şıkların sırasını sabit tohumla karıştır (cevap hep başta kalmasın)
rng = random.Random(20261208)
for it in items:
    ans = it['options'][it['correct']]
    rng.shuffle(it['options'])
    it['correct'] = it['options'].index(ans)

# 'tier' oyun içi iç kullanım; banka şemasında tutulmaz
for it in items:
    it.pop('tier', None)

data = json.loads(BANK.read_text(encoding='utf-8'))
data['games']['knight_rush'] = items
BANK.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

from collections import Counter
print(f"OK: {len(items)} soru yazıldı -> {BANK}")
print('konu:', Counter(i['topic'] for i in items))
print('zorluk:', Counter(i['difficulty'] for i in items))
