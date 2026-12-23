# Hướng dẫn tự quản lý Ludo Lab

Site lab.ludo.school được GitHub tự build và đăng lại mỗi khi có thay đổi trên nhánh `main`. Bạn không cần cài Python hay chạy lệnh gì trên máy. Mọi thay đổi chỉ là sửa file `data/books.json` và thêm file sách vào thư mục `files/`, rồi commit và push.

Có hai cách làm:

- **Cách A: dùng Fork trên máy.** Hợp khi thêm file sách lớn hoặc sửa nhiều cuốn cùng lúc.
- **Cách B: sửa thẳng trên github.com.** Hợp khi chỉ sửa vài chữ, không cần mở máy tính có Fork.

Sau khi push, khoảng 1–2 phút là site cập nhật. Theo dõi ở tab **Actions** của repo: dấu tích xanh là đã lên site, dấu X đỏ là dữ liệu có lỗi (xem mục "Khi build báo lỗi" ở cuối).

---

## 1. Trước khi thêm một cuốn: kiểm tra giấy phép

Đây là bước quan trọng nhất. Làm đủ 5 việc:

1. Mở **chính file sách** (PDF, EPUB hoặc trang web chính thức), tìm trang bản quyền (copyright page). Không tin trang tổng hợp, không tin mô tả trên Amazon hay Goodreads.
2. Ghi lại giấy phép **kèm phiên bản**, ví dụ `CC BY-NC-ND 4.0`.
3. Ghi lại các ngoại lệ, thường gặp: "hình ảnh không thuộc giấy phép CC", "quyền dịch do nhà xuất bản giữ".
4. Xếp mức theo bảng dưới.
5. Chỉ tải file từ **nguồn chính thức** (trang tác giả, nhà xuất bản, Project Gutenberg, OAPEN…). Không lấy từ Z-Library, LibGen, Anna's Archive, Scribd, trang mirror.

| Mức | Khi nào | Được lưu file trên site? | Dịch được? |
|---|---|---|---|
| `A` | Phạm vi công cộng: ở Việt Nam là tác giả mất đủ 50 năm, tính đến hết 31/12 của năm thứ 50 | Có | Có |
| `B1` | Creative Commons **không có ND**: CC BY, BY-SA, BY-NC, BY-NC-SA | Có | Có, trừ khi sách ghi giữ riêng quyền dịch |
| `B2` | Creative Commons **có ND**: CC BY-ND, BY-NC-ND | Có, nguyên bản | Không |
| `C` | Đọc miễn phí nhưng tác giả vẫn giữ bản quyền | Không, chỉ dẫn link | Không |
| `D` | Sách hay nhưng còn bản quyền, không có bản đọc miễn phí: Ludo viết bài giới thiệu | Không | Không |

Còn phân vân thì xếp mức chặt hơn, hoặc không đưa lên.

---

## 2. Thêm một cuốn sách

### 2.1. Đặt slug

Slug là tên ngắn của cuốn sách trong đường dẫn: chữ thường, không dấu, nối bằng gạch ngang. Ví dụ "Việt Nam phong tục" → `viet-nam-phong-tuc`. Trang sách sẽ nằm ở `lab.ludo.school/sach/<slug>.html`. **Đã đăng rồi thì không đổi slug**, vì link cũ sẽ chết.

### 2.2. Đặt file sách (chỉ mức A, B1, B2)

Tạo thư mục `files/<slug>/` và đặt file vào, đặt tên `<slug>.epub` hoặc `<slug>.pdf`. Ưu tiên EPUB vì đọc trên điện thoại tốt hơn. Mỗi file phải dưới 95 MB.

### 2.3. Thêm mục vào `data/books.json`

Mở `data/books.json`, chép mẫu trong file `data/MAU-SACH.json`, dán vào trong danh sách `"books"` (nhớ dấu phẩy giữa hai mục), rồi điền:

