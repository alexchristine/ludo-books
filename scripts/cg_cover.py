"""Bìa tiếng Việt cho Creating Games: tranh in thạch bản "Trò chơi của trẻ em" (Vuillard, 1897, CC0, Art Institute of Chicago)."""
import io, pathlib, urllib.request
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]; F = R / "scripts/fonts"
H = {"User-Agent": "LudoLab/1.0", "AIC-User-Agent": "LudoLab (contact@ludo.school)"}
im = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(
    "https://www.artic.edu/iiif/2/7be12f9c-f41e-1787-8656-ed47c5fbbc6d/full/1686,/0/default.jpg", headers=H)).read())).convert("RGB")
W, Hh = 600, 900
im = im.crop((250, 230, 250 + 620, 230 + 930)).resize((W, Hh), Image.LANCZOS)
dr = ImageDraw.Draw(im)
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
lines = ["TẠO RA GAME"]; f = mont(46); band = 230
dr.rectangle((0, Hh - band, W, Hh), fill="#efe9dd"); dr.rectangle((0, Hh - band, W, Hh - band + 10), fill="#a64200")
y = Hh - band + 42
for ln in lines: dr.text((40, y), ln, font=f, fill="#1a1a1a"); y += 60
s = ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 21)
dr.text((40, y), "Bản dịch tiếng Việt của Creating Games", font=s, fill="#57514a"); y += 34
dr.text((40, y), "Cathie LeBlanc · Ian Schreiber", font=ImageFont.truetype(str(F / "BeVietnamPro-Medium.ttf"), 21), fill="#1a1a1a"); y += 34
dr.text((40, y), "LUDO SCHOOL", font=mont(16), fill="#a64200")
im.save(R / "assets/covers/creating-games-vi.jpg", quality=88); print("ok")
