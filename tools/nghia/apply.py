"""Áp dụng nghĩa tiếng Việt / pinyin đã rà soát vào words.json và extra.json.

Dùng (từ thư mục gốc repo): python3 tools/nghia/apply.py
- tu.txt:   `id|từ|nghĩa[|pinyin]`   (words.json; nghĩa trống = giữ nguyên)
- muc.txt:  `id|chữ|nghĩa[|pinyin]`  (liên từ, câu cửa miệng, lượng từ trong extra.json)
- bothu.txt: `số|bộ|tên|mô tả|pinyin` (214 bộ thủ trong extra.json; ô trống = giữ nguyên)
Chạy lại an toàn. Chạy sau tools/nangcao/build.py nếu có dựng lại cấp Nâng cao.
Dòng nào có chữ Hán không khớp với id thì dừng, tránh ghi nhầm từ.
"""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def rows(name):
    for line in (HERE / name).read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            yield [x.strip() for x in line.split('|')]


words = json.loads((ROOT / 'words.json').read_text(encoding='utf-8'))
by_id = {w[0]: w for w in words}
changed = 0
for wid, zh, vi, *py in rows('tu.txt'):
    w = by_id[wid]
    assert w[2] == zh, (wid, zh, w[2])
    before = (w[3], w[5])
    if vi: w[5] = vi
    if py and py[0]: w[3] = py[0]
    changed += before != (w[3], w[5])
(ROOT / 'words.json').write_text(
    '[\n' + ',\n'.join(json.dumps(w, ensure_ascii=False, separators=(',', ':')) for w in words) + '\n]', encoding='utf-8')

extra = json.loads((ROOT / 'extra.json').read_text(encoding='utf-8'))
items = {it['id']: it for key in ('lien', 'cau', 'luong') for g in extra[key] for it in g['items']}
changed_items = 0
for iid, zh, vi, *py in rows('muc.txt'):
    it = items[iid]
    assert it['zh'] == zh, (iid, zh, it['zh'])
    before = (it['py'], it['vi'])
    if vi: it['vi'] = vi
    if py and py[0]: it['py'] = py[0]
    changed_items += before != (it['py'], it['vi'])

radicals = {b['n']: b for b in extra['bothu']}
changed_radicals = 0
for n, c, name, desc, py in rows('bothu.txt'):
    b = radicals[int(n)]
    before = (b['c'], b['name'], b['desc'], b['py'])
    for key, value in (('c', c), ('name', name), ('desc', desc), ('py', py)):
        if value: b[key] = value
    changed_radicals += before != (b['c'], b['name'], b['desc'], b['py'])
(ROOT / 'extra.json').write_text(json.dumps(extra, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('words changed', changed, '· items changed', changed_items, '· radicals changed', changed_radicals)
