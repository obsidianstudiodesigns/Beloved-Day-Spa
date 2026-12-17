"""Builds every page of the Beloved Spa site from one set of details.

Edit numbers, treatments or wording below, then run:  python tools/build.py
If the site moves to its own domain, change SITE and run again.
"""
import html, json, pathlib, urllib.parse
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://obsidianstudiodesigns.github.io/Beloved-Day-Spa/"
UPDATED = "17 December 2026"

NAME = "Beloved Spa"
LEGAL_NAME = "Beloved Day Spa"
TAGLINE = "Relax. Renew. Beloved."
SALON_SHOWN, SALON_TEL = "066 222 3372", "+27662223372"
EMAIL = "nblashesmdb@gmail.com"
STREET = "8 Rivier Street"
TOWN = "Middelburg"
PROVINCE = "Mpumalanga"
POSTCODE = "1055"
MAP = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote("8 Rivier Street, Middelburg, Mpumalanga, 1055")
MAP_EMBED = "https://maps.google.com/maps?q=" + urllib.parse.quote("8 Rivier Street, Middelburg, Mpumalanga") + "&z=16&output=embed"
FACEBOOK = "https://www.facebook.com/profile.php?id=61564668850831"
STUDIO = "https://obsidianstudiodesigns.co.za/"

# The team, from the spa's team poster and flyers:
# (first name, surname, role, shown number, international number, portrait)
TEAM = [
    ("Marietjie", "van der Merwe", "Owner and massage therapist", "064 682 2939", "27646822939", "team-marietjie"),
    ("Nicolette", "Badenhorst", "Lash and nail technician", "082 722 3514", "27827223514", "team-nicolette"),
    ("Mirriam", "Mthombeni", "Massage therapist", "071 277 4340", "27712774340", "team-mirriam"),
    ("Chantal", "Engelbrecht", "Somatologist", "076 788 0230", "27767880230", "team-chantal"),
]
# Chantal's number is the one on the spa's mobile, lash and waxing flyers
MOBILE_WA = "27767880230"
LASH_FROM = "R330"

# Treatment menu, from the flyer and the Facebook posts.
# (id, tab label, photo, photo alt, intro, [(group heading or None, [(treatment, note or "")])])
MENU = [
    ("lashes", "Lashes", "menu-lashes", "Close-up of full, fluffy lash extensions on a client's brown eye",
     f"Every set is mapped to your eye shape, from barely-there to full glamour. Full sets start at {LASH_FROM}.",
     [(None, [
         ("Classic lashes", "One extension on each natural lash. Soft, natural definition."),
         ("Volume lashes", "Fans of fine lashes for a full, fluffy look."),
         ("Hybrid lashes", "Classic and volume mixed for wispy texture."),
         ("Mega volume lashes", "Our fullest, darkest and most dramatic set."),
     ])]),
    ("brows", "Brows & tinting", "menu-brows", "Shaped and tinted brow above a green eye with lash extensions",
     "Shape, tint and tidy, so your brows frame your face without daily filling in.",
     [(None, [
         ("Brow shape or wax", ""),
         ("Brow tint", ""),
         ("Lash tint", ""),
         ("Brow shape and tint", ""),
         ("Brow shape, tint and lip wax", ""),
     ])]),
    ("facials", "Facials", "menu-facial", "Serums, a rose quartz roller and a frangipani on green marble",
     "Clean, bright skin with treatments chosen for what your skin needs that day.",
     [(None, [
         ("HydraFacial", "Deep cleanse, exfoliation and hydration in one treatment."),
         ("Dermaplaning", "Gently lifts dead skin and fine facial hair for a smooth finish."),
         ("Pico laser", "Ask us whether it suits your skin and what it can treat."),
     ])]),
    ("nails", "Nails & feet", "menu-nails", "Hands with yellow and floral nail art on a leopard print cloth",
     "Rubber base manicures, pretty toes and pedicures, with nail art if you like.",
     [("Nails", [
         ("Rubber base, no tips", ""),
         ("Rubber base with tips", ""),
         ("Soak off", ""),
         ("Nail art", "Priced per finger"),
     ]),
      ("Pedicures", [
          ("Mini pedicure", ""),
          ("Full pedicure", ""),
          ("Gel toes only", ""),
          ("Nails and feet only", ""),
      ]),
      ("Nail and foot combos", [
          ("Nails and toes", ""),
          ("Nails, mini pedicure and toes", ""),
      ])]),
    ("massages", "Massages", "menu-massage", "Oiled hot stones, a towel and a frangipani on a green massage bed",
     "From a quick shoulder reset to a full hour of hot stones.",
     [("30 minutes", [
         ("Back, neck and shoulder", ""),
         ("Back, neck and shoulder sports", ""),
         ("Back, neck and shoulder hot stones", ""),
         ("Back, neck and shoulder aromatherapy", ""),
         ("Back, neck and shoulder deep tissue", ""),
         ("Indian scalp massage", ""),
     ]),
      ("45 minutes", [
          ("Foot and leg exfoliation with massage", ""),
          ("Hand and arm exfoliation with massage", ""),
          ("Reflexology", ""),
      ]),
      ("60 minutes", [
          ("Full body Swedish", ""),
          ("Full body sports", ""),
          ("Full body hot stones", ""),
          ("Full body aromatherapy", ""),
          ("Full body deep tissue", ""),
          ("Full body lymph drainage", ""),
      ])]),
    ("waxing", "Waxing", "menu-waxing", "Warm golden wax dripping from a spatula into a wax pot",
     "Quick, careful waxing for face and body.",
     [("Face", [
         ("Lip wax", ""), ("Chin wax", ""), ("Nose wax", ""), ("Ear wax", ""), ("Full face wax", ""),
     ]),
      ("Body", [
          ("Under arm wax", ""), ("Full arm wax", ""), ("Half leg wax", ""), ("Full leg wax", ""),
          ("Bikini wax", ""), ("Brazilian wax", ""),
      ])]),
]

