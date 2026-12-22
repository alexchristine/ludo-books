"""Ảnh cho Game tuyển chọn (22/12/2026): poster có logo làm ảnh đại diện, thêm vài ảnh cho mỗi game.
Game trên Steam: ảnh bìa (header) và ảnh chụp màn hình chính thức, nhúng từ Steam. Game khác: ảnh chính thức nhúng từ trang nhà phát hành,
hoặc ảnh giấy phép mở trên Wikimedia Commons (ghi tác giả và giấy phép). Ludo Lab không lưu bản sao ảnh nào."""
import json, pathlib, urllib.request, time
R = pathlib.Path(__file__).resolve().parents[1]
ST = json.loads((R / "scripts/games_steam_2026-12-22.json").read_text(encoding="utf-8"))
CH = json.loads((R / "scripts/games_images_2026-12-22.json").read_text(encoding="utf-8")); S, C = CH["sel"], CH["cs"]
p = R / "data/books.json"; d = json.loads(p.read_text(encoding="utf-8")); B = {b["slug"]: b for b in d["books"]}
NOTE_ST = "Ảnh chính thức của nhà phát hành, nhúng từ Steam; Ludo Lab không lưu bản sao."
SKIP = {"papers-please": [1, 2, 3, 4], "return-of-the-obra-dinn": [1, 2, 3, 4], "her-story": [0]}   # bỏ màn hình tiêu đề; Her Story chỉ dùng ảnh giao diện
for slug, s in ST.items():
    b = B[slug]
    if "header" not in s:
        x = json.load(urllib.request.urlopen(f"https://store.steampowered.com/api/appdetails?appids={s['id']}&filters=basic", timeout=20))[str(s["id"])]["data"]
        s["header"] = x["header_image"]; time.sleep(0.4)
    store = f"https://store.steampowered.com/app/{s['id']}/"
    b["thumb"] = {"url": s["header"], "source_name": "Steam", "source_url": store, "credit": f"Ảnh bìa chính thức của {b['title']}, nhúng từ Steam"}
    idx = SKIP.get(slug, [0, 1, 2, 3])
    b["game"]["shots"] = [{"url": s["shots"][i][0], "full": s["shots"][i][1]} for i in idx if i < len(s["shots"])]
    b["game"]["shots_note"] = NOTE_ST; b["game"]["shots_src"] = store
(R / "scripts/games_steam_2026-12-22.json").write_text(json.dumps(ST, indent=1), encoding="utf-8")
def off(slug, key, name, page, poster_credit, fit=None):
    b = B[slug]; u = S[key]
    b["thumb"] = {"url": u[0], "source_name": name, "source_url": page, "credit": poster_credit}
    if fit: b["thumb"]["fit"] = fit
    b["game"]["shots"] = [{"url": x, "full": x} for x in u[1:]]
    if u[1:]: b["game"]["shots_note"] = f"Ảnh chính thức, nhúng từ trang của {name}; Ludo Lab không lưu bản sao."; b["game"]["shots_src"] = page
def cc(x):
    by = x["artist"] or "Wikimedia Commons"
    return {"url": x["thumb"].split("?")[0], "full": x["page"], "credit": f"{by}, {x['lic'].replace('CC-BY-SA', 'CC BY-SA')}", "credit_url": x["page"]}
