"""Thêm 5 tư liệu video Hùng gửi ngày 13/12/2026."""
import json, pathlib
C = dict(license="Bản quyền thuộc tác giả", license_url="", level="C", translatable=False, files=[], exceptions="", lang="en", source_name="YouTube")
yt = lambda i: {"url": f"https://i.ytimg.com/vi/{i}/hqdefault.jpg", "source_name": "YouTube", "source_url": f"https://www.youtube.com/watch?v={i}"}
NEW = [
 dict(slug="preventing-the-collapse-of-civilization", kind="bai-noi", title="Preventing the Collapse of Civilization", authors=["Jonathan Blow"], year="2019",
      venue="DevGAMM Moscow 2019", duration="khoảng 63 phút", shelf="lap-trinh", source_url="https://www.youtube.com/watch?v=ZSRHeXYDLko", thumb=yt("ZSRHeXYDLko"),
      note="Tác giả Braid và The Witness lập luận rằng tiến bộ công nghệ không tự nhiên mà có: tri thức có thể thất truyền như từng xảy ra với các nền văn minh cổ. Từ đó ông chỉ ra phần mềm ngày nay ngày càng phức tạp, kém tin cậy, và người làm nghề đang mất dần năng lực hiểu tận gốc công cụ của mình."),
 dict(slug="into-the-night-rohrer-crawford", kind="video", title="Into the Night with Jason Rohrer and Chris Crawford", authors=["ARTE (Durch die Nacht mit…)"], year="2009",
      venue="Phim tài liệu truyền hình ARTE, quay tại GDC 2009", duration="khoảng 52 phút", shelf="kinh-dien", source_url="https://www.youtube.com/watch?v=zA_0_dSD3-Q", thumb=yt("zA_0_dSD3-Q"),
      note="Một ngày một đêm đi cùng hai thế hệ làm game: Chris Crawford, người đã rời ngành công nghiệp để theo đuổi kể chuyện tương tác, và Jason Rohrer, tác giả Passage. Họ chơi game của nhau, tranh luận về quá khứ, hiện tại và tương lai của thiết kế game."),
 dict(slug="the-compass-puzzle-game-design", kind="video", title="The Compass: A Course on Puzzle Game Design", authors=["Matthew VanDevander"], year="2025",
      venue="Khoá học miễn phí trên YouTube, 3 phần kèm 3 buổi hỏi đáp", duration="khoảng 8 giờ (6 video)", shelf="thiet-ke",
      source_url="https://www.youtube.com/playlist?list=PLXiBcyk0gtyePs2xOGUaFjglTvtsjeGW0", thumb=dict(yt("85mAmP4k1Co"), source_url="https://www.youtube.com/playlist?list=PLXiBcyk0gtyePs2xOGUaFjglTvtsjeGW0"),
      note="Khoá học về thiết kế game giải đố của tác giả Recursed, đi qua ba phần: thiết kế tổng thể, thiết kế câu đố, và cách sắp xếp, trình bày câu đố cho người chơi. Mỗi phần có một buổi hỏi đáp riêng."),
 dict(slug="story-machines-vol-1", kind="video", title="Story Machines Vol. 1: Introduction to Mechanical Storytelling", authors=["Games & Culture"], year="2023",
      venue="Video essay, kênh Games & Culture", duration="khoảng 29 phút", shelf="nghien-cuu", source_url="https://www.youtube.com/watch?v=WJfVUnFH6m4", thumb=yt("WJfVUnFH6m4"),
      note="Tập mở đầu của loạt video essay đề xuất một mô hình mới cho quan hệ giữa game và tự sự: ngoài cốt truyện viết sẵn, game còn là những \"cỗ máy kể chuyện\" sinh ra câu chuyện từ chính cơ chế chơi."),
 dict(slug="story-machines-vol-2", kind="video", title="Story Machines Vol. 2: Sense-Making Plots", authors=["Games & Culture"], year="2023",
      venue="Video essay, kênh Games & Culture", duration="khoảng 23 phút", shelf="nghien-cuu", source_url="https://www.youtube.com/watch?v=Hs3P5UBD8oc", thumb=yt("Hs3P5UBD8oc"),
      note="Tập tiếp theo của Story Machines, bàn về cách người chơi tự tìm ra ý nghĩa và mạch truyện từ những sự kiện mà hệ thống game tạo ra."),
]
p = pathlib.Path(__file__).resolve().parents[1] / "data/books.json"
d = json.loads(p.read_text(encoding="utf-8")); have = {b["slug"] for b in d["books"]}
for r in NEW:
    if r["slug"] not in have: d["books"].append({**C, **r})
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print(len(d["books"]), "mục")