# Recent work, all from the spa's Facebook page: (photo, alt)
WORK = [
    ("work-lash-brown", "Mega volume lashes on a dark brown eye"),
    ("work-nails-aqua", "Almond nails in aqua and white with silver detail"),
    ("work-lash-hazel", "Client smiling with soft volume lashes and shaped brows"),
    ("work-toes", "Pedicure with nude toes and gold accents"),
    ("work-lash-violet", "Lash set with a touch of violet on a green eye"),
    ("work-nails-leopard", "White nails with leopard print and black tips"),
    ("work-facial", "Before and after a facial, skin brighter and clearer"),
    ("work-nails-dots", "Pink nails with dotted and floral art"),
    ("work-lash-blue", "Fluffy lashes on a blue eye"),
    ("work-toes-pink", "Hot pink toes with sparkle detail"),
    ("work-brows", "Freshly shaped and tinted brows"),
    ("work-nails-pink", "Hot pink and glitter nails"),
    ("work-nails-berry", "Red polka dot French tips with painted blueberries"),
    ("work-nails-blossom", "Hot pink almond nails with hand-painted blossoms"),
]

e = html.escape


def wa(number, text):
    return f"https://wa.me/{number}?text=" + urllib.parse.quote(text)


SALON_WA = SALON_TEL.lstrip("+")
BOOK_TEXT = "Hi Beloved Spa, I would like to book an appointment."


def size(name):
    return Image.open(ROOT / "assets/img" / f"{name}.webp").size


def img(name, alt, cls="", eager=False, sizes=None):
    w, h = size(name)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="assets/img/{name}.webp" width="{w}" height="{h}" alt="{e(alt)}"{c} {load}>'


ICON_FILES = {"whatsapp": "whatsapp-logo", "phone": "phone", "pin": "map-pin", "facebook": "facebook-logo",
              "envelope": "envelope-simple", "list": "list", "x": "x", "language": "translate", "clock": "clock", "car": "car"}
# Phosphor icons (regular weight, MIT licence), copied from @phosphor-icons/core into tools/icons
ICON = {k: (ROOT / "tools/icons" / f"{v}.svg").read_text().split("<svg", 1)[1].split(">", 1)[1].rsplit("</svg>", 1)[0]
        for k, v in ICON_FILES.items()}