| Trường | Điền gì |
|---|---|
| `slug` | Như mục 2.1 |
| `added` | Ngày đưa lên thư viện, dạng `"2026-12-31"`. Dải "Mới thêm" ở trang chủ và cách xếp "Mới thêm" dựa vào trường này; để trống thì mục luôn bị coi là mới nhất |
| `title` | Tên sách đúng như trên bìa |
| `authors` | Danh sách tác giả, ví dụ `["Ian Schreiber"]`; chủ biên thì ghi `"Tên (chủ biên)"` |
| `year` | Năm xuất bản, để `""` nếu không chắc |
| `lang` | `"vi"` hoặc `"en"` |
| `shelf` | Một trong: `tieng-viet`, `thiet-ke`, `lap-trinh`, `nghien-cuu`, `kinh-dien`, `lien-nganh`, `viet-nam`, `game` |
| `license` | Tên giấy phép, ví dụ `"CC BY-NC-ND 4.0"` hoặc `"Public domain"` |
| `license_url` | Link văn bản giấy phép (bảng ở cuối file này); mức C để `""` |
| `level` | `"A"`, `"B1"`, `"B2"` hoặc `"C"` |
| `translatable` | `true` nếu dịch được (mức A, hoặc B1 không giữ quyền dịch), ngược lại `false` |
| `source_name` | Tên nguồn, ví dụ `"Project Gutenberg #3691"` |
| `source_url` | Link trang nguồn chính thức |
| `files` | Danh sách file, ví dụ `[{"type": "epub", "path": "files/little-wars/little-wars.epub"}]`; mức C để `[]` |
| `note` | 1–2 câu tiếng Việt: vì sao người làm game hay người làm sáng tạo nên đọc |
| `exceptions` | Ngoại lệ của giấy phép; với mức D ghi nhà xuất bản hoặc ghi chú bản quyền; không có thì `""` |
| `review` | Bài giới thiệu của Ludo, mỗi đoạn là một chuỗi: `["Đoạn 1", "Đoạn 2"]`. **Bắt buộc với mức D**, các mức khác có thể có hoặc không |
| `vi_translation` | (Không bắt buộc) Nếu sách đã có bản tiếng Việt, ghi người dịch, ví dụ `"Vũ Trí Hùng dịch cho VGDA"`. Mục sẽ hiện nhãn "Tiếng Việt" và "Bài dịch" |
| `links` | (Không bắt buộc) Danh sách `{"label": ..., "url": ...}`: link mua sách, Goodreads, Wikipedia. Hiện ở mục "Tìm hiểu thêm và tìm mua" |
| `cover` | (Không bắt buộc) `{"path": "assets/covers/<slug>.jpg", "source_name": "Open Library", "source_url": ...}`. Luôn ghi nguồn ảnh bìa |
| `readers` | (Không bắt buộc) Mục "Độc giả nói gì?": `summary` (các đoạn tự viết, diễn đạt lại nhận xét, không chép nguyên văn), `ratings` (`site`, `value`, `count`, `url`), `checked` (ngày xem) |

Thứ tự các cuốn trong file không quan trọng; site tự xếp theo kệ.

### 2.4. Commit và push

**Bằng Fork:** mở repo ludo-books → tab Local Changes → tick các file đã đổi → viết mô tả ngắn, ví dụ "Thêm sách Little Wars" → Commit → bấm Push.

**Bằng github.com:** vào repo → mở `data/books.json` → bấm biểu tượng bút chì → sửa → Commit changes. Để thêm file sách: vào thư mục `files` → Add file → Upload files (tối đa 25 MB mỗi file khi tải qua web).

---

### 2.5. Thêm sách mức D (Giới thiệu)

Dùng cho sách hay nhưng còn bản quyền. Không đặt file sách, `files` để `[]`, `translatable` để `false`, `license` ghi `"Còn bản quyền"`, `license_url` để `""`. `source_url` là nơi tìm sách: trang nhà xuất bản, hiệu sách, hoặc link tìm trên WorldCat dạng `https://search.worldcat.org/search?q=Ten+sach+Tac+gia`. Phần quan trọng nhất là `review`: 2–3 đoạn, nói sách bàn về gì, ý chính, và ai nên đọc. Không chép nguyên văn đoạn nào trong sách quá một câu ngắn.

### 2.5b. Sách đã có bản tiếng Việt

