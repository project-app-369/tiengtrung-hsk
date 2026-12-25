# Hanzi Daily

Học từ vựng HSK 1–6 mỗi ngày.

Hanzi Daily giúp bạn học trọn bộ 5.002 từ vựng HSK 1–6. Mỗi từ có pinyin, âm Hán Việt, nghĩa tiếng Việt, bộ thủ và cách tách chữ, nét viết động, phát âm, và 3 câu ví dụ. Có thêm cấp Nâng cao (965 từ xuất hiện trong app nhưng ngoài danh sách HSK 1–6), các phần Liên từ, Bộ thủ (214), Câu cửa miệng và Lượng từ, cùng chế độ ôn thẻ.

Đây là trang tĩnh, không cần đăng nhập. Tiến độ học được lưu trong trình duyệt của bạn; dùng nút sao lưu (hai mũi tên) ở đầu trang để xuất ra file JSON rồi nhập lại ở máy khác. Có thể cài như ứng dụng (PWA) trên điện thoại và máy tính, dùng được khi mất mạng sau lần mở đầu tiên.

Trang: https://project-app-369.github.io/tiengtrung-hsk/

- `index.html`: ứng dụng
- `credits.html`: trang ghi công và giấy phép
- `words.json`, `chars.json`, `extra.json`, `examples.json`: dữ liệu
- `strokes/`: dữ liệu nét chữ (từ hanzi-writer-data)
- `third_party/`: mã nguồn, dữ liệu và font gốc của bên thứ ba kèm giấy phép
- `tools/`: script tạo lại font chữ Hán rút gọn, âm Hán Việt (`hanviet/`), cấp Nâng cao (`nangcao/`) và nghĩa tiếng Việt đã rà soát (`nghia/`)
- `manifest.webmanifest`, `sw.js`, `icons/`, `og-image.png`: cài đặt PWA, chạy offline, biểu tượng và ảnh chia sẻ

Nguồn dữ liệu chữ: Make Me a Hanzi, hanzi-writer-data, Unihan.

## Font
Font được nhúng sẵn trong `fonts/`, hiển thị giống nhau trên mọi thiết bị:
- Chữ Hán: LXGW WenKai (kiểu chữ Khải, SIL OFL 1.1), rút gọn còn các chữ dùng trong app.
- Tiếng Việt và pinyin: Be Vietnam Pro (OFL), bổ sung dấu thanh pinyin ǎ ǐ ǒ ǔ ǖ ǘ ǚ ǜ.

## Giấy phép
Mã nguồn, thiết kế và nội dung: © 2026 Riowin Apps, bảo lưu mọi quyền (xem [LICENSE](LICENSE)).
Thư viện, dữ liệu và font của bên thứ ba theo giấy phép riêng, liệt kê trong [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); bản gốc và văn bản giấy phép nằm trong [third_party/](third_party/).

Ứng dụng không liên kết với Hanban/CLEC hay Chinese Testing International (CTI).
