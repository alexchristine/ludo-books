# Biên bản soát: Hopes and Fears for Art (bản dịch "Hy vọng và âu lo cho nghệ thuật")

- Nguồn: Project Gutenberg #3773 (William Morris, Hopes and Fears for Art, 1882), phạm vi công cộng. Tách bằng `scripts/hf_extract.py`: 16 phần, 495 đoạn; mỗi bài diễn thuyết chia đều thành các phần không quá khoảng 4.400 từ; 13 chú thích của tác giả chuyển thành chú thích nội dòng `^[…]`.
- Dịch bằng Antigravity CLI (`agy -p`, chế độ không tương tác) trên máy của Hùng Vũ ngày 15/12/2026, qua `scripts/agy_translate.sh` với prompt `prompt.md` (có bảng thuật ngữ). Mỗi phần mất khoảng 2–3 phút. Bản thô: `raw/agy-hf.md`.
- Kiểm tra tự động (`scripts/tr_finalize.py hopes-and-fears-for-art raw/agy-hf.md`): đủ số đoạn ở cả 16 phần, đủ 13 chú thích. Bốn cảnh báo số (đoạn 136, 281, 369, 407) đều do tên tháng hoặc "1st/2nd" được dịch thành số, không phải lỗi. Ngày tháng trong chú thích được chuẩn hoá về dạng số.
- Soát mẫu theo câu với bản gốc (đoạn 2, 60, 136, 200, 281, 330, 369, 407, 470): không thấy sai nghĩa, giữ được giọng diễn thuyết.
- Thuật ngữ chính: the lesser arts = các nghệ thuật nhỏ; decorative arts = các nghệ thuật trang trí; art of the people = nghệ thuật của nhân dân; restoration = trùng tu; Society for the Protection of Ancient Buildings = Hội Bảo vệ Các Công trình Cổ.
- Bìa từ mẫu vải "Peacock and Dragon" của William Morris (thiết kế 1878), Art Institute of Chicago, CC0. EPUB và PDF A5 229 trang. Kệ: Thủ công, mỹ học và liên ngành.
- Tên sách tiếng Việt và duyệt cuối: chờ Hùng Vũ.
