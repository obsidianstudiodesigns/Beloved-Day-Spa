"""Builds every web image for the Beloved Spa site from the raw files in research/.

research/fb/   photos and logo saved from the spa's Facebook page
research/gen/  photoreal scene images generated for the site
research/ttf/  fonts used to draw the WhatsApp share image
research/zip/  posts the spa sent on WhatsApp; research/team-poster.jpg is their team poster

Run:  python tools/make_assets.py
"""
import pathlib
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "research"
OUT = ROOT / "assets/img"
OUT.mkdir(parents=True, exist_ok=True)

OLIVE = (40, 42, 14)


def load(path):
    return ImageOps.exif_transpose(Image.open(path)).convert("RGB")


def crop_frac(im, box):
    w, h = im.size
    x0, y0, x1, y1 = box
    return im.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))


def save(im, name, width=None, q=80):
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(OUT / f"{name}.webp", "WEBP", quality=q, method=6)
    return im


# Real work from the Facebook page: (output name, source, crop box as fractions, width)
WORK = [
    ("menu-lashes", "p35", (0.30, 0.24, 1.00, 1.00), 900),
    ("menu-brows", "p31", (0.00, 0.33, 0.84, 1.00), 900),
    ("menu-nails", "p19", (0.00, 0.00, 1.00, 0.63), 900),
    ("work-lash-brown", "p34", (0.00, 0.00, 0.66, 0.66), 760),
    ("work-lash-violet", "p32", (0.00, 0.00, 1.00, 0.63), 760),
    ("work-lash-blue", "p36", (0.37, 0.00, 1.00, 1.00), 760),
    ("work-lash-hazel", "p02", (0.02, 0.30, 0.84, 0.90), 760),
    ("work-nails-aqua", "p38", (0.38, 0.00, 1.00, 1.00), 760),
    ("work-nails-leopard", "p03", (0.34, 0.42, 1.00, 0.98), 760),
    ("work-nails-dots", "p18", (0.00, 0.55, 1.00, 1.00), 760),
    ("work-toes", "p08", (0.00, 0.40, 1.00, 0.98), 760),
    ("work-toes-pink", "p13", (0.03, 0.64, 0.97, 0.985), 760),
    ("work-facial", "p01", (0.00, 0.37, 1.00, 0.985), 760),
    ("work-brows", "p30", (0.00, 0.60, 1.00, 1.00), 760),
    ("work-nails-pink", "p21", (0.00, 0.00, 0.56, 1.00), 760),
]
for name, src, box, width in WORK:
    save(crop_frac(load(RAW / "fb" / f"{src}.jpg"), box), name, width)

# Two more nail sets from the spa's WhatsApp posts (research/zip), cropped clear of the logo badge
save(load(RAW / "zip" / "z07.jpg").crop((40, 430, 1040, 1190)), "work-nails-berry", 760)
save(load(RAW / "zip" / "z02.jpg").crop((548, 372, 1066, 930)), "work-nails-blossom", 760)

# Team portraits, cut from the spa's own team poster (research/team-poster.jpg).
# Gold strokes from the poster are painted out, and each portrait fades into the page colour
# (#14150a, the --night token in style.css) so it melts into the dark section like the poster.
NIGHT = (20, 21, 10)
poster = load(RAW / "team-poster.jpg")
TEAM_BOXES = {"team-marietjie": (195, 250, 555, 700), "team-nicolette": (72, 740, 352, 1090),
              "team-mirriam": (424, 720, 704, 1070), "team-chantal": (768, 712, 1048, 1062)}
for name, box in TEAM_BOXES.items():
    c = poster.crop(box)
    gold = c.convert("HSV").split()[1].point(lambda v: 255 if v > 70 else 0)
    gold = gold.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))
    c = Image.composite(Image.new("RGB", c.size, (8, 8, 8)), c, gold).convert("L").resize((640, 800), Image.LANCZOS)
    c = Image.merge("RGB", [c.point(lambda v, k=k: int(v * k)) for k in (1.0, 0.985, 0.93)])
    fade = Image.new("L", c.size, 0)
    ImageDraw.Draw(fade).ellipse((13, 0, 627, 900), fill=255)
    fade = fade.filter(ImageFilter.GaussianBlur(58))
    bottom = Image.linear_gradient("L").resize(c.size).point(lambda v: 255 if v < 200 else int(255 * (255 - v) / 55))
    fade = ImageChops.multiply(fade, bottom)
    Image.composite(c, Image.new("RGB", c.size, NIGHT), fade).save(OUT / f"{name}.webp", "WEBP", quality=82, method=6)

# Generated scenes
gen = lambda n: load(RAW / "gen" / f"{n}.png")
save(gen("room"), "salon-room", 1264, 80)
save(gen("massage"), "menu-massage", 900)
save(gen("facial"), "menu-facial", 900)
save(gen("wax"), "menu-waxing", 900)