Mỗi tác phẩm chỉ có **một** mục. Khi đã có bản tiếng Việt (do Ludo School dịch hay đã xuất bản), sửa ngay mục cũ: thêm `vi_title` (tên tiếng Việt, hiện làm tên chính; tên gốc tự ghi bên trong trang), `vi_translation` (người dịch, nhà xuất bản), đổi `lang` thành `"vi"`, đổi bìa và file sang bản tiếng Việt nếu có. Không tạo mục mới. Nếu lỡ đã đăng một trang riêng, thêm đường dẫn cũ vào `redirects` ở cuối `data/books.json` để link cũ vẫn chạy.

### 2.6. Thêm bài viết, bài báo, video essay hoặc bài nói

Ludo Lab không chỉ có sách. Mỗi mục trong `data/books.json` có trường `kind`:

| `kind` | Loại | Trang nằm ở |
|---|---|---|
| `sach` (mặc định, có thể bỏ trống) | Sách | `sach/<slug>.html` |
| `bai-viet` | Bài viết, bài luận, bài blog | `tu-lieu/<slug>.html` |
| `bai-bao` | Bài báo nghiên cứu, luận văn | `tu-lieu/<slug>.html` |
| `video` | Video essay | `tu-lieu/<slug>.html` |
| `bai-noi` | Bài nói, diễn văn, bài giảng hội thảo | `tu-lieu/<slug>.html` |

Thêm hai trường không bắt buộc: `venue` (nơi đăng hoặc nơi nói, ví dụ `"GDC 2012"`) và `duration` (thời lượng, ví dụ `"khoảng 40 phút"`).

**Mọi mục đều phải có ảnh.** Sách dùng `cover`; tư liệu khác dùng `thumb`: video trên YouTube ghi `{"url": "https://i.ytimg.com/vi/<mã video>/hqdefault.jpg", "source_name": "YouTube", "source_url": "<link video>"}`; bài viết, bài báo dùng tranh thuộc phạm vi công cộng (CC0 của Art Institute of Chicago hoặc Wikimedia Commons), lưu ở `assets/thumbs/<slug>.jpg`, ghi rõ `art` (tên tranh, tác giả, năm), `license`, `source_name`, `source_url`. Xem mẫu trong `scripts/get_thumbs_2026-12.py`.

Phần lớn bài viết, video và bài nói còn bản quyền nhưng được xem miễn phí tại nguồn: dùng mức `C`, `license` là `"Bản quyền thuộc tác giả"`, `license_url` để trống, `files` để `[]`, `source_url` là link gốc (YouTube, GDC Vault, trang của tác giả). Không tải video về và không đăng lại toàn văn. Ví dụ mẫu: xem các mục trong `scripts/add_resources_2026-12.py`.

## Ảnh minh hoạ trong sách dịch

Mọi cuốn dịch đều giữ ảnh, sơ đồ và bảng của bản gốc khi giấy phép cho phép. Không tự lược ảnh: ảnh nào chưa rõ giấy phép thì hỏi Hùng trước.

- Ảnh, sơ đồ do tác giả làm cho sách: theo giấy phép của sách, đưa vào.
- Ảnh có giấy phép riêng (CC BY, CC BY-SA, phạm vi công cộng): đưa vào, ghi công ở chú thích hoặc ở phần "Về bản dịch này".
- Ảnh ghi "courtesy of…", ảnh chụp tác phẩm hay sản phẩm của người khác, ảnh không rõ nguồn: hỏi Hùng. Trong lúc chờ, giữ chú thích ở chỗ có ảnh.
- Sách phạm vi công cộng: tìm bản in có ảnh (Internet Archive, HathiTrust) nếu bản Gutenberg không có ảnh.
- Ảnh để trong `translations/<sách>/img/`; script build của từng cuốn ghi rõ vị trí đặt ảnh và danh sách ảnh đang chờ duyệt (HOLD).

## Video có phụ đề tiếng Việt

Khi một video tiếng nước ngoài đã có phụ đề tiếng Việt đăng trên YouTube (do Ludo School dịch hoặc có sẵn), thêm `"cc_vi": true` vào mục đó trong data/books.json. Thư viện sẽ tự gắn tag "Tiếng Việt" và "Phụ đề Việt", đưa mục vào bộ lọc Tiếng Việt, và trình phát bật sẵn phụ đề tiếng Việt kèm ghi chú dưới video.

