#!/usr/bin/env python3
"""Grammar Astronaut soru bankasını yeniden üretir.

Diğer oyunlarla (Flappy / Grammar Clash) aynı tarz: günlük dilbilgisi
soruları, uzay/astronot teması YOK. Fiil-nesne eşleşmeleri diğer
oyunlarda gerçekten kullanılan doğal çiftlerden alınır.

Konu dağılımı (toplam 500):
  Present Simple           100  (kolay 100)
  Present Continuous       100  (kolay 50 + orta 50)
  Past Simple               50  (orta)
  Future                    50  (orta)
  Present Simple negative   50  (orta)
  Present Simple question   50  (zor)
  Past Simple question      50  (zor)
  Modal verbs               50  (zor)
Zorluk: kolay 150 / orta 200 / zor 150
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT / 'assets' / 'sorular.json'

# (yalın, 3.tekil, -ing, geçmiş) + doğal nesneler (diğer oyunlardan alınmıştır)
VERB_OBJECTS = [
    ('answer', 'answers', 'answering', 'answered', ['a question']),
    ('bake', 'bakes', 'baking', 'baked', ['bread', 'a cake']),
    ('brush', 'brushes', 'brushing', 'brushed', ['the dog']),
    ('build', 'builds', 'building', 'built', ['a model']),
    ('carry', 'carries', 'carrying', 'carried', ['a bag', 'a box']),
    ('check', 'checks', 'checking', 'checked', ['the answers']),
    ('clean', 'cleans', 'cleaning', 'cleaned', ['the kitchen', 'the room']),
    ('climb', 'climbs', 'climbing', 'climbed', ['a hill']),
    ('close', 'closes', 'closing', 'closed', ['the door', 'the window']),
    ('cook', 'cooks', 'cooking', 'cooked', ['dinner', 'a meal']),
    ('cut', 'cuts', 'cutting', 'cut', ['the paper']),
    ('decorate', 'decorates', 'decorating', 'decorated', ['the room']),
    ('design', 'designs', 'designing', 'designed', ['a poster']),
    ('draw', 'draws', 'drawing', 'drew', ['a map', 'a picture', 'a flower']),
    ('feed', 'feeds', 'feeding', 'fed', ['the cat', 'the dog']),
    ('fix', 'fixes', 'fixing', 'fixed', ['the computer']),
    ('fold', 'folds', 'folding', 'folded', ['a blanket']),
    ('learn', 'learns', 'learning', 'learnt', ['a new song', 'English']),
    ('make', 'makes', 'making', 'made', ['a cake']),
    ('mix', 'mixes', 'mixing', 'mixed', ['the ingredients']),
    ('move', 'moves', 'moving', 'moved', ['a chair']),
    ('open', 'opens', 'opening', 'opened', ['the window', 'the door']),
    ('pack', 'packs', 'packing', 'packed', ['a suitcase', 'a bag']),
    ('paint', 'paints', 'painting', 'painted', ['a wall', 'a picture']),
    ('pick', 'picks', 'picking', 'picked', ['an apple', 'a flower']),
    ('plant', 'plants', 'planting', 'planted', ['a tree', 'a flower']),
    ('play', 'plays', 'playing', 'played', ['chess', 'the piano']),
    ('polish', 'polishes', 'polishing', 'polished', ['the table']),
    ('practise', 'practises', 'practising', 'practised', ['a dance', 'the piano']),
    ('prepare', 'prepares', 'preparing', 'prepared', ['a meal', 'a presentation']),
    ('read', 'reads', 'reading', 'read', ['a book', 'a magazine']),
    ('repair', 'repairs', 'repairing', 'repaired', ['a broken bicycle']),
    ('ride', 'rides', 'riding', 'rode', ['a bicycle']),
    ('sort', 'sorts', 'sorting', 'sorted', ['the papers']),
    ('study', 'studies', 'studying', 'studied', ['English']),
    ('sweep', 'sweeps', 'sweeping', 'swept', ['the floor']),
    ('take', 'takes', 'taking', 'took', ['a photograph']),
    ('visit', 'visits', 'visiting', 'visited', ['a museum']),
    ('wash', 'washes', 'washing', 'washed', ['the car']),
    ('watch', 'watches', 'watching', 'watched', ['a film', 'a documentary']),
    ('water', 'waters', 'watering', 'watered', ['the plants']),
    ('write', 'writes', 'writing', 'wrote', ['a story', 'a letter']),
]
N_VERBS = len(VERB_OBJECTS)
assert N_VERBS == 42, N_VERBS


def pick(i):
    """i. soru için (verb, object) seç: hem fiil hem nesne döngüsel değişir."""
    base, third, ing, past, objs = VERB_OBJECTS[i % N_VERBS]
    obj = objs[(i // N_VERBS) % len(objs)]
    return base, third, ing, past, obj



# --- zaman / bağlam havuzları: her soru tek olsun diye (konu başına) ---
PS_WHEN = ['every Sunday', 'after school', 'every morning', 'every evening',
           'every day', 'on Saturdays', 'after dinner', 'before breakfast']
PC_WHEN = ['right now', 'at the moment', 'today', 'this morning',
           'this afternoon', 'at the moment', 'right now', 'today']
PAST_WHEN = ['yesterday', 'last Sunday', 'last night', 'last week',
             'two days ago', 'last Monday', 'yesterday morning', 'last Friday']
FUT_WHEN = ['tomorrow', 'next Sunday', 'next week', 'tomorrow morning',
            'next Monday', 'tonight', 'next month', 'this evening']
NEG_WHEN = ['during lunch', 'at night', 'on Sundays', 'after school',
            'before dinner', 'in the morning', 'at weekends', 'during the lesson']
QUES_WHEN = ['after school', 'every Sunday', 'every morning', 'on Saturdays',
             'after dinner', 'every evening', 'before breakfast', 'every day']
MOD_WHEN = ['before the lesson', 'after school', 'before dinner', 'every morning',
            'before the test', 'after class', 'every day', 'before bed']

items = []
n = 0


def add(topic, difficulty, question, correct, wrong1, wrong2, base='', third='', ing='', past=''):
    global n
    n += 1
    correct = correct.strip()
    opts = [correct]
    for w in (wrong1, wrong2):
        w = w.strip()
        if w and w != correct and w not in opts:
            opts.append(w)
    # 'read' gibi yalın = geçmiş fiillerde iki seçenek kalabilir.
    # Eksikse AYNI fiilin diğer biçimleriyle tamamla (anlamsız fiil karışmasın).
    if len(opts) < 3:
        for extra in (base, third, ing, past, f'to {base}', f'will {base}'):
            extra = (extra or '').strip()
            if extra and extra != correct and extra not in opts:
                opts.append(extra)
            if len(opts) >= 3:
                break
    # Oyun haritalarında her soru için 4 oda (4 şık) var.
    # Eksikse AYNI fiilin kalan biçimleriyle 4'e tamamla -> "undefined" oda olmaz.
    if len(opts) < 4:
        for extra in (past, third, ing, base, f'to {base}', f'will {base}'):
            extra = (extra or '').strip()
            if extra and extra != correct and extra not in opts:
                opts.append(extra)
            if len(opts) >= 4:
                break
    assert len(opts) == 4, (topic, question, opts)
    assert len(opts) == len(set(opts)), (topic, question, opts)
    assert correct in opts
    assert question.count('___') == 1, question
    items.append({
        'id': f'GA-{n:04d}',
        'difficulty': difficulty,
        'topic': topic,
        'question': question,
        'options': opts,
        'correct': opts.index(correct),
    })


PS = [('I', 'I'), ('he', 'He'), ('she', 'She'), ('they', 'They'), ('we', 'We')]

# ---- Present Simple (100 kolay): özne döngüsü I/he/she/they/we
# 100 soru 42 fiil x 2 nesne döngüsünde çakışmasın diye zarf 2'ye ayrılır
PS_TIME = ['every Sunday', 'after school']
for k in range(100):
    base, third, ing, past, obj = pick(k)
    low, cap = PS[k % 5]
    when = PS_WHEN[k % len(PS_WHEN)]
    if low in ('he', 'she'):
        correct = third
    else:
        correct = base
    q = f'{cap} ___ {obj} {when}.'
    add('Present Simple', 'kolay', q, correct, base, ing, base, third, ing, past)

# ---- Present Continuous kolay (50): Look! I / He / She
for k in range(50):
    base, third, ing, past, obj = pick(k + 100)
    low, cap = PS[k % 3]
    if low == 'I':
        correct = f'am {ing}'
        wrong = [f'is {ing}', base]
    else:
        correct = f'is {ing}'
        wrong = [f'are {ing}', base]
    q = f'Look! {cap} ___ {obj} {PC_WHEN[k % len(PC_WHEN)]}.'
    add('Present Continuous', 'kolay', q, correct, *wrong, base=base, third=third, ing=ing, past=past)

# ---- Present Continuous orta (50): At the moment, they / we
for k in range(50):
    base, third, ing, past, obj = pick(k + 150)
    low, cap = PS[3][0] if k % 2 == 0 else PS[4][0], PS[3][1] if k % 2 == 0 else PS[4][1]
    correct = f'are {ing}'
    when = ['At the moment, ', 'Right now, ', 'Today, ', 'This morning, '][k % 4]
    q = f'{when}{low} ___ {obj}.'
    add('Present Continuous', 'orta', q, correct, f'is {ing}', base, base, third, ing, past)

# ---- Past Simple (50 orta)
for k in range(50):
    base, third, ing, past, obj = pick(k + 200)
    low, cap = PS[k % 5] if k % 5 < 2 else (PS[k % 5][0], PS[k % 5][1])
    low = PS[k % 5][0]
    cap = PS[k % 5][1]
    w = PAST_WHEN[k % len(PAST_WHEN)]
    w = (w[0].upper() + w[1:]) if w[0].isalpha() else w
    q = f'{w}, {low} ___ {obj}.'
    add('Past Simple', 'orta', q, past, base, third, base, third, ing, past)

# ---- Future (50 orta)
for k in range(50):
    base, third, ing, past, obj = pick(k + 250)
    low = PS[k % 5][0]
    w = FUT_WHEN[k % len(FUT_WHEN)]
    w = (w[0].upper() + w[1:]) if w[0].isalpha() else w
    q = f'{w}, {low} ___ {obj}.'
    add('Future', 'orta', q, f'will {base}', past, third, base, third, ing, past)

# ---- Present Simple negative (50 orta)
for k in range(50):
    base, third, ing, past, obj = pick(k + 300)
    low, cap = PS[k % 5]
    when = NEG_WHEN[k % len(NEG_WHEN)]
    if low in ('he', 'she'):
        q = f'{cap} does not ___ {obj} {when}.'
    elif low == 'I':
        q = f'I do not ___ {obj} {when}.'
    else:
        q = f'{cap} do not ___ {obj} {when}.'
    add('Present Simple negative', 'orta', q, base, third, ing, base, third, ing, past)

# ---- Present Simple question (50 zor)
for k in range(50):
    base, third, ing, past, obj = pick(k + 350)
    low, cap = PS[k % 5]
    when = QUES_WHEN[k % len(QUES_WHEN)]
    if low in ('he', 'she'):
        q = f'Does {low} ___ {obj} {when}?'
    else:
        q = f'Do {low} ___ {obj} {when}?'
    add('Present Simple question', 'zor', q, base, third, ing, base, third, ing, past)

# ---- Past Simple question (50 zor)
for k in range(50):
    base, third, ing, past, obj = pick(k + 400)
    low, cap = PS[k % 5]
    q = f'Did {low} ___ {obj} {PAST_WHEN[k % len(PAST_WHEN)]}?'
    add('Past Simple question', 'zor', q, base, past, ing, base, third, ing, past)

# ---- Modal verbs (50 zor)
for k in range(50):
    base, third, ing, past, obj = pick(k + 450)
    low, cap = PS[k % 5]
    q = f'{cap} must ___ {obj} {MOD_WHEN[k % len(MOD_WHEN)]}.'
    add('Modal verbs', 'zor', q, base, third, ing, base, third, ing, past)

assert len(items) == 500, len(items)
assert len({it['id'] for it in items}) == 500
assert len({it['question'] for it in items}) == 500, 'soru metinleri tekrar etmemeli'

# seçenek sırasını sabit tohumla karıştır (cevap hep başta kalmasın)
rng = random.Random(20261207)
for it in items:
    ans = it['options'][it['correct']]
    rng.shuffle(it['options'])
    it['correct'] = it['options'].index(ans)

data = json.loads(BANK.read_text(encoding='utf-8'))
data['games']['grammar_astronaut'] = items
BANK.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'OK: {len(items)} soru yazıldı -> {BANK}')
