"""Tạo lại fonts/ukai-hsk.woff2 từ font gốc AR PL UKai (Arphic Public License).

Dùng: python3 tools/subset_ukai.py <đường dẫn ukai.ttc> [đầu ra]
- ukai.ttc lấy trong third_party/fonts/arphic-ukai/fonts-arphic-ukai_0.2.20080216.2.orig.tar.bz2
- Danh sách chữ giữ lại: fonts/ukai-hsk.chars.txt
Theo mục 2(a) của Arphic Public License, file đầu ra có ghi chú sửa đổi trong bảng name
(nameID 0 và 10): đã sửa thế nào và khi nào.
"""
import sys, pathlib
from fontTools.ttLib import TTCollection
from fontTools import subset

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else str(ROOT / 'fonts' / 'ukai-hsk.woff2')
chars = (ROOT / 'fonts' / 'ukai-hsk.chars.txt').read_text(encoding='utf-8').replace('\n', '')

coll = TTCollection(src)
font = next(f for f in coll.fonts if f['name'].getDebugName(1) == 'AR PL UKai CN')

opts = subset.Options()
opts.flavor = 'woff2'
opts.name_IDs = ['*']
opts.name_languages = ['*']
opts.notdef_outline = True
opts.hinting = False
sub = subset.Subsetter(opts)
sub.populate(text=chars)
sub.subset(font)

NOTICE = ('Modified for "So tu HSK 1-6" (https://project-app-369.github.io/tiengtrung-hsk/) '
          'on 2026-11-24: subset to the %d characters used by the app, hinting removed, '
          'converted to WOFF2. Notice added 2026-12-01. Source of the modification: '
          'tools/subset_ukai.py in https://github.com/project-app-369/tiengtrung-hsk . '
          'Redistributable under the Arphic Public License.' % len(set(chars)))
name = font['name']
for rec in list(name.names):
    if rec.nameID == 0:
        name.setName(str(rec) + '\n\n' + NOTICE, 0, rec.platformID, rec.platEncID, rec.langID)
name.setName(NOTICE, 10, 3, 1, 0x409)
name.setName(NOTICE, 10, 1, 0, 0)
font.flavor = 'woff2'
font.save(out)
print('wrote', out, len(set(chars)), 'chars')