## 3. Sửa hoặc gỡ một cuốn

- **Sửa thông tin:** sửa mục đó trong `data/books.json`, commit, push.
- **Gỡ sách** (ví dụ có yêu cầu từ bên giữ quyền): xoá mục đó trong `data/books.json` và xoá thư mục `files/<slug>/`, commit với mô tả "Gỡ sách … theo yêu cầu", push. Trả lời người yêu cầu qua contact@ludo.school.

## 4. Thêm hoặc đổi tên kệ

Kệ nằm ở đầu `data/books.json`, phần `"shelves"`: mỗi kệ có `id`, `name`, `blurb`. Thêm kệ mới thì cần thêm cả màu trong `assets/style.css`, dòng `--s-<id>:#mã-màu;` trong phần `:root`.

## 5. Khi build báo lỗi

Vào tab **Actions** → bấm vào lần chạy có dấu X đỏ → bước "Kiểm tra dữ liệu và build". Lỗi được ghi bằng tiếng Việt, kèm tên cuốn sách, ví dụ:

```
Dữ liệu sách có lỗi, chưa build:
  - «Creating Games»: kệ "abc" không có. Kệ hợp lệ: thiet-ke, lap-trinh, ...
```

Sửa đúng chỗ đó, commit và push lại. Trong lúc có lỗi, site vẫn giữ bản đúng gần nhất, không bị hỏng.

Lỗi hay gặp nhất là sai cú pháp JSON: thiếu dấu phẩy giữa hai mục, thừa dấu phẩy sau mục cuối, quên đóng ngoặc kép. Dán nội dung file vào jsonlint.com để tìm dòng sai.

## 6. Xem thử trên máy trước khi push (không bắt buộc)

Nếu máy có Python 3, mở Terminal tại thư mục repo và chạy:

```
python3 build.py
python3 -m http.server -d docs 8000
```

rồi mở http://localhost:8000. Thư mục `docs/` chỉ để xem thử, không được commit (đã có trong `.gitignore`).

---

## Link giấy phép hay dùng

| Giấy phép | `license_url` |
|---|---|
| Public domain | https://creativecommons.org/publicdomain/mark/1.0/ |
| CC BY 4.0 | https://creativecommons.org/licenses/by/4.0/ |
| CC BY-SA 4.0 | https://creativecommons.org/licenses/by-sa/4.0/ |
| CC BY-NC 4.0 | https://creativecommons.org/licenses/by-nc/4.0/ |
| CC BY-NC-SA 4.0 | https://creativecommons.org/licenses/by-nc-sa/4.0/ |
| CC BY-ND 4.0 | https://creativecommons.org/licenses/by-nd/4.0/ |
| CC BY-NC-ND 4.0 | https://creativecommons.org/licenses/by-nc-nd/4.0/ |

Phiên bản cũ (3.0, 2.5…) chỉ cần đổi số trong link, ví dụ `.../licenses/by/3.0/`.

## Nguồn sách đáng tin cậy

Project Gutenberg, Standard Ebooks, Wikisource tiếng Việt (vi.wikisource.org), ETC Press (press.etc.cmu.edu), OAPEN (library.oapen.org), DOAB (directory.doabooks.org), MIT Press Direct (mục open access), Open Textbook Library (open.umn.edu/opentextbooks), Pressbooks, Gallica (gallica.bnf.fr).

### Ảnh YouTube
Ghi `thumb.url` là link i.ytimg.com của video, rồi chạy `python3 scripts/yt_thumbs.py`: script tải ảnh về `assets/thumbs/`, cắt viền đen, đưa về 800×450 để mọi thẻ cùng cỡ.

### Bình luận (Giscus)
Mỗi trang sách/tư liệu có khung "Thảo luận" dùng Giscus: bình luận lưu trong mục Discussions của repo này, mỗi mục là một discussion đặt tên theo `slug`. Người viết bình luận phải đăng nhập GitHub (chặn spam).

