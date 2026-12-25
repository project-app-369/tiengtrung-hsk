"""Áp dụng âm Hán Việt đã rà soát (tools/hanviet/hv*.txt, comps.txt) vào chars.json và words.json.

Dùng (từ thư mục gốc repo): python3 tools/hanviet/apply.py
Mỗi token trong file là `<chữ><âm>`. Âm của từ = âm của từng chữ Hán nối lại.
"""
import json, glob, pathlib, re, unicodedata
ROOT = pathlib.Path(__file__).resolve().parents[2]
read = lambda f: {t[0]: unicodedata.normalize('NFC', t[1:]) for t in f.read_text(encoding='utf-8').split()}
M = {}
for f in sorted((ROOT / 'tools/hanviet').glob('hv*.txt')): M.update(read(f))
CM = read(ROOT / 'tools/hanviet/comps.txt')
C = json.loads((ROOT / 'chars.json').read_text(encoding='utf-8'))
nc = ncp = 0
for c, v in C['chars'].items():
    if c in M and v.get('hv') != M[c]: v['hv'] = M[c]; nc += 1
for c, v in C['comps'].items():
    if c in CM and v.get('hv') != CM[c]: v['hv'] = CM[c]; ncp += 1
(ROOT / 'chars.json').write_text(json.dumps(C, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
hv = lambda c: M.get(c) or CM.get(c) or ''
W = json.loads((ROOT / 'words.json').read_text(encoding='utf-8'))
nw = 0
for w in W:
    new = ' '.join(x for x in (hv(c) for c in re.sub(r'（.*?）', '', w[2]) if '㐀' <= c <= '鿿') if x)
    if new and new != w[4]: w[4] = new; nw += 1
(ROOT / 'words.json').write_text('[\n' + ',\n'.join(json.dumps(w, ensure_ascii=False, separators=(',', ':')) for w in W) + '\n]', encoding='utf-8')
print('chars changed', nc, 'comps changed', ncp, 'words changed', nw)
