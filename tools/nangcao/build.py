"""Thêm cấp "Nâng cao" (level 7): các từ xuất hiện trong app nhưng không có trong danh sách HSK 1–6.

Dùng (từ thư mục gốc repo): python3 tools/nangcao/build.py
- Danh sách từ + nghĩa tiếng Việt: tools/nangcao/m*.txt (dòng `từ|nghĩa`, nghĩa do Claude soạn)
- Pinyin: pypinyin (MIT); Hán Việt: chars.json, nếu thiếu thì Unihan kVietnamese
- Câu ví dụ: lấy lại các câu đã có trong app có chứa từ đó (kèm pinyin và bản dịch sẵn có)
- Chữ Hán mới: thêm vào chars.json từ Make Me a Hanzi dictionary.txt, nét viết từ hanzi-writer-data 2.0.1
Chạy lại an toàn: các mục level 7 cũ được thay mới.
Cần: pip install pypinyin
"""
import json, re, bz2, tarfile, pathlib, unicodedata
from pypinyin import pinyin, Style

ROOT = pathlib.Path(__file__).resolve().parents[2]
TP = ROOT / 'third_party'
J = lambda p: json.loads((ROOT / p).read_text(encoding='utf-8'))
W = [w for w in J('words.json') if w[1] != 7]
E = {k: v for k, v in J('examples.json').items() if not k.startswith('7-')}
X = J('extra.json'); C = J('chars.json'); CH, COMP = C['chars'], C['comps']

known = set()
for w in W:
    known.add(w[2])
    for p in re.split(r'[／/（）()、，,…\s|]+', w[2]):
        if p: known.add(p)

# Unihan Vietnamese readings and Make Me a Hanzi dictionary
KV = {}
with bz2.open(TP / 'unihan/Unihan_Readings.txt.bz2', 'rt', encoding='utf-8') as f:
    for line in f:
        if '\tkVietnamese\t' in line:
            cp, _, v = line.rstrip('\n').split('\t'); KV[chr(int(cp[2:], 16))] = v.split()[0].lower()
MD = {}
for line in (TP / 'makemeahanzi/dictionary.txt').read_text(encoding='utf-8').splitlines():
    o = json.loads(line); MD[o['character']] = o

# Unihan has no kVietnamese for these; standard Sino-Vietnamese readings filled by hand
HV_FIX = {'绿': 'lục', '尿': 'niệu', '拇': 'mẫu', '瓣': 'biện'}
for c, v in HV_FIX.items(): KV.setdefault(c, v)

def hv_of(c):
    if c in CH and CH[c].get('hv'): return CH[c]['hv']
    if c in COMP and COMP[c].get('hv'): return COMP[c]['hv']
    return KV.get(c, '')

def py_of(word):
    syl = [s[0] for s in pinyin(word, style=Style.TONE, heteronym=False, errors='ignore')]
    return ''.join(syl)

# sentence pool: (zh, py, vi, source id)
pool = [(w[6], w[7], w[8], w[0]) for w in W if w[6]]
for k, v in E.items():
    for e in v: pool.append((e[0], e[1], e[2], k))
sec_items = {}
for key in ('lien', 'luong', 'cau'):
    for g in X[key]:
        for it in g['items']: sec_items.setdefault(it['zh'], it['id'])

def examples_for(word):
    out = []
    if word in sec_items:  # section item: use its own examples first
        out += [tuple(e) for e in E.get(sec_items[word], [])]
    if len(word) > 1:
        hits = sorted({(z, p, v) for z, p, v, _ in pool if word in z}, key=lambda t: len(t[0]))
        out += [h for h in hits if h not in out]
    return out[:3]

entries, seen = [], set()
for f in sorted((ROOT / 'tools/nangcao').glob('m*.txt')):
    for line in f.read_text(encoding='utf-8').splitlines():
        if '|' not in line: continue
        word, mean = [x.strip() for x in line.split('|', 1)]
        if not word or word in known or word in seen: continue
        seen.add(word)
        ex = examples_for(word)
        hv = ' '.join(hv_of(c) for c in word).strip()
        entries.append((word, py_of(word), hv, mean, ex))

new_words, new_ex = [], {}
for i, (word, py, hv, mean, ex) in enumerate(entries, 1):
    wid = f'7-{i}'
    e0 = ex[0] if ex else ('', '', '')
    new_words.append([wid, 7, word, py, hv, mean, e0[0], e0[1], e0[2]])
    if len(ex) > 1: new_ex[wid] = [list(e) for e in ex[1:]]

# new characters: chars.json entries + stroke shards
tgz = tarfile.open(TP / 'hanzi-writer-data/hanzi-writer-data-2.0.1.npm.tgz')
shards = {}
def shard(k):
    if k not in shards: shards[k] = J(f'strokes/s{k}.json')
    return shards[k]
added, nostroke = [], []
IDC = set('⿰⿱⿲⿳⿴⿵⿶⿷⿸⿹⿺⿻？')
for word in seen:
    for c in word:
        if c in CH or not ('一' <= c <= '鿿'): continue
        o = MD.get(c)
        try:
            data = json.load(tgz.extractfile(f'package/{c}.json'))
        except KeyError:
            data = None
        if not o or not data:
            nostroke.append(c); continue
        ety = o.get('etymology') or {}
        d = [x for x in o.get('decomposition', '') if x not in IDC and x != c]
        CH[c] = {'r': o.get('radical', ''), 'd': d, 't': ety.get('type', ''), 'se': ety.get('semantic', ''),
                 'ph': ety.get('phonetic', ''), 'hv': KV.get(c, ''), 'py': (o.get('pinyin') or [''])[0],
                 's': len(data['strokes']), 'en': o.get('definition', '')}
        for x in d:
            if x not in CH and x not in COMP:
                COMP[x] = {'hv': KV.get(x, ''), 'py': ((MD.get(x) or {}).get('pinyin') or [''])[0]}
        shard(ord(c) % 48)[c] = {'strokes': data['strokes'], 'medians': data['medians']}
        added.append(c)

# fill Hán Việt for words now that new chars exist
for w in new_words:
    w[4] = ' '.join(hv_of(c) for c in w[2]).strip()

dump = lambda p, o: (ROOT / p).write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
(ROOT / 'words.json').write_text('[\n' + ',\n'.join(json.dumps(w, ensure_ascii=False, separators=(',', ':')) for w in W + new_words) + '\n]', encoding='utf-8')
E.update(new_ex); dump('examples.json', E)
dump('chars.json', C)
for k, d in shards.items(): dump(f'strokes/s{k}.json', d)
print('words', len(new_words), 'no example', sum(1 for w in new_words if not w[6]),
      'new chars', len(added), ''.join(added), 'no data', ''.join(nostroke))
