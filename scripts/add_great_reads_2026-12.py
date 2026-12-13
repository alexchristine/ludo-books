"""Tuyển tập đầu tiên: "Có gì Great cho bọn làm game?" theo bài viết của Hùng Vũ (Facebook, 30/10/2026), và các mục mới trong đó."""
import json, pathlib
C = dict(license="Bản quyền thuộc tác giả", license_url="", level="C", translatable=False, files=[], exceptions="")
NEW = [
 dict(slug="ai-da-giet-chet-game-cua-chung-ta", kind="bai-viet", lang="vi", title="Ai đã giết chết game của chúng ta?", authors=["Phùng Ký (Yocar)"], year="2007", shelf="thiet-ke",
      vi_translation="Diệp Đức Bình dịch, đăng trên blog của người dịch", source_name="Blog Diệp Đức Bình (bản dịch tiếng Việt)", source_url="https://diepducbinh.wordpress.com/2025/05/13/ai-da-giet-chet-game-cua-chung-ta/",
      note="Chuỗi bài suy tưởng của một người làm game Trung Quốc về việc thị trường và thiết kế chạy theo lợi nhuận đã bào mòn trò chơi ra sao. Đọc như đọc một triết gia, giọng văn đanh thép."),
 dict(slug="the-dragon-speech", kind="bai-noi", lang="en", title="The Dragon Speech (I Had a Dream)", authors=["Chris Crawford"], year="1992", venue="Computer Game Developers Conference 1992", shelf="kinh-dien",
      source_name="YouTube", source_url="https://www.youtube.com/watch?v=CBrj4S24074",
      note="Bài phát biểu nổi tiếng về game như một loại hình nghệ thuật, nơi Chris Crawford ví mình với Don Quixote trước cối xay gió, rồi rút kiếm lao vào con rồng và rời ngành game thương mại."),
 dict(slug="the-secret-of-psalm-46", kind="bai-noi", lang="en", title="The Secret of Psalm 46", authors=["Brian Moriarty"], year="2002", venue="GDC 2002", shelf="kinh-dien",
      source_name="YouTube", source_url="https://www.youtube.com/watch?v=u0OY1RDe8Yg",
      note="Một bài nói dám đặt game cạnh kinh điển: Kinh Thánh, Bach, Shakespeare, The Beatles. Phần lớn thời lượng nói về những bí mật ẩn trong tác phẩm, trước khi quay về với người làm game."),
 dict(slug="video-games-and-the-human-condition", kind="bai-noi", lang="en", title="Video Games and the Human Condition", authors=["Jonathan Blow"], year="2010", venue="Đại học Rice, 2010", shelf="nghien-cuu",
      source_name="YouTube", source_url="https://www.youtube.com/watch?v=SqFu5O-oPmU",
      note="Tác giả Braid đối chiếu cơ chế \"hộp Skinner\" trong tâm lý học với World of Warcraft và FarmVille, và hỏi game đang cho người chơi ý nghĩa hay đang lấy đi thời gian sống của họ."),
]
COLL = {
 "id": "great-reads-cho-nguoi-lam-game",
 "title": "Có gì Great cho bọn làm game?",
 "curator": "Hùng Vũ",
 "source": {"label": "Bài viết gốc trên Facebook (30/10/2026)", "url": "https://www.facebook.com/alexvu.himself/posts/pfbid02gQnDHTmeAA9eWRJufV3zjTfdWVPGD7VZrAKdrkowyQsz6heYLSVpV5diVrT2i1p7l"},
 "intro": [
   "Nếu đã làm người thì nên đọc Plato, Khổng Tử, Truyện Kiều. Vậy nếu đã trót làm game thì phải đọc gì?",
   "Game còn quá trẻ để có Great Books. Nhưng có lẽ ta có thể có Great Reads, hay hợp thời hơn, Great Listens: những bài viết và bài nói không lỗi thời sau vài năm như một bài post-mortem, những lần người làm game dám đặt nghề mình cạnh kinh điển của nhân loại.",
   "Đây là giáo trình tự soạn cho chính mình, không phải phán xét cho thiên hạ. Ai thấy có gì \"kinh điển\" tương tự, xin mời góp thêm."],
 "items": [
   {"slug": "ai-da-giet-chet-game-cua-chung-ta", "why": "Một chuỗi suy tưởng không khác gì của triết gia, giọng văn đanh thép như Nietzsche. Hùng đã đọc bản dịch của Diệp Đức Bình rất nhiều lần."},
   {"slug": "the-dragon-speech", "why": "Bài phát biểu hiếm hoi nơi người làm game dám ví mình với Don Quixote. Nó đánh dấu lúc Chris Crawford rời GDC và rời ngành game, và hình ảnh ông rút kiếm xông vào con rồng ở cuối bài khó ai quên."},
   {"slug": "the-secret-of-psalm-46", "why": "Lại một lần người làm game liên hệ với kinh điển, lần này là Kinh Thánh, dành gần hết thời lượng cho Bach, Shakespeare và The Beatles."},
   {"slug": "video-games-and-the-human-condition", "why": "Phần lớn ngành game đang dùng tâm lý học để chiếm thời gian sống của con người thay vì trao cho họ ý nghĩa."},
   {"slug": "ludonarrative-dissonance", "why": "Một trong những khái niệm học thuật gây tranh cãi nhất ngành game. Dù bị thách thức nhiều, mâu thuẫn giữa kể chuyện và gameplay mà nó nêu ra vẫn là một bài toán kinh điển."}],
}
p = pathlib.Path(__file__).resolve().parents[1] / "data/books.json"
d = json.loads(p.read_text())
have = {b["slug"] for b in d["books"]}
for r in NEW:
    if r["slug"] not in have: d["books"].append({**C, **r})
d["collections"] = [c for c in d.get("collections", []) if c["id"] != COLL["id"]] + [COLL]
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(len(d["books"]), "mục,", len(d["collections"]), "tuyển tập")