backdrop = gen("backdrop")
save(backdrop, "backdrop-wide", 1920, 72)
bw, bh = backdrop.size
save(backdrop.crop((bw - round(bh * 0.62), 0, bw, bh)), "backdrop-tall", 760, 72)

# Logo: the round emblem with its gold ring, cut out on a transparent ground
logo = load(RAW / "fb" / "logo.jpg")
cx, cy, r = 619, 617, 611
emblem = logo.crop((cx - r, cy - r, cx + r, cy + r))
mask = Image.new("L", emblem.size, 0)
ImageDraw.Draw(mask).ellipse((2, 2, 2 * r - 2, 2 * r - 2), fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(2))
emblem.putalpha(mask)
emblem.resize((720, 720), Image.LANCZOS).save(OUT / "emblem.webp", "WEBP", quality=86, method=6)
emblem.resize((512, 512), Image.LANCZOS).quantize(colors=255, method=Image.Quantize.FASTOCTREE).save(ROOT / "icon-512.png", optimize=True)

# The gold B alone, lifted off the olive field by brightness; used for the tiny favicons
mono = logo.crop((318, 78, 878, 556))
lum = mono.convert("L")
alpha = lum.point(lambda v: max(0, min(255, int((v - 72) * 255 / 95))))
mono_rgba = mono.copy()
mono_rgba.putalpha(alpha)
mono_rgba = mono_rgba.crop(alpha.point(lambda v: 255 if v > 40 else 0).getbbox())
mono_rgba.thumbnail((240, 240), Image.LANCZOS)

# Larger cut for the hero medallion and a small one for the header
emblem.resize((1100, 1100), Image.LANCZOS).save(OUT / "logo-hero.webp", "WEBP", quality=84, method=6)
emblem.resize((160, 160), Image.LANCZOS).save(OUT / "logo-mark.webp", "WEBP", quality=90, method=6)


def square_icon(size, pad=0.16, round_bg=False):
    icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    bg = Image.new("RGBA", (size, size), OLIVE + (255,))
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    if round_bg:
        d.ellipse((0, 0, size - 1, size - 1), fill=255)
    else:
        d.rounded_rectangle((0, 0, size - 1, size - 1), radius=size // 5, fill=255)
    icon.paste(bg, (0, 0), m)
    inner = round(size * (1 - 2 * pad))
    b = mono_rgba.copy()
    b.thumbnail((inner, inner), Image.LANCZOS)
    icon.alpha_composite(b, ((size - b.width) // 2, (size - b.height) // 2))
    return icon


for s in (16, 32, 48, 96):
    square_icon(s, pad=0.1).save(ROOT / f"favicon-{s}.png")
square_icon(256, pad=0.1).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
apple = Image.new("RGB", (180, 180), OLIVE)
b = mono_rgba.copy(); b.thumbnail((124, 124), Image.LANCZOS)
apple.paste(b, ((180 - b.width) // 2, (180 - b.height) // 2), b)
apple.save(ROOT / "apple-touch-icon.png")
emblem.resize((192, 192), Image.LANCZOS).quantize(colors=255, method=Image.Quantize.FASTOCTREE).save(ROOT / "icon-192.png", optimize=True)
mask_icon = Image.new("RGB", (512, 512), OLIVE)
e = emblem.resize((400, 400), Image.LANCZOS)
mask_icon.paste(e, (56, 56), e)
mask_icon.quantize(colors=256).save(ROOT / "icon-maskable-512.png", optimize=True)

# WhatsApp / Facebook share image, 1200 x 630
og = backdrop.resize((1200, round(1200 * bh / bw)), Image.LANCZOS).crop((0, 0, 1200, 630)).convert("RGBA")
shade = Image.new("RGBA", og.size, (12, 13, 4, 0))
sd = ImageDraw.Draw(shade)
for x in range(1200):
    sd.line([(x, 0), (x, 630)], fill=(12, 13, 4, int(150 * max(0, 1 - x / 900))))
og.alpha_composite(shade)
em = emblem.resize((420, 420), Image.LANCZOS)
og.alpha_composite(em, (720, 105))
ttf = RAW / "ttf"
gold = (222, 189, 112)
cream = (240, 232, 212)
d = ImageDraw.Draw(og)
d.text((72, 150), "Beloved Spa", font=ImageFont.truetype(str(ttf / "Marcellus-Regular.ttf"), 86), fill=gold)
d.text((78, 262), "you deserve it", font=ImageFont.truetype(str(ttf / "PinyonScript-Regular.ttf"), 64), fill=cream)
sans = ImageFont.truetype(str(ttf / "AlbertSans.ttf"), 30)
d.text((78, 380), "Lashes, brows, nails, facials,", font=sans, fill=cream)
d.text((78, 420), "massages and waxing", font=sans, fill=cream)
d.text((78, 492), "8 Rivier Street, Middelburg", font=ImageFont.truetype(str(ttf / "AlbertSans.ttf"), 26), fill=gold)
og.convert("RGB").save(OUT / "og-image.jpg", "JPEG", quality=86, optimize=True, progressive=True)

print("assets written to", OUT)
