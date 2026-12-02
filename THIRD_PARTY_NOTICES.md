# Third-party notices / Ghi chú bên thứ ba

Hanzi Daily (© 2026 Riowin Apps) dùng các thành phần dưới đây. Mỗi thành phần vẫn theo giấy phép riêng của nó. Văn bản giấy phép gốc và mã nguồn (hoặc dữ liệu gốc) được lưu trong `third_party/`; cách lấy và kiểm tra từng file xem ở [`third_party/README.md`](third_party/README.md).

Kiểm tra ngày 2026-12-01: mỗi file trong app được so với bản gốc tải về (so byte hoặc so từng mục dữ liệu). Kết quả so sánh ghi ở cột "Đối chiếu".

## 1. Thư viện mã nguồn

| Tên | Phiên bản | Giấy phép | Nguồn | File trong app | Đã sửa? | Đối chiếu |
|---|---|---|---|---|---|---|
| Hanzi Writer | 3.7.2 | MIT | https://github.com/chanind/hanzi-writer (npm `hanzi-writer@3.7.2`) | `hanzi-writer.min.js` | Không | Giống hệt `dist/hanzi-writer.min.js` của gói npm |

Copyright (c) 2014 David Chanin. Văn bản MIT: `third_party/hanzi-writer/LICENSE`.

## 2. Dữ liệu

| Tên | Phiên bản | Giấy phép | Nguồn | Dùng ở đâu | Đã sửa? | Đối chiếu |
|---|---|---|---|---|---|---|
| hanzi-writer-data | 2.0.1 | Arphic Public License | https://github.com/chanind/hanzi-writer-data (npm `hanzi-writer-data@2.0.1`) | `strokes/s0.json`–`s47.json`, `strokes/rad.json` (nét viết động, 2.608 chữ + 269 bộ kiện) | Có: bỏ trường `radStrokes`, gộp theo `mã chữ % 48`, thêm khóa `_notice` ghi chú sửa đổi (2026-11-24, ghi chú thêm 2026-12-01) | `strokes` và `medians` khớp 100% với bản gốc |
| Make Me a Hanzi, `dictionary.txt` | commit `bddc96d41bef` | GNU LGPL 3.0 trở lên | https://github.com/skishore/makemeahanzi | `chars.json`: các trường `en` (nghĩa tiếng Anh), `r` (bộ thủ), `d` (bộ kiện), `t`/`se`/`ph` (loại cấu tạo, phần nghĩa, phần âm), `py`; trường `py` trong `comps` | Có: chọn trường, rút gọn phân tích cấu tạo thành danh sách bộ kiện | `en` và `r` khớp 2.608/2.608 chữ |
| Make Me a Hanzi, `graphics.txt` | commit `bddc96d41bef` | Arphic Public License | như trên | Gián tiếp, qua hanzi-writer-data | Như dòng hanzi-writer-data | 269/269 bộ kiện trong `rad.json` khớp |
| pypinyin (dữ liệu từ phrase-pinyin-data `pinyin.txt` 0.20.1) | pypinyin 0.55.0 | MIT | https://github.com/mozillazg/python-pinyin, https://github.com/mozillazg/phrase-pinyin-data | Pinyin của 965 từ cấp Nâng cao (`words.json`, id `7-…`) | Có: nối các âm tiết thành một từ | Bộ dữ liệu mặc định của pypinyin chỉ dùng `pinyin.txt`, không dùng tệp `cc_cedict.txt` của phrase-pinyin-data |
| Unihan (Unicode Character Database), trường `kVietnamese` | 15.1.0 | Unicode License v3 | https://www.unicode.org/charts/unihan.html | Chỉ dùng để đối chiếu âm Hán Việt (`hv`) trong `chars.json` | Không chép trực tiếp | Ngày 2026-12-02 âm Hán Việt của 2.633 chữ được biên soạn lại thủ công (`tools/hanviet/`) vì `kVietnamese` lẫn nhiều âm Nôm; Unihan chỉ có dữ liệu cho 1.346 chữ trong số này |