### Thảo luận trên Discord
Mỗi trang có thêm dòng mời bàn trong kênh #ludo-lab trên Discord Ludo School (community.ludo.school). Nếu một mục có trường `"discord": "<id post>"` trong `data/books.json`, trang sẽ hiện nút "Thảo luận trên Discord" dẫn thẳng tới post đó. Lấy id post: mở post trong Discord, id là dãy số cuối cùng trên thanh địa chỉ.
- Bật/tắt: sửa `GISCUS["category_id"]` trong `build.py` (để trống là tắt khung bình luận trên toàn site).
- Kiểm duyệt: vào github.com/alexchristine/ludo-books/discussions. Xoá bình luận bằng menu "…" > Delete; khoá discussion bằng "Lock conversation"; chặn người dùng ở Settings > Moderation options > Blocked users (hoặc chặn từ hồ sơ người đó).
- Nhận thông báo bình luận mới: bấm Watch > Custom > Discussions ở đầu trang repo.
- Đổi slug một mục sẽ tách nó khỏi discussion cũ: tránh đổi slug khi đã có bình luận.

## Làm việc trên máy Windows
1. Cài **Git for Windows** (git-scm.com), để mặc định khi cài.
2. Cài **Fork** bản Windows (git-fork.com). Vào File > Accounts, đăng nhập GitHub. Vào File > Configure Git, đặt tên `Hùng Vũ`, email `contact@ludo.school`.
3. File > Clone: URL `https://github.com/alexchristine/ludo-books.git`, thư mục ví dụ `C:\Users\<tên>\Documents\ludo-books`.
4. Sửa nội dung bằng **VS Code** (code.visualstudio.com): mở cả thư mục repo, sửa `data/books.json`, thêm ảnh vào `assets/`.
5. Trong Fork: Pull trước khi sửa, Commit, rồi Push. GitHub tự build và đăng site sau khoảng 1 phút.
6. (Tuỳ chọn) Xem trước trên máy: cài **Python 3** từ python.org (tích ô "Add python.exe to PATH"), rồi trong thư mục repo chạy:
   ```
   python -m pip install pillow
   python scripts\make_og.py
   python build.py
   python -m http.server -d docs 8000
   ```
   và mở http://localhost:8000. Trên Windows gõ `python` thay cho `python3`.

Repo đã có `.gitattributes` giữ xuống dòng kiểu LF, nên sửa trên Mac và Windows xen kẽ không sinh thay đổi thừa.

### Tóm tắt cho video và bài nói
Mọi mục video, bài nói đều có phần "Tóm tắt nội dung". Cách làm: mở video trên YouTube, bấm nút **Ask** dưới video, chọn **Summarize the video**, dịch phần tóm tắt sang tiếng Việt rồi ghi vào mục đó trong `data/books.json`:
```json
"summary": {"youtube": "<mã video>", "text": "Đoạn mở đầu (0:28).\n- **Ý chính:** nội dung (7:23).\nĐoạn kết."}
```
Dòng bắt đầu bằng `- ` thành gạch đầu dòng, `**chữ**` thành chữ đậm, mốc thời gian dạng `(m:ss)` hoặc `(h:mm:ss)` tự thành link nhảy tới đúng đoạn trong video. Thêm `"label"` nếu muốn đổi tiêu đề (ví dụ khoá học nhiều video chỉ tóm tắt phần 1).

### Loạt bài, loạt video, khoá học nhiều phần
Mỗi phần là một mục bình thường trong `data/books.json` (có trang riêng, tóm tắt riêng). Thêm một mục cha có trường `series`:
```json
"series": {"label": "Loạt video", "parts": ["slug-phan-1", "slug-phan-2", "slug-phan-3"]}
```
Thư viện chỉ hiện mục cha (thẻ có lớp giấy chồng và nhãn "3 phần"). Trang mục cha có mục lục các phần; trang từng phần có dòng "Phần i/N" và nút phần trước, phần sau. `label` có thể là "Loạt video", "Loạt bài", "Khoá học". Một phần chỉ được thuộc một loạt.

### Video có phụ đề tiếng Việt
- `"cc_vi": true`: video gốc trên YouTube có sẵn phụ đề tiếng Việt, trình phát bật sẵn. Thêm `"cc_note"` để ghi ai dịch (ví dụ "Phụ đề tiếng Việt có sẵn trên video gốc, do Kim Hưng dịch.").
- `"vi_sub": {"url": "...", "by": "..."}`: bản có phụ đề tiếng Việt nằm ở nơi khác (ví dụ bài trên vutrihung.com). Trang hiện nút "Xem bản phụ đề tiếng Việt". Trình phát trên Ludo Lab vẫn là video gốc.