def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true" focusable="false">{ICON[name]}</svg>'


def head(title, desc, path="", og_alt="Beloved Spa logo beside dark green velvet", extra=""):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#14150a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="en_ZA">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/og-image.jpg">
<meta property="og:image:secure_url" content="{SITE}assets/img/og-image.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}assets/img/og-image.jpg">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16.png">
<link rel="icon" type="image/png" sizes="96x96" href="favicon-96.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/marcellus-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/albert-sans-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
{extra}</head>
"""


def header(home=True):
    base = "" if home else "./"
    links = [("treatments", "Treatments"), ("work", "Recent work"), ("team", "Our team"), ("visit", "Visit")]
    nav = "".join(f'<a href="{base}#{i}">{t}</a>' for i, t in links)
    return f"""<header class="top" data-top>
  <div class="wrap top-in">
    <a class="brand" href="{base or './'}" aria-label="{NAME} home">
      <img src="assets/img/logo-mark.webp" width="160" height="160" alt="">
      <span>Beloved <i>Spa</i></span>
    </a>
    <nav class="nav" id="nav" aria-label="Main">{nav}
      <a class="btn btn-gold nav-book" href="{wa(SALON_WA, BOOK_TEXT)}" target="_blank" rel="noopener">{icon('whatsapp')}Book on WhatsApp</a>
    </nav>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" data-menu>
      {icon('list', 'ic ic-open')}{icon('x', 'ic ic-close')}<span class="sr">Menu</span>
    </button>
  </div>
</header>
"""


def footer():
    return f"""<footer class="foot">
  <div class="wrap foot-in">
    <div class="foot-brand">
      <img src="assets/img/emblem.webp" width="120" height="120" alt="Beloved Spa emblem" loading="lazy" decoding="async">
      <p>{TAGLINE}</p>
    </div>
    <div class="foot-col">
      <p class="foot-h">Visit</p>
      <p>{STREET}<br>{TOWN}, {PROVINCE}</p>
      <p><a href="tel:{SALON_TEL}">{SALON_SHOWN}</a></p>
    </div>
    <div class="foot-col">
      <p class="foot-h">Around the site</p>
      <p><a href="./#treatments">Treatments</a><br><a href="./#work">Recent work</a><br><a href="./#team">Our team</a></p>
    </div>
    <div class="foot-col">
      <p class="foot-h">Follow</p>
      <p><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a></p>
    </div>
  </div>
  <div class="wrap foot-base">
    <span>&copy; 2026 {LEGAL_NAME}</span>
    <span><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms</a></span>
    <span>Website designed by <a href="{STUDIO}" target="_blank" rel="noopener">Obsidian Studio Designs</a></span>
  </div>
</footer>
"""


def menu_section():
    tabs, panels = [], []
    for n, (mid, label, photo, alt, intro, groups) in enumerate(MENU):
        sel = "true" if n == 0 else "false"
        tabs.append(f'<button role="tab" type="button" id="tab-{mid}" aria-controls="panel-{mid}" aria-selected="{sel}" tabindex="{0 if n == 0 else -1}">{e(label)}</button>')
        body = []
        for gh, items in groups:
            lis = "".join(
                f'<li><span class="t-name">{e(t)}</span>' + (f'<span class="t-note">{e(note)}</span>' if note else "") + "</li>"
                for t, note in items)
            body.append(f'<div class="t-group">' + (f'<h4>{e(gh)}</h4>' if gh else "") + f'<ul>{lis}</ul></div>')
        cols = " t-cols" if len(groups) > 1 else ""
        msg = f"Hi Beloved Spa, I would like to book {label.lower()}."
        panels.append(f"""<div class="panel" role="tabpanel" id="panel-{mid}" aria-labelledby="tab-{mid}" tabindex="0"{'' if n == 0 else ' hidden'}>
      <figure class="panel-photo frame">{img(photo, alt)}</figure>
      <div class="panel-body">
        <h3>{e(label)}</h3>
        <p class="panel-intro">{e(intro)}</p>
        <div class="t-list{cols}">{''.join(body)}</div>
        <a class="btn btn-line" href="{wa(SALON_WA, msg)}" target="_blank" rel="noopener">{icon('whatsapp')}Book on WhatsApp</a>
      </div>
    </div>""")
    return f"""<section class="menu" id="treatments" aria-labelledby="menu-h">
  <div class="wrap">
    <h2 id="menu-h">Treatments</h2>
    <p class="lede">Lash extensions start at {LASH_FROM}. Everything else depends on what you choose, so send us a WhatsApp for a quote before you book.</p>
    <div class="tabs" role="tablist" aria-label="Treatment groups">{''.join(tabs)}</div>
    <div class="panels">{''.join(panels)}</div>
  </div>
