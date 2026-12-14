"""Ảnh đại diện cho tư liệu không phải sách: tranh phạm vi công cộng (Art Institute of Chicago, CC0; Wikimedia Commons)
hoặc ảnh thu nhỏ của video trên YouTube (dẫn trực tiếp từ YouTube, không lưu lại)."""
import json, pathlib, urllib.request, urllib.parse, hashlib, io
from PIL import Image, ImageChops
R = pathlib.Path(__file__).resolve().parents[1]; OUT = R / "assets/thumbs"; OUT.mkdir(exist_ok=True)
H = {"User-Agent": "LudoLab/1.0 (contact@ludo.school)", "AIC-User-Agent": "LudoLab (contact@ludo.school)"}
AIC = {  # slug: (artwork id, image id, tên tranh tiếng Việt, tác giả, năm)
 "interesting-decisions": (41624, "8709aaab-8a03-93a1-4382-e5cdba55bb16", "Những người chơi cờ", "Anders Zorn", "1891"),
 "inventing-on-principle": (90589, "73e8e4ba-79e8-71d5-a731-05acce0d1035", "Đồng hồ thiên văn astrolabe", "khuyết danh, Iran", "cuối thế kỷ 18"),
 "mda-framework": (57819, "ce583554-7fac-705e-2130-ec94c1abb2e2", "Đồng hồ treo tường", "Jean Pierre Latz", "khoảng 1735–1740"),
 "players-who-suit-muds": (45931, "1342c626-ae55-3e61-448f-bf2af3e62a8e", "Những người chơi bài", "Charles Émile Jacque", "1850"),
 "flow-in-games": (24645, "b3974542-b9b4-7568-fc4b-966738f61d78", "Dưới con sóng ngoài khơi Kanagawa", "Katsushika Hokusai", "1830–1833"),
 "formal-abstract-design-tools": (109536, "e88f0459-5aaa-94e0-c40d-db0c4fce644f", "Bàn cờ vua và cờ thỏ cáo", "Johann Nicolaus Haberstumpf", "khoảng 1700"),
 "the-chemistry-of-game-design": (15190, "5bd2d27f-ad6f-2446-eefd-05ace768085e", "Những nhà thiên văn", "Donato Creti", "1711"),
 "ludonarrative-dissonance": (89856, "ea632771-07fe-0c80-a565-ef1624b28465", "Diễn viên Bando Mitsugoro II", "Tōshūsai Sharaku", "1794"),
 "makers-schedule-managers-schedule": (250184, "74f1d26d-7087-5676-1e0f-49f32f37f880", "Người thợ mộc trong xưởng", "khuyết danh", "1864"),
 "ai-da-giet-chet-game-cua-chung-ta": (150406, "7739a403-99b6-d151-c892-e93a0b17e4ef", "Phong cảnh với các tiên nhân chơi cờ vây", "Đới Tiến (Dai Jin)", "thế kỷ 15–16"),
 "conceptualizing-coziness": (11050, "0c3cfa88-eaac-afd5-63eb-c74e7b4d9382", "Miyanokoshi, trong loạt Sáu mươi chín trạm đường Kisokaido", "Utagawa Hiroshige", "khoảng 1835–1838"),
}
YT = {"juice-it-or-lose-it": "Fy0aCDmgnxg", "the-art-of-screenshake": "AJdEqssNZ-U", "super-mario-3d-world-4-step-level-design": "dBmIkEvEBtA",
      "the-dragon-speech": "CBrj4S24074", "the-secret-of-psalm-46": "u0OY1RDe8Yg", "video-games-and-the-human-condition": "SqFu5O-oPmU",
      "origins-of-pattern-theory": "98LdFA-_zfA"}
WM = {  # sách còn thiếu bìa: (tên file trên Commons, tên tranh, tác giả, năm)
 "game-based-and-adaptive-learning-strategies": ("Chardin - The Young Schoolmistress, about 1737.jpg", "Cô giáo nhỏ", "Jean Siméon Chardin", "khoảng 1737"),
 "viet-nam-phong-tuc": ("Dong Ho painting - Muc dong doc sach.jpg", "Mục đồng đọc sách (tranh Đông Hồ)", "Tranh dân gian Đông Hồ", ""),
}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=H)).read()
def trim(im):
    bg = Image.new("RGB", im.size, im.getpixel((3, 3)))
    bb = ImageChops.difference(im, bg).convert("L").point(lambda x: 255 if x > 28 else 0).getbbox()
    return im.crop(bb) if bb else im


def crop(im, ratio):
    w, h = im.size
    if w / h > ratio: nw = int(h * ratio); x = (w - nw) // 2; return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = (h - nh) // 3; return im.crop((0, y, w, y + nh))
p = R / "data/books.json"; d = json.loads(p.read_text(encoding="utf-8")); B = {b["slug"]: b for b in d["books"]}
for s, (aid, iid, nm, ar, yr) in AIC.items():
    f = OUT / f"{s}.jpg"
    if not f.exists():
        im = Image.open(io.BytesIO(get(f"https://www.artic.edu/iiif/2/{iid}/full/843,/0/default.jpg"))).convert("RGB")
        crop(trim(im), 16 / 9).resize((800, 450), Image.LANCZOS).save(f, quality=86)
    B[s]["thumb"] = {"path": f"assets/thumbs/{s}.jpg", "art": f"{nm}, {ar}" + (f" ({yr})" if yr else ""), "license": "CC0",
                     "source_name": "Art Institute of Chicago", "source_url": f"https://www.artic.edu/artworks/{aid}"}
for s, vid in YT.items():
    B[s]["thumb"] = {"url": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "source_name": "YouTube", "source_url": f"https://www.youtube.com/watch?v={vid}"}
for s, (fn, nm, ar, yr) in WM.items():
    name = fn.replace(" ", "_"); h = hashlib.md5(name.encode()).hexdigest()
    url = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{urllib.parse.quote(name)}/960px-{urllib.parse.quote(name)}"
    f = R / "assets/covers" / f"{s}.src.jpg"
    try:
        if not f.exists(): f.write_bytes(get(url))
        print("ok", s)
    except Exception as ex:
        print("lỗi", s, ex)
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