### Trình đọc sách (doc.html)
Mã nằm ở `assets/reader.js`, kiểu ở cuối `assets/style.css`, phần đọc khi mất mạng ở `sw.js` (gốc repo, build chép sang `docs/`).
- Vị trí đọc, phần trăm, cỡ chữ, giãn dòng, độ rộng, phông, nền, các đoạn đánh dấu và ghi chú đều lưu trong trình duyệt của người đọc (localStorage, khoá bắt đầu bằng `ludo-books:`). Ludo Lab không lưu gì trên máy chủ.
- Link dạng `doc?b=<slug>&cfi=<vị trí>` mở sách đúng đoạn được trích.
- Sách đã mở một lần thì đọc lại được khi mất mạng. Khi file EPUB thay đổi, trình đọc tự tải bản mới.

### Đánh dấu và bình luận của cộng đồng trong trình đọc
- Người đọc bôi chọn một đoạn, bấm "Bình luận công khai", đăng nhập GitHub và viết bình luận. Mỗi đoạn thành một bài trong mục Discussions của repo (tiêu đề bắt đầu bằng "Ghi chú · "), do giscus tạo.
- Mỗi khi có bài hoặc bình luận mới, GitHub Actions dựng lại site và chạy `scripts/fetch_notes.py` để ghi `notes/<slug>.json`. Vì vậy người khác thấy đoạn mới sau khoảng hai phút; bên trong một đoạn, các bình luận hiện ngay.
- **Gỡ nội dung xấu:** vào Discussions trên GitHub, xoá bình luận hoặc xoá cả bài. Site tự cập nhật sau khoảng hai phút.
- Người đọc bật tắt lớp cộng đồng bằng công tắc trong ngăn "Cộng đồng" của trình đọc.
- `giscus.json` ở gốc repo chỉ cho phép khung bình luận chạy trên lab.ludo.school.

### Game tuyển chọn
Mỗi game là một mục `"kind": "game"`, `"shelf": "game"`, `"level": "D"` trong `data/books.json`, có thêm:
```json
"review": ["Vì sao được chọn (một hai đoạn)"],
"game": {"form": "Game điện tử", "platforms": "PC và nhiều hệ máy", "criteria": [1, 2], "learn": ["Chơi để học gì 1", "..."],
         "related": ["slug-bai-doc-lien-quan"], "cta": "Xem trên Steam"}
```
`criteria` là các số 1 đến 4 theo bốn tiêu chí: 1 mở rộng giới hạn của game, 2 điển hình cho một triết lý thiết kế, 3 tay nghề, 4 giàu tính giáo dục. `form` có thể là "Game điện tử", "Board game", "Nhập vai trên bàn", "Game thẻ bài sưu tập", "Trò chơi dân gian". Tác giả của game không cần có trang trong `authors.json`. Ảnh đại diện (`thumb`) là poster có logo: ảnh bìa trên Steam, hoặc ảnh chính thức từ trang nhà phát hành; trò chơi dân gian dùng ảnh giấy phép mở trên Wikimedia Commons. `game.shots` là danh sách vài ảnh `{"url", "full"}`, thêm `credit` và `credit_url` nếu là ảnh giấy phép mở. Mọi ảnh đều nhúng từ nguồn, không lưu trong repo. Xem `scripts/add_game_images_2026-12-22.py`. Danh sách ban đầu nằm trong `scripts/add_games_2026-12-22.py`.

### Nhãn (tag) trên thẻ
- Mức A hiện "Public Domain"; mức B chỉ hiện tên giấy phép (ví dụ "CC BY-NC 4.0"); mức C "Miễn phí tại nguồn"; mức D "Giới thiệu"; mức E "Tác giả cho phép".
- "Tiếng Việt" cho mọi mục đọc được bằng tiếng Việt; thêm "Bài dịch" nếu là bản dịch (có `vi_translation`). Trường `license` nên ngắn; điều kiện riêng ghi vào `exceptions`.
- Bài viết tiếng nước ngoài mức C (trang web, không phải video hay PDF) tự có thêm nút "Đọc bản dịch máy" qua Kagi Translate (dịch bằng mô hình ngôn ngữ; trang gốc vẫn tải từ máy chủ của tác giả).