</section>
"""


def work_section():
    tiles = "".join(
        f'<li><button type="button" class="tile" data-full="assets/img/{p}.webp" data-alt="{e(a)}" aria-label="Enlarge: {e(a)}">{img(p, a)}</button></li>'
        for p, a in WORK)
    return f"""<section class="work" id="work" aria-labelledby="work-h">
  <div class="wrap">
    <div class="work-head">
      <h2 id="work-h">Recent work</h2>
      <p>Real clients, photographed in the chair. There is plenty more on <a href="{FACEBOOK}" target="_blank" rel="noopener">our Facebook page</a>.</p>
    </div>
    <ul class="masonry">{tiles}</ul>
  </div>
  <dialog class="lightbox" data-lightbox aria-label="Photo">
    <button type="button" class="lb-close" data-close>{icon('x')}<span class="sr">Close</span></button>
    <img src="" alt="" data-lb-img>
  </dialog>
</section>
"""


def person(n, sur, role, shown, num, photo, lead=False):
    msg = f"Hi {n}, I would like to book an appointment at Beloved Spa."
    return f"""<li class="member{' member-lead' if lead else ''}">
      <img class="m-photo" src="assets/img/{photo}.webp" width="640" height="800" alt="Portrait of {e(n)} {e(sur)}" loading="lazy" decoding="async">
      <div class="m-text">
        <h3 class="m-name"><span class="m-first">{e(n)}</span> {e(sur)}</h3>
        <p class="m-role">{e(role)}</p>
        <a class="m-num" href="tel:+{num}">{shown}</a>
        <span class="m-acts">
          <a class="btn btn-gold" href="{wa(num, msg)}" target="_blank" rel="noopener">{icon('whatsapp')}WhatsApp {e(n)}</a>
          <a class="btn btn-line" href="tel:+{num}">{icon('phone')}Call</a>
        </span>
      </div>
    </li>"""


def team_section():
    lead, *rest = TEAM
    return f"""<section class="team" id="team" aria-labelledby="team-h">
  <div class="wrap">
    <div class="team-head">
      <h2 id="team-h">Meet the team</h2>
      <p>Four of us look after you at Beloved Spa. WhatsApp the person who usually does your treatment, or the salon line on <a href="tel:{SALON_TEL}">{SALON_SHOWN}</a>, and we will find you a time.</p>
    </div>
    <ul class="crew">
      {person(*lead, lead=True)}
      {''.join(person(*m) for m in rest)}
    </ul>
  </div>
</section>
"""


def away_section():
    mobile_msg = "Hi Beloved Spa, I would like to book a mobile treatment."
    party_msg = "Hi Beloved Spa, I would like to ask about a spa party or group booking."
    return f"""<section class="away" aria-labelledby="away-h">
  <div class="wrap away-in">
    <div class="away-main">
      <h2 id="away-h">We can come to you</h2>
      <p>Rather stay home? We bring manicures and pedicures, massages, facials, waxing and lashes to your home, office, hotel or lodge anywhere in {TOWN}, so you can relax in your own space.</p>
      <a class="btn btn-gold" href="{wa(MOBILE_WA, mobile_msg)}" target="_blank" rel="noopener">{icon('whatsapp')}Book on WhatsApp</a>
    </div>
    <ul class="away-list">
      <li><h3>Girly spa parties</h3><p>Facials, manicures, pedicures and plenty of pampering with your friends.</p></li>
      <li><h3>Couple treatments</h3><p>Side by side, for two people who both need a break.</p></li>
      <li><h3>Group events</h3><p>Birthdays, bridal showers, staff days or any occasion. <a href="{wa(MOBILE_WA, party_msg)}" target="_blank" rel="noopener">Ask us on WhatsApp</a>.</p></li>
    </ul>
  </div>
