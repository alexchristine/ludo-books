# Ludo Books — books.ludo.school

Thư viện sách mở, miễn phí và hợp pháp của Ludo School.

## Cấu trúc
- `data/books.json` — danh mục sách: giấy phép, mức (A/B1/B2/C), nguồn, ghi chú tuyển chọn, file.
- `files/<slug>/` — file EPUB/PDF được phép lưu bản sao (chỉ mức A, B1, B2).
- `assets/` — CSS, JS (tìm kiếm, trình đọc EPUB dùng epub.js), font tự host (Literata, Be Vietnam Pro).
- `python3 build.py` — kiểm tra dữ liệu rồi sinh site tĩnh vào `docs/`.

## Quản lý đầu sách
Xem **HUONG-DAN.md**: kiểm tra giấy phép, thêm/sửa/gỡ sách, xử lý lỗi build.

## Triển khai
- Mỗi lần push lên `main`, GitHub Actions chạy `build.py` (kiểm tra dữ liệu rồi build) và đăng lên GitHub Pages. Thư mục `docs/` không commit.
- Tên miền: CNAME `books` → `alexchristine.github.io` tại GoDaddy.
- `translations/` chứa bản thảo dịch (gốc tiếng Anh, bản dịch, biên bản soát).
