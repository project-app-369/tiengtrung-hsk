# third_party/

Bản gốc của mọi thư viện, dữ liệu và font bên thứ ba mà app dùng, kèm văn bản giấy phép gốc. Tải về và kiểm tra ngày 2026-12-01. Danh sách tổng hợp: [`../THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).

Thư mục này chỉ để lưu nguồn và giấy phép; app không tải gì từ đây khi chạy.

## hanzi-writer/ — Hanzi Writer 3.7.2 (MIT)

- `LICENSE`, `COPYING.md`, `README.md`, `package.json`: từ gói npm `hanzi-writer@3.7.2`
- `hanzi-writer.js`, `hanzi-writer.min.js`, `hanzi-writer.min.js.map`: bản dựng gốc trong gói npm. `../hanzi-writer.min.js` giống hệt file này.
- `hanzi-writer-3.7.2-source.tar.gz`: mã nguồn TypeScript, `git archive` của tag `v3.7.2` (commit `78500909101989a71d2d91b47cb66bcba95663ed`) tại https://github.com/chanind/hanzi-writer
- `hanzi-writer-3.7.2.npm.tgz`: gói npm nguyên vẹn, https://registry.npmjs.org/hanzi-writer/-/hanzi-writer-3.7.2.tgz

## hanzi-writer-data/ — hanzi-writer-data 2.0.1 (Arphic Public License)

- `ARPHICPL.TXT`, `APL/`, `README.md`, `package.json`: từ gói npm
- `hanzi-writer-data-2.0.1.npm.tgz`: gói npm nguyên vẹn (một file JSON cho mỗi chữ), https://registry.npmjs.org/hanzi-writer-data/-/hanzi-writer-data-2.0.1.tgz

Sửa đổi trong app (`../strokes/`), ngày 2026-11-24: giữ `strokes` và `medians` nguyên vẹn, bỏ `radStrokes`, gộp các chữ vào 48 file theo `mã Unicode % 48` (`s0.json`–`s47.json`), bộ kiện và bộ thủ vào `rad.json`. Ngày 2026-12-01 thêm khóa `_notice` vào mỗi file để ghi rõ đã sửa gì và khi nào (Arphic Public License mục 2(a)).

## makemeahanzi/ — Make Me a Hanzi (LGPL 3.0+ cho dictionary.txt, Arphic PL cho graphics.txt)

Commit `bddc96d41bef78427ed0e034e9f7e31d71fd1b92`, https://github.com/skishore/makemeahanzi

- `COPYING`, `LGPL`, `APL/`, `README.md`: văn bản giấy phép và hướng dẫn gốc
- `dictionary.txt`: dữ liệu gốc, chưa sửa. `../chars.json` lấy từ đây các trường `en`, `r`, `d`, `t`, `se`, `ph`, `py` (và `py` trong `comps`).
- `graphics.txt` (30 MB) không lưu ở đây vì app không dùng trực tiếp; nét chữ đến từ hanzi-writer-data, vốn được tạo từ chính file này.

## pypinyin/ — pypinyin 0.55.0 và phrase-pinyin-data 0.20.1 (MIT)

- `LICENSE-pypinyin.txt`: https://github.com/mozillazg/python-pinyin
- `LICENSE-phrase-pinyin-data.txt`, `phrase-pinyin-data-pinyin.txt`: https://github.com/mozillazg/phrase-pinyin-data (bộ từ mặc định của pypinyin)

Dùng lúc dựng app để tạo pinyin cho cấp Nâng cao (`tools/nangcao/build.py`); app không tải thư viện này khi chạy.

## unihan/ — Unihan, Unicode 15.1.0 (Unicode License v3)

- `Unihan_Readings.txt.bz2`: dữ liệu gốc, có trường `kVietnamese` (âm Hán Việt). Lấy từ gói Ubuntu `unicode-data 15.1.0-1`, bản sao của https://www.unicode.org/Public/15.1.0/ucd/Unihan.zip
- `LICENSE-Unicode-3.0.txt`: văn bản Unicode License v3

## fonts/lxgw-wenkai/ — LXGW WenKai 1.250 (SIL OFL 1.1)

- `OFL.txt`, `README.md`: từ tag `v1.250` tại https://github.com/lxgw/LxgwWenKai
- `LXGWWenKai-Regular-v1.250.ttf.xz`: font gốc, nén xz (giải nén ra `LXGWWenKai-Regular.ttf`, sha256 `67bf3eba16f89862dc8f7e7b7c8ccf8d6477a479af1b72d0cf8b4fcb27336910`)

`../fonts/wenkai-hsk.woff2` (font chữ Hán của app) là bản rút gọn còn các chữ dùng trong app, danh sách ở `../fonts/wenkai-hsk.chars.txt`. Tạo lại: `xz -dk LXGWWenKai-Regular-v1.250.ttf.xz` rồi `python3 tools/subset_wenkai.py <LXGWWenKai-Regular-v1.250.ttf>` (cần `pip install fonttools brotli`).

## fonts/be-vietnam-pro/ — Be Vietnam Pro 1.002 (SIL OFL 1.1)

Commit `804e62d81abbbcdcce5686069c69b41b8c245192`, https://github.com/bettergui/BeVietnamPro

- `OFL.txt`, `AUTHOR.txt`, `CONTRIBUTORS.txt`, `README.md`
- `ttf/`: bốn độ đậm app dùng (400, 500, 600, 700)
- `sources/`: file thiết kế gốc (`.glyphs`)

12 file `../fonts/be-vietnam-pro-*.woff2` giống hệt bản WOFF2 trong `@fontsource/be-vietnam-pro@5.3.0`. `../fonts/bvp-pinyin-*.woff2` là bản bổ sung các chữ có dấu thanh pinyin mà Be Vietnam Pro thiếu, ghép từ glyph của chính font này.

## SHA-256

```
88239051e04423b55366ceff2eaa524b112fd2da814fa91663faee2d756661e5  hanzi-writer/hanzi-writer-3.7.2.npm.tgz
a656236e2f9644d8a9c92f218e8cddb90b19e367f25180881f81afcd89ec4a23  hanzi-writer/hanzi-writer-3.7.2-source.tar.gz
72baf3d82b114e60d6e40ea05f24d2262a05cd39d544e2f322ba2fceb7beff15  hanzi-writer-data/hanzi-writer-data-2.0.1.npm.tgz
744bb05d5b0742e9ee35c37791f94d56a173349b3367569e7ca11e510364d203  makemeahanzi/dictionary.txt
83b3b432e0c46037c099db1b23d9d99b0023b2cb97eb6b54b09d6db01e5e0ded  unihan/Unihan_Readings.txt.bz2
587344e3fa65c4102d27ff15fd3a1423c8002e8d147bf5a1cf304e0c67bd9a08  fonts/lxgw-wenkai/LXGWWenKai-Regular-v1.250.ttf.xz
cd1ef6e9d7db28ad5cdb88a65ccbe693870e60d340b791f349d248342b4fe4c3  fonts/be-vietnam-pro/ttf/BeVietnamPro-Regular.ttf
```