### Nội dung chính và Vì sao đáng đọc
Mọi mục đều có trường `about`, hiện trên trang của mục thành hai phần "Nội dung chính" và "Vì sao đáng đọc" (với video là "đáng xem"):
```json
"about": {"tom_tat": ["Đoạn tóm tắt 1", "Đoạn tóm tắt 2"],
          "vi_sao": [{"doi_tuong": "Người làm game", "ly_do": "Vì sao tác phẩm quan trọng với nhóm này"}]}
```
Video, bài nói đã có "Tóm tắt nội dung" từ YouTube thì chỉ cần `vi_sao`.

### Trình phát YouTube trên trang video
Mục `video` và `bai-noi` có link YouTube (video hoặc playlist) tự hiện trình phát nhúng (youtube-nocookie) ở đầu trang, rộng bằng cả khung nội dung, thay cho ảnh bìa. Video vẫn nằm trên YouTube, Ludo Lab không lưu bản sao. Mốc thời gian trong "Tóm tắt nội dung" bấm vào sẽ tua trình phát tới đúng đoạn.

### Đọc kèm bằng tiếng Việt
Bài tiếng nước ngoài có thể có trường `doc_kem`: tóm lược từng phần của bài gốc bằng lời của Ludo Lab, bảng thuật ngữ và câu hỏi suy ngẫm. Đây không phải bản dịch: mỗi phần chỉ vài câu, viết lại bằng lời mình, không bám sát từng đoạn.
```json
"doc_kem": {"muc": [{"goc": "Tên mục trong bài gốc", "ten": "Tên tiếng Việt", "y": "Ý chính của mục"}],
            "thuat_ngu": [{"en": "Mechanics", "vi": "Cơ chế"}],
            "cau_hoi": ["Câu hỏi 1"]}
```

### Thống kê (GoatCounter)
Mã trang đặt ở trường `"goatcounter": "ludolab"` trong `data/books.json`; để trống thì không gắn thống kê. Dashboard: https://ludolab.goatcounter.com (đăng nhập bằng tài khoản GoatCounter). `assets/stats.js` đếm thêm các sự kiện:
- `tai/<tên file>`: tải EPUB/PDF
- `doc-online/<slug>`: bấm "Đọc ngay"; trang đọc sách được tính là `/doc/<slug>`
- `ra-nguon/<slug>/<tên miền>`: bấm sang trang nguồn bên ngoài
- `dich-may/<slug>`: bấm bản dịch máy