</section>
"""


def index():
    title = "Beloved Spa | Lashes, Nails, Facials & Massage in Middelburg"
    desc = "Lashes, brows, nails, pedicures, facials, massages and waxing at 8 Rivier Street, Middelburg, Mpumalanga. Book on WhatsApp."
    ld = {
        "@context": "https://schema.org", "@type": "DaySpa", "name": LEGAL_NAME, "alternateName": NAME,
        "slogan": TAGLINE, "description": desc, "url": SITE,
        "image": SITE + "assets/img/og-image.jpg", "logo": SITE + "icon-512.png",
        "telephone": SALON_TEL, "email": EMAIL, "priceRange": "$$", "currenciesAccepted": "ZAR",
        "knowsLanguage": ["en", "af"],
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": TOWN,
                    "addressRegion": PROVINCE, "postalCode": POSTCODE, "addressCountry": "ZA"},
        "hasMap": MAP, "sameAs": [FACEBOOK],
        "employee": [{"@type": "Person", "name": f"{n} {sur}", "jobTitle": role, "telephone": "+" + num}
                     for n, sur, role, _, num, _ in TEAM],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Treatments", "itemListElement": [
            {"@type": "OfferCatalog", "name": label, "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t}}
                for _, items in groups for t, _ in items]}
            for _, label, _, _, _, groups in MENU]},
    }
    ring_text = "Relax. Renew. Beloved. " * 3
    page = head(title, desc, extra=f'<link rel="preload" as="image" href="assets/img/logo-hero.webp">\n<script type="application/ld+json">{json.dumps(ld)}</script>\n')
    page += f"""<body>
<a class="skip" href="#main">Skip to content</a>
{header()}
<main id="main">
<section class="hero" aria-labelledby="hero-h">
  <picture class="hero-bg">
    <source media="(max-width: 760px)" srcset="assets/img/backdrop-tall.webp">
    <img src="assets/img/backdrop-wide.webp" alt="" width="{size('backdrop-wide')[0]}" height="{size('backdrop-wide')[1]}" fetchpriority="high">
  </picture>
  <div class="wrap hero-in">
    <div class="hero-copy">
      <h1 id="hero-h">Come spoil yourself <span class="script">you deserve it</span></h1>
      <p>Lashes, brows, nails, facials, massages and waxing at our salon on {STREET}, {TOWN}, or at your place.</p>
      <div class="cta">
        <a class="btn btn-gold btn-lg" href="{wa(SALON_WA, BOOK_TEXT)}" target="_blank" rel="noopener">{icon('whatsapp')}Book on WhatsApp</a>
        <a class="btn btn-line btn-lg" href="#treatments">See treatments</a>
      </div>
    </div>
    <div class="medallion">
      <svg class="ring" viewBox="0 0 600 600" aria-hidden="true" focusable="false">
        <defs><path id="ringpath" d="M300,300 m-276,0 a276,276 0 1,1 552,0 a276,276 0 1,1 -552,0"/></defs>
        <circle class="ring-line ring-outer" cx="300" cy="300" r="296" pathLength="100"/>
        <text class="ring-text"><textPath href="#ringpath" textLength="1730" lengthAdjust="spacing">{ring_text}</textPath></text>
      </svg>
      <img class="medallion-logo" src="assets/img/logo-hero.webp" width="1100" height="1100" alt="Beloved Spa logo: a gold B with leaves in a gold ring, with the words Relax. Renew. Beloved." fetchpriority="high">
    </div>
  </div>
</section>

