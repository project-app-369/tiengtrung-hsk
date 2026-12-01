# Third-party notices / Ghi chú bên thứ ba

Sổ từ HSK 1–6 dùng các thành phần dưới đây. Mỗi thành phần vẫn theo giấy phép riêng của nó. Văn bản giấy phép gốc và mã nguồn (hoặc dữ liệu gốc) được lưu trong `third_party/`; cách lấy và kiểm tra từng file xem ở [`third_party/README.md`](third_party/README.md).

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
| Unihan (Unicode Character Database), trường `kVietnamese` | 15.1.0 dùng để đối chiếu; phiên bản dùng lúc dựng app không được ghi lại | Unicode License v3 | https://www.unicode.org/charts/unihan.html | Âm Hán Việt (`hv`) trong `chars.json` | Có: chọn một âm cho mỗi chữ | 1.335/2.608 chữ khớp đúng một âm trong `kVietnamese`; 1.273 chữ còn lại được bổ sung lúc dựng app, xem mục 4 |

Make Me a Hanzi: `dictionary.txt` có nguồn từ Unihan và CJKlib; `graphics.txt` có nguồn từ font Arphic PL KaitiM GB và AR PL UKai. Văn bản giấy phép: `third_party/makemeahanzi/COPYING`, `LGPL`, `APL/`. Bản `dictionary.txt` gốc nằm ở `third_party/makemeahanzi/dictionary.txt`, đáp ứng yêu cầu cung cấp nguồn của LGPL cho phần dữ liệu đã chuyển đổi trong `chars.json`.

Unihan: © 1991–2023 Unicode, Inc. Văn bản giấy phép: `third_party/unihan/LICENSE-Unicode-3.0.txt`. Dữ liệu gốc: `third_party/unihan/Unihan_Readings.txt.bz2`.

## 3. Font

| Tên | Phiên bản | Giấy phép | Nguồn | File trong app | Đã sửa? | Đối chiếu |
|---|---|---|---|---|---|---|
| AR PL UKai (CN) | 0.2.20080216 | Arphic Public License | Arphic Technology; bản sửa của Arne Goetje (CJKUnifonts); lấy từ gói nguồn Debian/Ubuntu `fonts-arphic-ukai 0.2.20080216.2-5` | `fonts/ukai-hsk.woff2` (họ font `KaiTi HSK`) | Có: rút gọn còn 3.121 chữ dùng trong app, bỏ hinting, đổi sang WOFF2; ghi chú sửa đổi nằm trong bảng `name` (nameID 0 và 10) của file. Tạo lại bằng `tools/subset_ukai.py` | Tạo lại từ `ukai.ttc` gốc, cùng bộ chữ và cùng nét với file cũ |
| LXGW WenKai (霞鹜文楷) | 1.250 | SIL Open Font License 1.1 | https://github.com/lxgw/LxgwWenKai (tag `v1.250`) | `fonts/wenkai-fill.woff2` (họ `KaiTi HSK Fill`, 10 bộ kiện hiếm: 厷叕夋尗帀枼犾畐皃罙) | Có: rút gọn còn 10 chữ, WOFF2 | Tên và phiên bản trong file: `LXGW WenKai, Version 1.250` |
| Be Vietnam Pro | 1.002 (bản WOFF2 từ Fontsource `@fontsource/be-vietnam-pro@5.3.0`) | SIL Open Font License 1.1 | https://github.com/bettergui/BeVietnamPro | `fonts/be-vietnam-pro-{latin,latin-ext,vietnamese}-{400,500,600,700}-normal.woff2` | Không | 12/12 file giống hệt bản Fontsource 5.3.0 |
| Be Vietnam Pro, bổ sung dấu pinyin | dựa trên 1.002 | SIL Open Font License 1.1 | như trên | `fonts/bvp-pinyin-{400,500,600,700}.woff2` | Có: ghép sẵn các chữ có dấu thanh pinyin còn thiếu (ǍǎǏǐǑǒǓǔǖǘǚǜǸǹ ˇˉˊˋ) từ glyph gốc của Be Vietnam Pro | — |

LXGW WenKai: Copyright 2021-2023 LXGW; Copyright 2020 The Klee Project Authors. Be Vietnam Pro: Copyright 2021 The Be Vietnam Pro Project Authors. Hai font này không khai báo Reserved Font Name, nên bản sửa đổi được giữ tên. AR PL UKai: (c) Copyright 1994-1999 Arphic Technology Co., Ltd.; (c) Copyright 2003-2007 Arne Goetje.

Theo Arphic Public License mục 2(b), bản font và dữ liệu nét chữ đã sửa phải luôn được cung cấp tự do cho mọi người. Các file này được công khai tại https://github.com/project-app-369/tiengtrung-hsk và https://project-app-369.github.io/tiengtrung-hsk/, kèm giấy phép.

Không dùng Google Fonts hay CDN nào: mọi font và thư viện được tải từ chính trang của app.

## 4. Nội dung học (không phải phần mềm)

| Phần | Nguồn | Giấy phép / tình trạng |
|---|---|---|
| Danh sách 5.002 từ HSK 1–6, pinyin, nghĩa tiếng Việt, câu ví dụ thứ nhất của mỗi từ | File `FULL_TU_VUNG_HSK1-HSK6.xlsx` do chủ sở hữu cung cấp | **Chưa rõ.** Không xác định được file này do ai biên soạn ban đầu. Danh sách từ theo đề cương HSK 2.0 chính thức. |
| Liên từ (91), 214 bộ thủ (tên và giải nghĩa), Câu cửa miệng (123), 24 Lượng từ | Các file `Lien_tu.docx`, `214_bo_thu.doc`, `Cau_cua_mieng.docx`, `24 Lượng Từ.docx` do chủ sở hữu cung cấp | **Chưa rõ** nguồn gốc ban đầu của các file này. |
| Câu ví dụ thứ hai, thứ ba của mỗi từ; ba câu ví dụ cho mỗi mục Liên từ, Bộ thủ, Câu cửa miệng, Lượng từ; gợi ý cách nhớ (đánh dấu ✦ Gợi ý) | Do Claude (Anthropic) viết trong lúc dựng app, 2026-11 | Thuộc chủ sở hữu theo điều khoản của Anthropic. Chưa được người duyệt từng câu. |
| Âm Hán Việt cho 1.273 chữ không khớp Unihan; tên tiếng Việt của bộ kiện | Bổ sung lúc dựng app (một phần từ file 214 bộ thủ, phần còn lại điền tay/bởi Claude) | **Chưa rõ** từng mục cụ thể lấy từ đâu; nguồn không được ghi lại lúc dựng. |
| Phát âm | Giọng đọc có sẵn của trình duyệt/hệ điều hành (Web Speech API) | Không phân phối kèm app. |

**CC-CEDICT:** không tìm thấy dữ liệu nào từ CC-CEDICT. Nghĩa tiếng Anh duy nhất trong app (`en` trong `chars.json`) khớp 100% với `dictionary.txt` của Make Me a Hanzi; mọi nghĩa khác là tiếng Việt, lấy từ các file nêu trên.

## 5. Nhãn hiệu

HSK là nhãn hiệu của chủ sở hữu nhãn hiệu đó. Ứng dụng này không liên kết, không được bảo trợ hay xác nhận bởi Hanban, Trung tâm Hợp tác và Giao lưu Ngôn ngữ Trung Quốc (CLEC) hay Chinese Testing International (CTI). Unicode là nhãn hiệu của Unicode, Inc.