off("breath-of-the-wild", "botw", "Nintendo", "https://www.nintendo.com/us/store/products/the-legend-of-zelda-breath-of-the-wild-switch/", "Ảnh bìa chính thức, nhúng từ trang của Nintendo")
B["breath-of-the-wild"]["source_url"] = "https://www.nintendo.com/us/store/products/the-legend-of-zelda-breath-of-the-wild-switch/"
off("shadow-of-the-colossus", "sotc", "PlayStation", "https://www.playstation.com/en-us/games/shadow-of-the-colossus/", "Ảnh bìa chính thức (bản làm lại 2018), nhúng từ trang của PlayStation")
B["shadow-of-the-colossus"]["source_url"] = "https://www.playstation.com/en-us/games/shadow-of-the-colossus/"
off("super-mario-bros", "smb", "Nintendo", "https://www.nintendo.com/en-gb/Games/NES/Super-Mario-Bros--803853.html", "Ảnh chính thức, nhúng từ trang của Nintendo")
B["super-mario-bros"]["source_url"] = "https://www.nintendo.com/en-gb/Games/NES/Super-Mario-Bros--803853.html"; B["super-mario-bros"]["game"]["cta"] = "Xem tại trang Nintendo"
off("tetris", "tetris", "tetris.com", "https://tetris.com/", "Logo chính thức của Tetris, nhúng từ tetris.com", fit="contain")
B["tetris"]["game"]["shots"].append(cc(C["tetris"][0]))
off("pandemic", "pand", "Z-Man Games", "https://www.zmangames.com/game/pandemic/", "Ảnh hộp game chính thức, nhúng từ trang của Z-Man Games", fit="contain")
off("dungeons-and-dragons", "dnd", "Wizards of the Coast", "https://www.dungeonsanddragons.com/", "Ảnh chính thức, nhúng từ trang Dungeons & Dragons")
B["dungeons-and-dragons"]["game"]["shots"] = [cc(x) for x in C["dnd"]]
off("magic-the-gathering", "mtg", "Wizards of the Coast", "https://magic.wizards.com/", "Logo chính thức, nhúng từ trang Magic: The Gathering", fit="contain")
B["magic-the-gathering"]["game"]["shots"] = [cc(x) for x in C["mtg"]]
off("civilization", "civ", "2K", "https://civilization.2k.com/", "Logo của series Civilization, nhúng từ trang của 2K (bản 1991 không còn trang chính thức)")
MS = "https://store-images.s-microsoft.com/image/"
mc = ["apps.415.13510798885735219.53a3b855-fde7-4304-925c-9db1cd1c34a8.b07e27c9-cdb1-4433-982b-7df0888f871c",
      "apps.40856.13510798885735219.85bdba62-631e-4ad9-9829-189064a9ffee.4eefc6c0-8a38-4a23-b219-547fcc435d17", "apps.2227.13510798885735219.85bdba62-631e-4ad9-9829-189064a9ffee.da22b613-aa6a-4418-8540-970ae02e11d6",
      "apps.26021.13510798885735219.b1dc1d11-ab4b-4d8d-832b-53c9622207e3.60aac159-6c05-47b2-92de-c7dc3a2233ac", "apps.47244.13510798885735219.b1dc1d11-ab4b-4d8d-832b-53c9622207e3.742c4e8c-a009-4234-a2d5-89b613234d95"]
b = B["minecraft"]; xbox = "https://www.xbox.com/games/store/minecraft-for-windows/9NBLGGH2JHXJ"
b["thumb"] = {"url": MS + mc[0] + "?w=800", "source_name": "Microsoft Store", "source_url": xbox, "credit": "Ảnh bìa chính thức, nhúng từ Microsoft Store"}
b["game"]["shots"] = [{"url": MS + x + "?w=800", "full": MS + x + "?w=1920"} for x in mc[1:]]
b["game"]["shots_note"] = "Ảnh chính thức của Mojang, nhúng từ Microsoft Store; Ludo Lab không lưu bản sao."; b["game"]["shots_src"] = xbox
def commons_game(slug, key, fit=None):
    xs = [cc(x) for x in C[key]]; b = B[slug]
    b["thumb"] = {"url": xs[0]["url"], "source_name": "Wikimedia Commons", "source_url": xs[0]["credit_url"], "credit": "Ảnh: " + xs[0]["credit"] + ", qua Wikimedia Commons"}
    if fit: b["thumb"]["fit"] = fit
    b["game"]["shots"] = xs if len(xs) < 3 else xs[1:]
commons_game("co-vay", "go"); commons_game("passage", "passage", fit="contain"); commons_game("o-an-quan", "oaq", fit="contain")
for s in d["shelves"]:
    if s["id"] == "game": s["blurb"] = "Những trò chơi đáng chơi để học nghề, từ game điện tử tới trò chơi dân gian."
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(sum(1 for b in d["books"] if b.get("kind") == "game" and b.get("thumb")), "game có poster;", sum(len(b["game"].get("shots", [])) for b in d["books"] if b.get("kind") == "game"), "ảnh")