Make Me a Hanzi: `dictionary.txt` có nguồn từ Unihan và CJKlib; `graphics.txt` có nguồn từ font Arphic PL KaitiM GB và AR PL UKai. Văn bản giấy phép: `third_party/makemeahanzi/COPYING`, `LGPL`, `APL/`. Bản `dictionary.txt` gốc nằm ở `third_party/makemeahanzi/dictionary.txt`, đáp ứng yêu cầu cung cấp nguồn của LGPL cho phần dữ liệu đã chuyển đổi trong `chars.json`.

pypinyin: Copyright (c) 2016 mozillazg, 闲耘. phrase-pinyin-data: Copyright (c) 2017 mozillazg. Văn bản giấy phép và dữ liệu gốc: `third_party/pypinyin/`.

Unihan: © 1991–2023 Unicode, Inc. Văn bản giấy phép: `third_party/unihan/LICENSE-Unicode-3.0.txt`. Dữ liệu gốc: `third_party/unihan/Unihan_Readings.txt.bz2`.

## 3. Font

| Tên | Phiên bản | Giấy phép | Nguồn | File trong app | Đã sửa? | Đối chiếu |
|---|---|---|---|---|---|---|
| LXGW WenKai (霞鹜文楷) | 1.250 | SIL Open Font License 1.1 | https://github.com/lxgw/LxgwWenKai (tag `v1.250`) | `fonts/wenkai-hsk.woff2` (họ font `WenKai HSK`, toàn bộ chữ Hán trong app) | Có: rút gọn còn 3.150 chữ dùng trong app, bỏ hinting, đổi sang WOFF2. Tạo lại bằng `tools/subset_wenkai.py` | Tạo từ `LXGWWenKai-Regular.ttf` 1.250 gốc |
| Be Vietnam Pro | 1.002 (bản WOFF2 từ Fontsource `@fontsource/be-vietnam-pro@5.3.0`) | SIL Open Font License 1.1 | https://github.com/bettergui/BeVietnamPro | `fonts/be-vietnam-pro-{latin,latin-ext,vietnamese}-{400,500,600,700}-normal.woff2` | Không | 12/12 file giống hệt bản Fontsource 5.3.0 |
| Be Vietnam Pro, bổ sung dấu pinyin | dựa trên 1.002 | SIL Open Font License 1.1 | như trên | `fonts/bvp-pinyin-{400,500,600,700}.woff2` | Có: ghép sẵn các chữ có dấu thanh pinyin còn thiếu (ǍǎǏǐǑǒǓǔǖǘǚǜǸǹ ˇˉˊˋ) từ glyph gốc của Be Vietnam Pro | — |

LXGW WenKai: Copyright 2021-2023 LXGW; Copyright 2020 The Klee Project Authors. Be Vietnam Pro: Copyright 2021 The Be Vietnam Pro Project Authors. Hai font này không khai báo Reserved Font Name, nên bản sửa đổi được giữ tên.

Theo Arphic Public License mục 2(b), dữ liệu nét chữ đã sửa phải luôn được cung cấp tự do cho mọi người. Các file này được công khai tại https://github.com/project-app-369/tiengtrung-hsk và https://project-app-369.github.io/tiengtrung-hsk/, kèm giấy phép.

Không dùng Google Fonts hay CDN nào: mọi font và thư viện được tải từ chính trang của app.

## Cấp Nâng cao

965 từ xuất hiện trong câu ví dụ, liên từ và lượng từ của app nhưng không nằm trong danh sách HSK 1–6. Nghĩa tiếng Việt do Claude (Anthropic) soạn; pinyin từ pypinyin; âm Hán Việt và câu ví dụ lấy lại từ dữ liệu sẵn có trong app. Cách tạo: `tools/nangcao/build.py`.

## CC-CEDICT

Không tìm thấy dữ liệu nào từ CC-CEDICT. Nghĩa tiếng Anh duy nhất trong app (`en` trong `chars.json`) khớp 100% với `dictionary.txt` của Make Me a Hanzi; mọi nghĩa khác trong app là tiếng Việt.

## Nhãn hiệu

HSK là nhãn hiệu của chủ sở hữu nhãn hiệu đó. Ứng dụng này không liên kết, không được bảo trợ hay xác nhận bởi Hanban, Trung tâm Hợp tác và Giao lưu Ngôn ngữ Trung Quốc (CLEC) hay Chinese Testing International (CTI). Unicode là nhãn hiệu của Unicode, Inc.
