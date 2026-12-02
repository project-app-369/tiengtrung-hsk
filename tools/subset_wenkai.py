"""Tạo lại fonts/wenkai-hsk.woff2 (font chữ Hán của app) từ LXGW WenKai 1.250 (SIL OFL 1.1).

Dùng: python3 tools/subset_wenkai.py <LXGWWenKai-Regular.ttf> [đầu ra]
- Font gốc: third_party/fonts/lxgw-wenkai/LXGWWenKai-Regular-v1.250.ttf.xz (giải nén bằng `xz -dk`)
- Danh sách chữ giữ lại: fonts/wenkai-hsk.chars.txt
Cần: pip install fonttools brotli
"""
import sys, pathlib
from fontTools.ttLib import TTFont
from fontTools import subset

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else str(ROOT / 'fonts' / 'wenkai-hsk.woff2')
chars = (ROOT / 'fonts' / 'wenkai-hsk.chars.txt').read_text(encoding='utf-8').replace('\n', '')

font = TTFont(src)
opts = subset.Options()
opts.flavor = 'woff2'
opts.name_IDs = ['*']
opts.name_languages = ['*']
opts.notdef_outline = True
opts.hinting = False
opts.layout_features = ['*']
sub = subset.Subsetter(opts)
sub.populate(text=chars)
sub.subset(font)
note = ('Subset of LXGW WenKai 1.250 to the %d characters used by Hanzi Daily, '
        'hinting removed, WOFF2 (tools/subset_wenkai.py). Licensed under the SIL Open Font License 1.1.' % len(set(chars)))
font['name'].setName(note, 10, 3, 1, 0x409)
font.flavor = 'woff2'
font.save(out)
print('wrote', out, len(set(chars)), 'chars')