### Ảnh đại diện cho bài đọc ngắn (bài viết, bài báo)
Bài đọc ngắn về game dùng một ảnh chụp màn hình chính thức (không dùng ảnh bìa, logo) của một game tiêu biểu cho bài, nhúng thẳng từ Steam (Ludo Lab không lưu bản sao). Lấy `screenshots[].path_thumbnail` (600x338) từ `https://store.steampowered.com/api/appdetails?appids=<appid>&filters=basic`:
```json
"thumb": {"url": "<path_thumbnail>", "game": "Tên game", "source_name": "Tên game trên Steam",
          "source_url": "https://store.steampowered.com/app/<appid>/"}
```
Bài không gắn với một game cụ thể (ví dụ Maker's Schedule) giữ tranh phạm vi công cộng.

### Giao diện tối
Site tự theo cài đặt sáng/tối của máy người đọc. Nút "Tối"/"Sáng" trên đầu trang cho người đọc tự chọn, lưu trong trình duyệt (`localStorage`, khoá `ludo-lab:theme`). Màu của giao diện tối nằm ở cuối `assets/style.css` (khối "Giao diện tối"); khi thêm màu cố định mới trong CSS, nhớ thêm màu tương ứng cho giao diện tối. Trang đọc sách mặc định theo giao diện của site nếu người đọc chưa chọn nền riêng.

## Trang tác giả

Mỗi tác giả có trang riêng ở `tac-gia/<slug>.html`, liệt kê mọi tác phẩm của họ trong thư viện. Danh sách tác giả nằm ở trang Tác giả trên thanh điều hướng.

- Dữ liệu ở `data/authors.json`. Mỗi mục có `slug`, `name`, `bio` (một đến ba câu tiếng Việt, chỉ ghi điều kiểm chứng được), có thể thêm `years`, `aka` (tên khác), `links` (Wikipedia hoặc trang chính thức).
- Tên trong trường `authors` của `books.json` phải khớp `name` của một tác giả, hoặc nằm trong `names` của tác giả đó (dùng khi cùng một người được ghi theo nhiều cách, ví dụ "Alex Vu (Hùng Vũ)").
- Đuôi ` (chủ biên)` được tự nhận ra, trang tác giả ghi vai trò "Chủ biên".
- `photo`: ảnh chân dung, ví dụ `{"path": "assets/authors/ten.jpg", "credit": "Ảnh: ...", "license": "CC BY-SA 4.0"}`. Chỉ dùng ảnh tác giả gửi, ảnh bạn có quyền dùng, hoặc ảnh có giấy phép mở và ghi đúng nguồn. Ảnh khổ dọc, khoảng 320×400 px, đặt trong `assets/authors/`. Không có ảnh thì trang tự hiện chữ cái đầu.
- `also`: danh sách slug các mục có người này nhưng không đứng tên tác giả (ví dụ Chris Crawford trong phim của ARTE).
- Thêm sách mới mà tác giả chưa có trong `authors.json` thì `build.py` báo lỗi và dừng: thêm tác giả rồi build lại.

### Lấy ảnh tác giả tự động

Ảnh chân dung lấy từ Wikimedia Commons, chỉ nhận giấy phép mở (phạm vi công cộng, CC0, CC BY, CC BY-SA). Mở Terminal trong thư mục repo (Fork: Repository → Open in Terminal) và chạy:

```
git pull
python3 scripts/lay_anh_tac_gia.py
```

Script chỉ lấy ảnh cho tác giả chưa có ảnh và có link Wikipedia trong `data/authors.json`, rồi tự commit và push. Sau đó nhắn Claude "xong": Claude kiểm tra giấy phép, gộp ảnh vào `authors.json`, build và đăng lên site. Lần đầu cần `pip3 install pillow`.

## Trang chủ và trang Thư viện

- **Trang chủ** là lối vào, không liệt kê hết: ô tìm có gợi ý khi gõ, tám kệ, và ba dải ngắn (Mới thêm, Có tiếng Việt, Game tuyển chọn), mỗi dải tám mục. "Mới thêm" lấy theo trường `added`, tối đa ba mục mỗi loại. Hai dải kia tự đổi nhóm theo tuần, tính vào lúc site được build. Ai đang đọc dở cuốn nào trên máy đó sẽ thấy thêm dải "Đang đọc dở".
- **Trang Thư viện** (`/thu-vien`) là danh mục đầy đủ. Khi chưa lọc, mỗi kệ hiện bốn mục và nút mở cả kệ. Trạng thái lọc nằm trên địa chỉ trang nên chia sẻ được, ví dụ `/thu-vien?ke=thiet-ke&loai=video&vi=1`. Các tham số: `ke` (id kệ), `loai` (`sach`, `bai-viet`, `bai-bao`, `video`, `bai-noi`, `game`), `vi=1` (có tiếng Việt), `doc=1` (đọc ngay trên trang), `dich=1` (dịch được), `xep` (`moi`, `ten`, `nam`), `q` (từ tìm).
- Muốn đổi mấy game đứng trên kệ Game ở trang chủ: sửa `SHELF_FIRST` trong `build.py`. Các kệ khác tự lấy những cuốn sách đầu tiên của kệ trong `data/books.json`.
- **Tranh ở đầu trang chủ** là một góc bức "Trò chơi của trẻ em" (Bruegel, phạm vi công cộng). Ba file trong `assets/brand/`: `hero-bruegel.webp` (hiện trên trang), `hero-bruegel-lens.webp` (cùng khung hình, nét hơn, cho kính lúp), `hero-bruegel-full.webp` (cả bức, khi bấm xem). Đổi tranh thì thay cả ba, sửa chú thích trong `build_index()` của `build.py`. Tranh không hiện và không tải trên điện thoại.
