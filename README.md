# Ludo Books — books.ludo.school

Thư viện sách mở, miễn phí và hợp pháp của Ludo School.

## Cấu trúc
- `data/books.json` — danh mục sách: giấy phép, mức (A/B1/B2/C), nguồn, ghi chú tuyển chọn, file.
- `files/<slug>/` — file EPUB/PDF được phép lưu bản sao (chỉ mức A, B1, B2).
- `assets/` — CSS, JS (tìm kiếm, trình đọc EPUB dùng epub.js), font tự host (Literata, Be Vietnam Pro).
- `python3 build.py` — sinh site tĩnh vào `docs/` (GitHub Pages phục vụ từ `main` / `docs`).

## Thêm một cuốn sách
1. Kiểm tra giấy phép trong chính file sách (trang bản quyền), ghi lại giấy phép, phiên bản, ngoại lệ.
2. Xếp mức: A phạm vi công cộng · B1 CC không ND · B2 CC có ND · C chỉ đọc tại nguồn.
3. Mức A/B1/B2: tải file từ nguồn chính thức vào `files/<slug>/`. Mức C: không lưu file.
4. Thêm mục vào `data/books.json`, chạy `python3 build.py`, commit và push.

## Triển khai
- GitHub Pages: Settings → Pages → Deploy from branch `main`, thư mục `/docs`.
- DNS tại GoDaddy: CNAME `books` → `alexchristine.github.io`.
