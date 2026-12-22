"""Lấy các đánh dấu và bình luận công khai trong sách từ GitHub Discussions, ghi ra <thư mục>/<slug>.json cho trình đọc.
Mỗi đoạn được bình luận là một discussion do giscus tạo, tiêu đề bắt đầu bằng "Ghi chú · "; thân bài có link
doc?b=<slug>&cfi=<vị trí>&q=<đoạn trích>. Người viết là tác giả bình luận đầu tiên.
Chạy trong GitHub Actions sau khi build: python3 scripts/fetch_notes.py docs/notes   (cần GITHUB_TOKEN có quyền discussions: read)
Không có token (chạy trên máy) thì không ghi gì; trình đọc coi như chưa có ghi chú nào."""
import json, os, pathlib, re, sys, urllib.request, urllib.parse
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else R / "docs/notes"); out.mkdir(parents=True, exist_ok=True)
tok = os.environ.get("GITHUB_TOKEN")
if not tok: print("Không có GITHUB_TOKEN, bỏ qua ghi chú cộng đồng."); raise SystemExit(0)
import build
G = build.GISCUS; owner, name = G["repo"].split("/"); slugs = {b["slug"] for b in build.BOOKS if build.hosted(b)}
Q = """query($o:String!,$n:String!,$c:ID!,$a:String){repository(owner:$o,name:$n){discussions(first:100,after:$a,categoryId:$c,orderBy:{field:CREATED_AT,direction:ASC}){
pageInfo{hasNextPage endCursor} nodes{number title body url createdAt comments(first:1){totalCount nodes{author{login} bodyText createdAt}}}}}}"""
def gql(v):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": Q, "variables": v}).encode(), {"Authorization": "Bearer " + tok, "User-Agent": "LudoLab"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    if d.get("errors"): raise SystemExit("Lỗi GraphQL: " + json.dumps(d["errors"])[:400])
    return d["data"]["repository"]["discussions"]
notes, after = {}, None
while True:
    d = gql({"o": owner, "n": name, "c": G["category_id"], "a": after})
    for x in d["nodes"]:
        if not x["title"].startswith("Ghi chú · "): continue
        m = re.search(r"https?://[^\s)>\]]+[?&]b=[^\s)>\]]+", x["body"] or "")
        if not m: continue
        p = urllib.parse.parse_qs(urllib.parse.urlsplit(m.group(0)).query)
        slug, cfi, q = (p.get(k, [""])[0] for k in ("b", "cfi", "q"))
        c = x["comments"]
        if slug not in slugs or not re.fullmatch(r"epubcfi\([^()\s]{3,600}\)", cfi) or not c["totalCount"]: continue   # chưa có bình luận nào thì chưa hiện
        first = c["nodes"][0]
        notes.setdefault(slug, []).append({"n": x["number"], "cfi": cfi, "q": q[:300], "by": (first.get("author") or {}).get("login") or "ẩn danh",
                                           "c": " ".join((first.get("bodyText") or "").split())[:240], "r": c["totalCount"], "t": x["createdAt"], "url": x["url"]})
    if not d["pageInfo"]["hasNextPage"]: break
    after = d["pageInfo"]["endCursor"]
for slug, lst in notes.items():
    (out / f"{slug}.json").write_text(json.dumps(lst, ensure_ascii=False), encoding="utf-8")
print(sum(len(v) for v in notes.values()), "ghi chú cộng đồng trong", len(notes), "cuốn")