<section class="home" aria-labelledby="home-h">
  <div class="wrap home-in">
    <figure class="home-photo frame">
      {img('salon-room', 'A treatment bed with white linen and a green velvet throw in a softly lit room')}
    </figure>
    <div class="home-copy">
      <h2 id="home-h">A salon that makes you feel at home</h2>
      <p>Beloved Spa is a place to relax and simply enjoy being pampered. Come in for a fresh lash set before a big weekend, a pedicure, or an hour of hot stones when life has been a lot.</p>
      <p>Many of our lash and brow clients know us from NB Lashes Brow &amp; Beauty Studio in Delmas. That chapter closed in October, and the same careful work now carries on here in Middelburg, with facials, massages and waxing under the same roof.</p>
      <ul class="facts">
        <li>{icon('pin')}<span>{STREET}, {TOWN}</span></li>
        <li>{icon('language')}<span>We speak Afrikaans and English</span></li>
        <li>{icon('clock')}<span>By appointment, so your time is yours</span></li>
        <li>{icon('car')}<span>Mobile treatments anywhere in {TOWN}</span></li>
      </ul>
    </div>
  </div>
</section>

{menu_section()}
{away_section()}
{work_section()}
{team_section()}
<section class="visit" id="visit" aria-labelledby="visit-h">
  <div class="wrap visit-in">
    <div class="visit-copy">
      <h2 id="visit-h">Find us</h2>
      <address>
        <a href="{MAP}" target="_blank" rel="noopener">{icon('pin')}<span>{STREET}<br>{TOWN}, {PROVINCE} {POSTCODE}</span></a>
        <a href="tel:{SALON_TEL}">{icon('phone')}<span>{SALON_SHOWN}</span></a>
        <a href="mailto:{EMAIL}">{icon('envelope')}<span>{EMAIL}</span></a>
        <a href="{FACEBOOK}" target="_blank" rel="noopener">{icon('facebook')}<span>Beloved Day Spa on Facebook</span></a>
      </address>
      <a class="btn btn-line" href="{MAP}" target="_blank" rel="noopener">Get directions</a>
    </div>
    <div class="map frame">
      <iframe title="Map showing Beloved Spa at {STREET}, {TOWN}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </div>
</section>
</main>
{footer()}
<a class="dock" href="{wa(SALON_WA, BOOK_TEXT)}" target="_blank" rel="noopener" data-dock>{icon('whatsapp')}Book on WhatsApp</a>
<script src="assets/site.js" defer></script>
</body>
</html>
"""
    return page


def legal(slug, title, desc, body):
    page = head(f"{title} | {NAME}", desc, f"{slug}.html")
    page += f"""<body class="legal-page">
<a class="skip" href="#main">Skip to content</a>
{header(home=False)}
<main id="main" class="legal">
  <div class="wrap legal-in">
    <h1>{e(title)}</h1>
    <p class="updated">Last updated {UPDATED}</p>
    {body}
  </div>
