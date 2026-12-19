#!/usr/bin/env python3
"""Lấy ảnh chân dung có giấy phép mở của tác giả từ Wikipedia / Wikimedia Commons.

Chạy ở thư mục gốc repo ludo-books:
    pip install pillow
    python3 scripts/lay_anh_tac_gia.py

Chạy xong, script tự commit và push ảnh mới cùng data/author-photos.json lên GitHub
(bỏ bước này bằng: python3 scripts/lay_anh_tac_gia.py --no-push). Sau đó nhắn Claude "xong" để gộp ảnh vào trang tác giả.

Kết quả:
    assets/authors/<slug>.jpg      ảnh 320x400, cắt khổ dọc
    data/author-photos.json        nguồn, tác giả ảnh, giấy phép của từng ảnh (Claude sẽ gộp vào authors.json)
    In ra màn hình bảng báo cáo: ảnh nào lấy được, ảnh nào bỏ qua và vì sao.

Chỉ nhận ảnh phạm vi công cộng, CC0, CC BY, CC BY-SA. Bỏ qua ảnh fair use, non-free hoặc không rõ giấy phép.
"""
import io, json, re, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Cần cài Pillow: pip install pillow")

ROOT = Path(__file__).resolve().parents[1]
AUTH = json.loads((ROOT / "data/authors.json").read_text(encoding="utf-8"))["authors"]
OUTDIR = ROOT / "assets/authors"; OUTDIR.mkdir(parents=True, exist_ok=True)
UA = "LudoLab-author-photos/1.0 (https://lab.ludo.school; contact@ludo.school)"
OK_LICENSE = re.compile(r"^(public domain|pd|cc0|cc[- ]by(-sa)?([- ][0-9.]+)?([- ][a-z]{2,})?)$", re.I)


def get(url, params=None, raw=False):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                data = r.read()
            return data if raw else json.loads(data)
        except Exception as ex:
            if i == 2: raise
            time.sleep(2)


def strip_html(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def wiki_title(link):
    m = re.match(r"https://(\w+)\.wikipedia\.org/wiki/(.+)", link)
    return (m.group(1), urllib.parse.unquote(m.group(2))) if m else None


def main():
    results, rows = {}, []
    print(f"Đang xử lý {len(AUTH)} tác giả...", flush=True)
    for i, a in enumerate(AUTH, 1):
        print(f"[{i}/{len(AUTH)}] {a['name']}", flush=True)
        if a.get("photo"):
            rows.append((a["slug"], "bỏ qua", "", "đã có ảnh")); continue
        wl = next((wiki_title(l["url"]) for l in a.get("links", []) if "wikipedia.org" in l["url"]), None)
        if not wl:
            rows.append((a["slug"], "bỏ qua", "", "không có link Wikipedia")); continue
        lang, title = wl
        try:
            q = get(f"https://{lang}.wikipedia.org/w/api.php", {"action": "query", "prop": "pageimages", "piprop": "name", "titles": title, "format": "json", "redirects": 1})
            page = next(iter(q["query"]["pages"].values()))
            fname = page.get("pageimage")
            if not fname:
                rows.append((a["slug"], "bỏ qua", "", "trang Wikipedia không có ảnh chính")); continue
            info = get("https://commons.wikimedia.org/w/api.php", {"action": "query", "titles": "File:" + fname, "prop": "imageinfo",
                                                                   "iiprop": "url|extmetadata", "iiurlwidth": 800, "format": "json"})
            p2 = next(iter(info["query"]["pages"].values()))
            if "imageinfo" not in p2:
                rows.append((a["slug"], "bỏ qua", "", "ảnh không nằm trên Commons (có thể là ảnh non-free)")); continue
            ii = p2["imageinfo"][0]; md = ii.get("extmetadata", {})
            lic = strip_html(md.get("LicenseShortName", {}).get("value", ""))
            nonfree = md.get("NonFree", {}).get("value", "") in ("true", "1")
            if nonfree or not OK_LICENSE.match(lic.replace("Public Domain", "public domain")):
                rows.append((a["slug"], "bỏ qua", lic, "giấy phép không phù hợp")); continue
            artist = strip_html(md.get("Artist", {}).get("value", "")) or "không rõ"
            img = Image.open(io.BytesIO(get(ii.get("thumburl") or ii["url"], raw=True))).convert("RGB")
            w, h = img.size; tw = min(w, int(h * 4 / 5)); th = int(tw * 5 / 4)
            left = (w - tw) // 2; top = max(0, min(h - th, int(h * 0.05)))   # lấy phần trên ở giữa, nơi thường có khuôn mặt
            img = img.crop((left, top, left + tw, top + th)).resize((320, 400), Image.LANCZOS)
            out = OUTDIR / f'{a["slug"]}.jpg'; img.save(out, "JPEG", quality=85)
            results[a["slug"]] = {"path": f'assets/authors/{a["slug"]}.jpg', "artist": artist, "license": lic,
                                  "source": ii.get("descriptionurl", ""), "file": fname}
            rows.append((a["slug"], "đã lấy", lic, ""))
            time.sleep(0.5)
        except Exception as ex:
            rows.append((a["slug"], "lỗi", "", str(ex)[:80]))
    (ROOT / "data/author-photos.json").write_text(json.dumps(results, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{'slug':28} {'kết quả':8} {'giấy phép':16} ghi chú")
    for r in rows:
        print(f"{r[0]:28} {r[1]:8} {r[2][:16]:16} {r[3]}")
    print(f"\nĐã lấy {len(results)} ảnh vào assets/authors/, thông tin nguồn ở data/author-photos.json")
    if results and "--no-push" not in sys.argv:
        push(len(results))


def push(n):
    """Commit và push ảnh mới. Nếu lỗi (chưa đăng nhập GitHub, mất mạng...) thì báo để commit bằng Fork."""
    run = lambda *c: subprocess.run(["git", *c], cwd=ROOT, capture_output=True, text=True)
    run("add", "assets/authors", "data/author-photos.json")
    if not run("diff", "--cached", "--quiet").returncode:
        print("Không có gì mới để commit."); return
    c = run("commit", "-m", f"Ảnh tác giả từ Wikimedia Commons ({n} ảnh, chạy scripts/lay_anh_tac_gia.py)")
    if c.returncode:
        print("Commit lỗi:", c.stderr.strip() or c.stdout.strip()); return
    run("pull", "--rebase", "-q")
    p = run("push", "-q")
    if p.returncode:
        print("Đã commit nhưng push lỗi:", p.stderr.strip(), "\nHãy bấm Push trong Fork."); return
    print("Đã commit và push lên GitHub. Nhắn Claude \"xong\" để gộp ảnh vào trang tác giả.")


if __name__ == "__main__":
    main()