</main>
{footer()}
<script src="assets/site.js" defer></script>
</body>
</html>
"""
    return page


PRIVACY = f"""
<p>{LEGAL_NAME} ("Beloved Spa", "we") respects your privacy. This policy explains what personal information we collect through this website and when you book with us, and how we handle it under the Protection of Personal Information Act, 2013 (POPIA).</p>
<h2>Who we are</h2>
<p>{LEGAL_NAME}, {STREET}, {TOWN}, {PROVINCE}. Phone {SALON_SHOWN}, email <a href="mailto:{EMAIL}">{EMAIL}</a>. We are the responsible party for the information described here.</p>
<h2>What we collect</h2>
<p>This website has no forms, accounts or tracking cookies, and we do not run analytics on it. We only receive personal information when you choose to contact us:</p>
<ul>
<li>When you message us on WhatsApp, call or email: your name, phone number or email address and what you tell us.</li>
<li>When you book: the treatment, date and time, and any health details you share that matter for your treatment, such as allergies, skin sensitivity, pregnancy or recent procedures.</li>
<li>Photos of your treatment, only if you agree to them being taken.</li>
</ul>
<h2>Why we use it</h2>
<ul>
<li>To arrange, confirm and change appointments.</li>
<li>To choose safe products and methods for you.</li>
<li>To reply to your questions.</li>
<li>To share photos of our work on Facebook or this website, only with your permission. You can withdraw that permission at any time and we will take the photo down.</li>
</ul>
<p>We do not sell your information or use it for marketing without your consent.</p>
<h2>Who else sees it</h2>
<p>Messages travel through the service you chose, such as WhatsApp (Meta) or your email provider, under their own privacy terms. The map on our home page is provided by Google Maps, which may set its own cookies when it loads. Our Facebook page is run under Meta's terms. Apart from these, we only share your information if the law requires it.</p>
<h2>How long we keep it</h2>
<p>We keep booking and treatment notes for as long as you are a client and for a reasonable time afterwards, so we can look after you properly on your next visit. Ask us and we will delete what we no longer need.</p>
<h2>Keeping it safe</h2>
<p>Client details are kept on our own phones and records, which are protected and only used by our therapists.</p>
<h2>Your rights</h2>
<p>You may ask what information we hold about you, ask us to correct or delete it, or object to how we use it. Contact us on {SALON_SHOWN} or <a href="mailto:{EMAIL}">{EMAIL}</a>. If you are unhappy with our answer you may complain to the Information Regulator at <a href="https://inforegulator.org.za/" target="_blank" rel="noopener">inforegulator.org.za</a>.</p>
<h2>Changes</h2>
<p>We may update this policy from time to time. The date at the top shows the latest version.</p>
"""

TERMS = f"""
<p>These terms apply to this website and to bookings with {LEGAL_NAME} ("Beloved Spa", "we"). By booking a treatment you agree to them.</p>
<h2>Bookings</h2>
<p>Book by WhatsApp or phone with the salon line or your therapist. Your appointment is confirmed once we reply with a date and time.</p>
<h2>Prices</h2>
<p>Prices depend on the treatment and the look you want and may change from time to time. We will quote you before your treatment. The treatment list on this website is a guide and may change.</p>
<h2>Changing or cancelling</h2>
<p>If you cannot make it, please let us know as early as possible so we can offer the time to someone else. If you are running late, send us a message. We may need to shorten or move a treatment to keep to the next client's time.</p>
<h2>Your health and safety</h2>
<p>Please tell us about allergies, sensitive skin, medication, pregnancy or recent procedures before your treatment. We may ask for a patch test before lash extensions or tinting, and we may decline or adapt a treatment if we feel it is not safe for you. Follow the aftercare advice your therapist gives you.</p>
<h2>Photos</h2>
<p>We may ask to photograph your treatment for Facebook or this website. It is always your choice, and you can ask us to remove a photo at any time.</p>
<h2>This website</h2>
<p>We work to keep the information here correct, but treatments and details can change. Confirm anything important with us before your visit. Links to other websites, such as WhatsApp, Facebook and Google Maps, are provided for convenience and are governed by those services' own terms.</p>
<h2>Contact</h2>
<p>{LEGAL_NAME}, {STREET}, {TOWN}. Phone {SALON_SHOWN}, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
"""


def notfound():
    return f"""<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<base href="/Beloved-Day-Spa/">
<title>Page not found | {NAME}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="nf-page">
<main class="nf">
  <img src="assets/img/emblem.webp" width="200" height="200" alt="Beloved Spa emblem">
  <h1>We could not find that page</h1>
  <p>The link may be old or mistyped. Our treatments, photos and booking details are all on the home page.</p>
  <a class="btn btn-gold" href="./">Back to the home page</a>
</main>
</body>
</html>
"""


def write(name, text):
    (ROOT / name).write_text(text, encoding="utf-8", newline="\n")


write("index.html", index())
write("privacy.html", legal("privacy", "Privacy policy", f"How {NAME} in {TOWN} handles your personal information under POPIA.", PRIVACY))
write("terms.html", legal("terms", "Terms", f"Booking and website terms for {NAME} in {TOWN}.", TERMS))
write("404.html", notfound())
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE}</loc><lastmod>2026-12-17</lastmod><priority>1.0</priority></url>
  <url><loc>{SITE}privacy.html</loc><lastmod>2026-12-17</lastmod><priority>0.3</priority></url>
  <url><loc>{SITE}terms.html</loc><lastmod>2026-12-17</lastmod><priority>0.3</priority></url>
</urlset>
""")
write("site.webmanifest", json.dumps({
    "name": NAME, "short_name": "Beloved", "start_url": "./", "display": "standalone",
    "background_color": "#14150a", "theme_color": "#14150a",
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ]}, indent=2) + "\n")
print("pages written")
