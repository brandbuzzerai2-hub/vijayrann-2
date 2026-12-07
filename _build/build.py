#!/usr/bin/env python3
"""The Vijayran Palace — static site generator (Sujan design system).
python3 build.py  ->  ./dist   (every page keeps its existing royalquestresorts.com URL)"""
import os, shutil, html, json
from data import *
from gen_sketch_svg import get_sketch_svg
from gen_map_svg import get_map_svg

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = OUT = os.path.dirname(HERE)          # pages are written to the repository root (the deployable site)
e = html.escape

class P: R = ""
def u(slug=""): return P.R + (slug + "/" if slug else "")
def img(path, alt="", eager=False, cls=""):
    c = f' class="{cls}"' if cls else ""
    attrs = ' fetchpriority="high" decoding="sync"' if eager else ' loading="lazy" decoding="async"'
    live = "" if path.startswith(("zip-stays/", "activities/", "wedding-drive/")) else f' data-live="{LIVE}{path}"'
    return f'<img{c} src="{P.R}media/wp-content/uploads/{path}"{live} alt="{e(alt)}"{attrs}>'
def roll(t): return f'<span class="roll"><span>{t}</span><span aria-hidden="true">{t}</span></span>'
def btn(t, href, kind="gold", extra=""): return f'<a class="btn btn-{kind}" href="{href}"{extra}>{roll(t)}</a>'
ARW = '<svg class="arw" viewBox="0 0 8 6" fill="currentColor"><path d="M7.06.73 4 3.78.94.73 0 1.67l4 4 4-4z"/></svg>'
ARR_L = '<svg viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M6 1 1 6l5 5M1 6h15"/></svg>'
ARR_R = '<svg viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.2"><path d="m10 1 5 5-5 5M15 6H0"/></svg>'
ORN = (
    '<svg class="orn" viewBox="0 0 144 26" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true">'
    '<path d="M2 13h44M98 13h44"/>'
    '<path d="M51 13l4-3.2L59 13l-4 3.2zM85 13l4-3.2L93 13l-4 3.2z"/>'
    '<path d="M60 19.5V12c0-2.6 2-4.6 4.4-4.9 1-2.5 4.2-4.6 7.6-5.6 3.4 1 6.6 3.1 7.6 5.6 2.4.3 4.4 2.3 4.4 4.9v7.5"/>'
    '<path d="M64.5 19.5c0-4.2 3.3-7.5 7.5-9.2 4.2 1.7 7.5 5 7.5 9.2"/>'
    '<path d="M61 20.5h22"/>'
    '<circle cx="72" cy="14.5" r="2.1" fill="currentColor" stroke="none"/>'
    '</svg>'
)
ORN_L = ORN.replace('class="orn"', 'class="orn orn-l"')

SKETCH = open(os.path.join(ROOT, "assets", "img", "palace-sketch.svg"), encoding="utf-8").read()

MAP = open(os.path.join(ROOT, "assets", "img", "map-jaipur.svg"), encoding="utf-8").read().replace("<svg ", '<svg class="map-ill" ', 1)

ICONS = {
 "Instagram": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.5 5.5a1 1 0 1 1 0 2 1 1 0 0 1 0-2z"/></svg>',
 "Facebook": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8V6.5c0-.8.2-1.5 1.5-1.5H17V2h-2.6C11.6 2 11 3.9 11 5.9V8H9v3h2v11h3V11h2.4l.6-3z"/></svg>',
 "YouTube": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M22 8.2s-.2-1.6-.9-2.3c-.8-.9-1.8-.9-2.2-1C15.8 4.7 12 4.7 12 4.7s-3.8 0-6.9.2c-.4.1-1.4.1-2.2 1C2.2 6.6 2 8.2 2 8.2S1.8 10 1.8 12v1.7c0 1.8.2 3.6.2 3.6s.2 1.6.9 2.3c.8.9 1.9.9 2.4 1 1.7.2 6.7.2 6.7.2s3.8 0 6.9-.3c.4 0 1.4-.1 2.2-1 .7-.7.9-2.3.9-2.3s.2-1.8.2-3.6V12c0-1.9-.2-3.8-.2-3.8zM9.9 15.3V8.9l6 3.2z"/></svg>',
 "Pinterest": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12.2 2C6.7 2 4 5.9 4 9.2c0 2 .8 3.7 2.3 4.4.3.1.5 0 .6-.3l.2-.9c.1-.3 0-.4-.2-.7-.5-.6-.8-1.3-.8-2.4 0-3.1 2.3-5.8 6-5.8 3.3 0 5.1 2 5.1 4.7 0 3.5-1.6 6.5-3.9 6.5-1.3 0-2.2-1-1.9-2.3.4-1.5 1.1-3.2 1.1-4.3 0-1-.5-1.8-1.6-1.8-1.3 0-2.3 1.3-2.3 3.1 0 1.1.4 1.9.4 1.9L7.5 18c-.4 1.8-.1 4 0 4.2 0 .1.2.2.3.1.1-.1 1.4-1.8 1.9-3.4l.7-2.8c.4.7 1.4 1.3 2.6 1.3 3.4 0 5.7-3.1 5.7-7.3C18.7 5 16.1 2 12.2 2z"/></svg>',
 "X": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.3L5.3 21H2.2l7.2-8.3L2 3h6.4l4.4 5.8zm-1.1 16.2h1.7L7.4 4.7H5.6z"/></svg>',
}

# ---------------------------------------------------------------- extra content
WEATHER = ("Jaipur is at its best from October to March: warm, sunny days and cool evenings, with winter nights in December and January turning chilly. "
           "April to June is hot and dry, and the monsoon arrives from July to September, turning the Aravalli hills green.")
PACK = ("Light cottons and linens for the day; a shawl or light jacket for winter evenings and early-morning safaris. "
        "Swimwear for the pool, comfortable walking shoes for heritage walks, a hat and sunscreen for jeep and camel safaris, and something festive for folk evenings.")
NEED = (f"Check-in is at 2:00 PM and check-out at 11:00 AM. {FAQ[3][1]} {FAQ[4][1]} Wi-Fi is available across the resort, and vegetarian and Jain meals are prepared on request.")
DIRECTIONS = (f"{ADDRESS}. The palace sits in the Aravalli hills at Kukas, off the Jaipur–Delhi highway (NH-48), about 12 km north of Amber Fort and a short drive from Jaipur city and Jaipur International Airport. "
              f"<a href='https://www.google.com/maps/search/?api=1&query=The+Vijayran+Palace+Kukas+Jaipur'>Open in Google Maps</a>.")
INFO = [("Maps and directions", DIRECTIONS), ("Need to know", NEED), ("What to pack", PACK), ("Weather", '<span class="wx-inline" data-wx="inline" hidden></span>' + WEATHER)]

# ---------------------------------------------------------------- chrome
MENU_COLS = [
 ("Stay", [("Our Stays","accommodation")] + [(r["name"], r["slug"]) for r in ROOMS]),
 ("Experience", [("Royal Palace Stroll","royal-heritage-stroll"),("Weddings","best-destination-wedding-venues-in-jaipur"),("Activities & Spa","yoga-spa-pool-luxury-resort-jaipur-rajasthan"),("Dining","best-luxury-dining-resort-in-jaipur"),
                 ("Attractions","top-holiday-resort-in-jaipur-for-family"),("Day Outing","resort-near-jaipur-for-day-outing"),("Packages & Offers","winter-summer-package"),("Gallery","heritage-wedding-resort-jaipur-rajasthan")]),
]
MENU_SM = [("Our Story","about-us-luxury-resort-of-jaipur"),("Royal Palace Stroll","royal-heritage-stroll"),("Guest Reviews","testimonial"),("Contact","get-in-touch-resort-in-kukas-jaipur"),("FAQ","faq"),("Careers","career")]

def nav(light):
    cols = "".join(f'<div class="m-col"><h4><span>{g}</span></h4>' + "".join(f'<a class="m-link" href="{u(s)}"><span>{n}</span></a>' for n, s in it) + "</div>" for g, it in MENU_COLS)
    fc = f'''<a class="m-card" href="{u('presidential-villas')}">
  <div class="im">{img('2021/04/Villa-Master-Room.jpg', 'Presidential Villas')}</div>
  <div class="m-card-body">
    <span class="m-tag">Royal Residence</span>
    <p><span>Presidential Villas</span></p>
    <small>5 villas · Private plunge pool &amp; garden</small>
  </div>
</a>
<a class="m-card" href="{u('best-destination-wedding-venues-in-jaipur')}">
  <div class="im">{img('2021/06/g10.jpg', 'Weddings at the Palace')}</div>
  <div class="m-card-body">
    <span class="m-tag">Destination Celebrations</span>
    <p><span>Weddings at the Palace</span></p>
    <small>Palatial lawns &amp; banquet for 100–1,500 guests</small>
  </div>
</a>'''
    sm = (f'<div class="m-col sm"><h4><span>The Palace</span></h4>'
          + "".join(f'<a class="m-link" href="{u(s)}"><span>{n}</span></a>' for n, s in MENU_SM)
          + f'''<div class="m-concierge">
  <span class="mc-tag">Palace Concierge</span>
  <p>24/7 Reservations &amp; Inquiries</p>
  <a class="mc-tel" href="tel:{TEL_ROOMS}">{PHONE_ROOMS}</a>
</div></div>''')
    m_bot = f'''<div class="menu-bot">
  <div class="mb-col mb-res">
    <span class="mb-lbl">Direct Reservations</span>
    <div class="mb-links">
      <a href="tel:{TEL_ROOMS}">{PHONE_ROOMS}</a>
      <span class="mb-sep">·</span>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </div>
  <div class="mb-col mb-loc">
    <span class="mb-lbl">Palace Location</span>
    <div class="mb-links">
      <span>NH-8, Kukas, Jaipur · Near Amber Fort</span>
    </div>
  </div>
  <div class="mb-col mb-soc">
    <span class="mb-lbl">Connect with the Palace</span>
    <div class="m-social">''' + "".join(f'<a href="{h}" target="_blank" rel="noopener"><span>{n}</span></a>' for n, h in SOCIAL) + '''</div>
  </div>
</div>'''
    books = [("Book a stay","Check rates & availability",BOOK,"2021/05/img01.jpg"),
             ("Weddings & events","Send an enquiry",u("best-destination-wedding-venues-in-jaipur")+"#enquire","2021/06/g5.jpg"),
             ("Day outing","Pool, high tea & dinner",u("resort-near-jaipur-for-day-outing"),"2021/04/LUCK7602.jpg"),
             ("Call reservations",PHONE_ROOMS,f"tel:{TEL_ROOMS}","2021/06/Main-Gate.jpg")]
    bk = "".join(f'<a class="book-item" href="{h}"><div class="im">{img(p,t)}</div><div class="tx"><b>{t}</b><small>{s}</small></div></a>' for t, s, h, p in books)
    return f"""<header class="nav{' is-light' if light else ''}">
 <div class="nav-l"><button class="nav-menu" aria-label="Menu" aria-expanded="false"><span class="burger"><i></i><i></i><i></i></span><span class="roll"><span>Menu</span><span>Close</span></span></button></div>
 <a class="logo" href="{u()}" aria-label="The Vijayran Palace by Royal Quest Resorts — home"><img class="lg-w" src="{P.R}assets/img/logo-white.svg" alt="The Vijayran Palace by Royal Quest Resorts" width="323" height="72"><img class="lg-g" src="{P.R}assets/img/logo-gold.svg" alt="" aria-hidden="true" width="323" height="72"></a>
 <div class="book"><button class="btn btn-gold" aria-haspopup="true">{roll('Book now')}{ARW}</button><div class="book-panel">{bk}</div></div>
</header>
<div class="menu" aria-label="Site menu"><div class="menu-in"><div class="menu-grid">{cols}{sm}<div class="m-feat">{fc}</div></div>{m_bot}</div></div>"""

def footer():
    links = [("Our Stays","accommodation"),("Royal Palace Stroll","royal-heritage-stroll"),("Our Story","about-us-luxury-resort-of-jaipur"),("Weddings","best-destination-wedding-venues-in-jaipur"),
             ("Activities & Spa","yoga-spa-pool-luxury-resort-jaipur-rajasthan"),("Dining","best-luxury-dining-resort-in-jaipur"),("Attractions","top-holiday-resort-in-jaipur-for-family"),
             ("Day Outing","resort-near-jaipur-for-day-outing"),("Packages & Offers","winter-summer-package"),("Gallery","heritage-wedding-resort-jaipur-rajasthan"),
             ("Guest Reviews","testimonial"),("FAQ","faq"),("Careers","career"),("Contact","get-in-touch-resort-in-kukas-jaipur"),("Terms & Conditions","terms-and-conditions")]
    li = "".join(f'<li><a class="ul" href="{u(s)}">{n}</a></li>' for n, s in links)
    soc = "".join(f'<a href="{h}" aria-label="{n}">{ICONS[n]}</a>' for n, h in SOCIAL)
    return f"""<footer class="footer">
 <div class="f-top"><a class="f-logo" href="{u()}"><img class="f-crest" src="{P.R}assets/img/crest.png" alt="Royal Quest Resorts & Hotels crest" width="210" height="214"><img class="f-word" src="{P.R}assets/img/logo-gold.svg" alt="The Vijayran Palace by Royal Quest Resorts" width="323" height="72"></a>
  <div class="f-badges" data-rating-rotator aria-live="polite">
   <div class="f-rating-track">
    <div class="f-rating-item is-active" data-rating-item>
     <span class="f-rlogo is-ta"><img src="{P.R}assets/img/ratings/tripadvisor.svg" alt="Tripadvisor logo" width="26" height="26"></span>
     <div class="f-rcopy">
      <div class="f-rtitle">Rated <strong>4.5</strong> of 5 on Tripadvisor</div>
      <div class="f-rsub">From 284 guest reviews &middot; Circle of Excellence</div>
     </div>
    </div>
    <div class="f-rating-item" data-rating-item>
     <span class="f-rlogo is-gg"><img src="{P.R}assets/img/ratings/google.svg" alt="Google logo" width="24" height="24"></span>
     <div class="f-rcopy">
      <div class="f-rtitle">Rated <strong>4.4</strong> of 5 on Google</div>
      <div class="f-rsub">From 1,300+ verified guest reviews</div>
     </div>
    </div>
   </div>
   <div class="f-rdots" aria-label="Switch platform rating">
    <button type="button" class="f-rdot is-active" data-rating-dot="0" aria-label="Tripadvisor rating"></button>
    <button type="button" class="f-rdot" data-rating-dot="1" aria-label="Google rating"></button>
   </div>
  </div></div>
 <div class="f-grid">
  <div><p class="f-h">Contact Us</p>
   <p class="f-lbl">Reservations:</p><p class="f-txt"><a class="ul" href="mailto:{EMAIL}">{EMAIL}</a><br><a class="ul" href="tel:{TEL_ROOMS}">{PHONE_ROOMS}</a></p>
   <p class="f-lbl">Weddings &amp; events:</p><p class="f-txt"><a class="ul" href="mailto:{EMAIL_SALES}">{EMAIL_SALES}</a><br><a class="ul" href="tel:{TEL_EVENTS}">{PHONE_EVENTS}</a></p>
   <p class="f-lbl">Address:</p><p class="f-txt">{ADDRESS}</p>
   {btn('Contact us', u('get-in-touch-resort-in-kukas-jaipur'), 'line lt')}
   <p class="f-h" style="margin:3rem 0 0">Follow Us</p><div class="f-social" style="margin-top:1.5rem">{soc}</div></div>
  <div><p class="f-h">Explore</p><ul class="f-links" style="grid-template-columns:repeat(2,auto)">{li}</ul></div>
  <div class="news"><p class="f-h">Stay Connected with Vijayran</p>
   <form data-form data-endpoint=""><p class="p-l">Please share your contact details with us if you'd like to be a part of our community.</p>
    <input type="email" required placeholder="Email address" aria-label="Email address">
    <small>I would like to be kept updated on seasonal packages, celebrations and offers from The Vijayran Palace. I can opt out at any time.</small>
    <label class="chk"><input type="checkbox" required> I accept the <a href="{u('terms-and-conditions')}">Terms &amp; Conditions</a></label>
    {'<button class="btn btn-gold" type="submit">' + roll('Subscribe') + '</button>'}</form>
   <p class="form-ok" style="background:rgba(238,232,223,.1);color:#fff">Thank you, you're on the list.</p></div>
 </div>
 <div class="f-bot"><span>© <span data-year>2026</span> Royal Quest Resorts. All rights reserved.</span><span>The Vijayran Palace · Kukas, Jaipur</span></div>
</footer>
<div class="lightbox" aria-hidden="true"><button aria-label="Close">&times;</button><img alt=""></div>
<div class="gal-lb" id="galLb" hidden role="dialog" aria-modal="true" aria-label="Gallery viewer">
 <button type="button" class="gal-lb-close" id="galLbClose" aria-label="Close gallery viewer">&times;</button>
 <button type="button" class="gal-lb-nav is-prev" id="galLbPrev" aria-label="Previous photo">&#8249;</button>
 <figure class="gal-lb-fig"><img id="galLbImg" src="" alt=""><figcaption><span class="lbl" id="galLbTag"></span><p id="galLbCap"></p></figcaption></figure>
 <button type="button" class="gal-lb-nav is-next" id="galLbNext" aria-label="Next photo">&#8250;</button>
</div>"""

def page(path, title, desc, body, light=False, schema=None):
    P.R = "../" * path.count("/")
    canon = SITE + (path[:-10] if path.endswith("index.html") else path)
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    V = P.R + "assets/vendor/"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="The Vijayran Palace"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}">
<link rel="icon" href="{P.R}assets/img/crest.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,200..500;1,6..72,200..500&family=Hanken+Grotesk:wght@300;400;500;600&family=Great+Vibes&family=Italianno&display=swap">
{(f'<link rel="preconnect" href="https://use.typekit.net" crossorigin><link rel="stylesheet" href="https://use.typekit.net/{ADOBE_FONTS_KIT}.css">' if ADOBE_FONTS_KIT else "")}
<link rel="stylesheet" href="{P.R}assets/css/site.css?v=20261207i">
{ld}
</head>
<body>
<svg width="0" height="0" style="position:absolute;left:-9999px;top:-9999px;overflow:hidden;" aria-hidden="true">
  <defs>
    <clipPath id="mehrabClip" clipPathUnits="objectBoundingBox">
      <path d="M 0 1 L 1 1 L 1 0.40 C 1 0.32, 0.93 0.26, 0.86 0.26 C 0.86 0.19, 0.77 0.13, 0.68 0.13 C 0.68 0.07, 0.58 0.02, 0.50 0.00 C 0.42 0.02, 0.32 0.07, 0.32 0.13 C 0.23 0.13, 0.14 0.19, 0.14 0.26 C 0.07 0.26, 0 0.32, 0 0.40 Z" />
    </clipPath>
  </defs>
</svg>
{nav(light)}
<main id="main">
{body}
</main>
{footer()}
<script src="{V}gsap.min.js"></script><script src="{V}ScrollTrigger.min.js"></script><script src="{V}SplitText.min.js"></script>
<script src="{V}Draggable.min.js"></script><script src="{V}InertiaPlugin.min.js"></script><script src="{V}lenis.min.js"></script>
<script src="{P.R}assets/js/site.js?v=20261207i"></script>
</body>
</html>"""
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    open(full, "w", encoding="utf-8").write(doc)

# ---------------------------------------------------------------- components (mirroring Sujan sections)
def hero(media, title, label="", video=None):
    lab = f'<p class="lbl">{label}</p>' if label else ""
    if video:
        if video.startswith("assets/"):
            m = (f'<video autoplay muted loop playsinline preload="auto" poster="{P.R}{media}">'
                 f'<source src="{P.R}{video}" type="video/mp4"></video>')
        else:
            m = (f'<video autoplay muted loop playsinline preload="metadata" poster="{P.R}media/wp-content/uploads/{media}">'
                 f'<source src="{P.R}media/wp-content/uploads/{video}" type="video/mp4"><source src="{LIVE}{video}" type="video/mp4"></video>')
        snd = '<button class="sound" aria-label="Toggle sound" aria-pressed="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="m17 9 4 6M21 9l-4 6"/></svg></button>'
    else:
        m, snd = img(media, title, eager=True), ""
    wx = ('<aside class="wx-hero" data-wx="hero" aria-live="polite" hidden><p class="lbl">At the palace now</p>'
          '<div class="wx-row"><span class="wx-ico" data-wx="icon"></span><button class="wx-temp" data-wx="temp" aria-label="Switch °C/°F"></button></div>'
          '<p class="wx-desc"><span data-wx="desc"></span> · <span data-wx="hilo"></span></p><p class="wx-time"><span data-wx="time"></span> IST · Kukas, Jaipur</p></aside>') if video else ""
    return f'<section class="hero"><div class="hero-media">{m}</div><div class="hero-cap">{lab}<h1 class="t-hero" data-split="hero">{title}</h1></div>{wx}{snd}</section>'

def sketch_markup():
    return f'<div class="sk-wrap" aria-label="Architectural engraving of The Vijayran Palace">{get_sketch_svg(P.R)}</div>'

def intro(title_html, text, tpl=False, sketch=True, ornament=True, kicker=""):
    if not tpl and sketch:
        body_html = text if "<p>" in text else f"<p>{text}</p>"
        k_txt = kicker or "THE ROYAL SANCTUARY"
        return (
            f'<div class="intro-wrap"><section class="intro">'
            f'<div class="st">'
            f'{ORN if ornament else ""}'
            f'<p class="lbl">{k_txt}</p>'
            f'<h2 class="t-xl st-title" data-split>{title_html}</h2>'
            f'<div class="p-l st-copy" data-split="text">{body_html}</div>'
            f'<a class="ul st-cta" href="{u("about-us-luxury-resort-of-jaipur")}">Our story</a>'
            f'<div id="skw"><svg class="sk" viewBox="0 0 1376 774" role="img" aria-label="Pen sketch of a Vijayran Palace courtyard">'
            f'<defs><mask id="skm" maskUnits="userSpaceOnUse" x="0" y="0" width="1376" height="774">'
            f'<g id="skg" stroke="#fff" fill="none" stroke-width="115" stroke-linecap="round"></g>'
            f'</mask></defs>'
            f'<image href="{P.R}assets/img/courtyard-sketch.png" width="1376" height="774" mask="url(#skm)" preserveAspectRatio="xMidYMid meet"/>'
            f'<g id="bird"><g class="fl"><image href="{P.R}assets/img/bird.png" x="712" y="323" width="62" height="41"/></g></g>'
            f'</svg></div>'
            f'</div></section></div>'
        )
    t = f'<h2 class="{"h-xl" if tpl else "t-xl"}" data-split>{title_html}</h2>'
    sk = sketch_markup() if sketch else "<span></span>"
    body_html = text if "<p>" in text else f"<p>{text}</p>"
    return (f'<div class="intro-wrap"><section class="intro{" c-tpl" if tpl else ""}">{ORN if ornament else ""}<div class="intro-title">{t}</div>'
            f'<div class="intro-row"><div class="intro-copy"><div class="p-l" data-split="text">{body_html}</div>'
            f'</div><span></span>{sk}</div></section></div>')

def cert(image, label, quote):
    if isinstance(image, (list, tuple)):
        tiles = "".join(
            f'<div class="cert-tile">{img(p, f"{label} — View {i+1}", eager=True)}</div>'
            for i, p in enumerate(image[:5])
        )
        media = f'<div class="cert-img cert-grid-5">{tiles}</div>'
        cls = " cert-multi"
    else:
        media = f'<div class="cert-img">{img(image, label, eager=True)}</div>'
        cls = ""
    return (f'<section class="cert{cls}">{media}<div class="cert-in">'
            f'<div class="cert-lbl"><i></i><span class="lbl">{label}</span></div><p class="cert-q" data-split>{quote}</p></div></section>')

def rail_items(items, link=True, eager=False):
    out = ""
    for it in items:
        meta = f'<p class="ca-meta">{it["meta"]}</p>' if it.get("meta") else '<div class="ca-line"></div>'
        more = f'<span class="ca-more">{it["link_label"]}</span>' if it.get("link_label") else ""
        inner = (f'<div class="im">{img(it["img"], it["title"], eager=eager)}</div>{meta}<h3>{it["title"]}</h3>'
                 + (f'<p>{it["text"]}</p>' if it.get("text") else "") + more)
        out += (f'<a class="ca-item" href="{it["href"]}" draggable="false">{inner}</a>' if link and it.get("href") else f'<div class="ca-item">{inner}</div>')
    return out

def rail_ui(dots=False):
    if dots: return '<div class="dots"></div>'
    return f'<div class="rail-ui"><div class="rail-bar"><i></i></div><div class="rail-btns"><button data-prev aria-label="Previous">{ARR_L}</button><button data-next aria-label="Next">{ARR_R}</button></div></div>'

def stays_rail(title_html, text, items, kicker="SANCTUARY &amp; ACCOMMODATION"):
    cards = ""
    for i, it in enumerate(items):
        cards += (
            f'<a class="stays-cd rv" style="--rd:{(i % 4) * 0.08:.2f}s" href="{it["href"]}" draggable="false">'
            f'<div class="stays-ph">{img(it["img"], it["title"], eager=True, cls="stays-img")}</div>'
            f'<p class="ca-meta stays-meta">{it["meta"]}</p>'
            f'<h3>{it["title"]}</h3>'
            f'<p class="stays-short">{it["text"]}</p>'
            f'<span class="stays-more ul">{it.get("link_label", "Discover more")}</span>'
            f'</a>'
        )
    return (
        f'<section class="stays-pin" id="stays">'
        f'<div class="stays-rail">'
        f'<div class="stays-tx">'
        f'<p class="lbl">{kicker}</p>'
        f'<h2 class="t-l stays-title" data-split>{title_html}</h2>'
        f'<p class="p stays-lead" data-split="text">{text}</p>'
        f'</div>'
        f'<div class="stays-stage">'
        f'<div class="stays-sc" id="staysSc">{cards}</div>'
        f'<div class="stays-pr" aria-hidden="true"><span id="staysPb"></span></div>'
        f'</div>'
        f'</div></section>'
    )

def collection(title, text, cta, items, bg="", extra_attrs="", kicker="SANCTUARY &amp; ACCOMMODATION", split=False):
    k_html = f'<p class="lbl">{kicker}</p>' if kicker else ""
    if split:
        cta_html = f'<div class="coll-cta">{cta}</div>' if cta else ""
        return (f'<section class="coll coll-grid-sec"{bg}{extra_attrs}><div class="coll-inner">'
                f'<div class="coll-head"><div class="tx">{ORN_L}{k_html}<h2 class="t-l coll-title" data-split>{title}</h2></div>'
                f'<div class="coll-head-r"><p class="p" data-split="text">{text}</p>{cta_html}</div></div>'
                f'<div class="coll-grid">{rail_items(items, eager=True)}</div></div></section>')
    return (f'<section class="coll" data-rail{bg}{extra_attrs}><div class="coll-head"><div class="tx">{ORN_L}{k_html}<h2 class="coll-title" data-split>{title}</h2><p class="p" data-split="text">{text}</p></div>{cta}</div>'
            f'<div class="rail"><div class="rail-track">{rail_items(items, eager=True)}</div></div>{rail_ui()}</section>')

def experiences(title, text, items):
    return (f'<section class="exp" data-rail><div class="exp-head"><h2 class="h-m" data-split>{title}</h2><p class="p-s" data-split="text">{text}</p></div>'
            f'<div class="rail"><div class="rail-track">{rail_items(items, link=False, eager=True)}</div></div>{rail_ui()}</section>')

def gallery(paths, alts=None, title="Gallery"):
    alts = alts or ["The Vijayran Palace"] * len(paths)
    items = [{"img": p, "title": a} for p, a in zip(paths, alts)]
    tr = "".join(f'<div class="ca-item"><div class="im">{img(i["img"], i["title"], eager=True)}</div></div>' for i in items)
    return f'<section class="gal" data-rail><h2 class="h-s" data-split>{title}</h2><div class="rail"><div class="rail-track">{tr}</div></div>{rail_ui(dots=True)}</section>'

def room_gallery(r):
    seen, photos = set(), []
    for p in ([r["card"], r["hero"], r["panel"]] + r["gallery"]):
        if p and p not in seen:
            seen.add(p)
            photos.append(p)
    figs = "".join(
        f'<figure class="room-gal-tile" data-room-tile data-lbl="{e(r["name"])}" data-cap="{e(r["name"])} — View {i+1}" '
        f'data-src="{P.R}media/wp-content/uploads/{p}" tabindex="0" role="button">'
        f'{img(p, f"{r["name"]} — View {i+1}", eager=True)}'
        f'</figure>'
        for i, p in enumerate(photos)
    )
    return (f'<section class="room-gal" id="residence-gallery">'
            f'<div class="room-gal-head">{ORN_L}<p class="lbl">{e(r["count"])}</p>'
            f'<h2 class="h-m" data-split>Inside the <span class="soft">{e(r["name"])}</span></h2></div>'
            f'<div class="room-gal-grid">{figs}</div></section>')

def story(title_html, text, cta, images, head="t-l"):
    first_img = images[0].split("/")[-1] if images else ""
    if "In-Yoga" in first_img or "morning-yoga" in first_img:
        kicker = "ARAVALLI RHYTHM"
        cards = [
            {"roman": "I",   "theme": "Dawn",        "title": "Sunrise Yoga Lawns",
             "desc": "Guided pranayama on the palace lawns as morning light crests the Aravalli ridge.",
             "img": "activities/morning-yoga.jpg"},
            {"roman": "II",  "theme": "Equestrian",  "title": "Marwari Horse Trails",
             "desc": "Saddle up on a noble Marwari stallion through ancient Aravalli foothill trails.",
             "img": "2021/06/horse-img.jpg"},
            {"roman": "III", "theme": "Wilderness",  "title": "Aravalli Jeep Safaris",
             "desc": "Venture deep into wild Rajasthan in open heritage vehicles across rocky ridges.",
             "img": "activities/jeep-safari.jpg"},
            {"roman": "IV",  "theme": "Still Water", "title": "Ambar Taal Infinity Pool",
             "desc": "A tranquil mirror of water bordered by carved sandstone baradari pavilions.",
             "img": "2021/06/ambertallpool-img.jpg"},
            {"roman": "V",   "theme": "Twilight",    "title": "Folk Nights Under Stars",
             "desc": "Kalbeliya dance, Manganiyar melodies, and lantern-lit courtyards as dusk settles.",
             "img": "activities/folk-kalbelia.jpg"},
        ]
    elif "g2.jpg" in first_img:
        kicker = "HERITAGE & CRAFT"
        cards = [
            {"roman": "I",   "theme": "Raj Mahal",    "title": "Botanical Fresco Vaults",
             "desc": "Hand-painted floral motifs and gilded domes crafted by Jaipur's traditional artisans.",
             "img": "2021/06/g2.jpg"},
            {"roman": "II",  "theme": "Carved Stone", "title": "Sandstone Jharokhas",
             "desc": "Lattice-screened balconies and chhatris sculpted in warm honey-toned local sandstone.",
             "img": "2021/06/g4.jpg"},
            {"roman": "III", "theme": "Arrival",      "title": "Gajdwar Sandstone Portal",
             "desc": "Carved Rajputana arches framing the grand arrival into quiet palace courtyards.",
             "img": "2021/06/Main-Gate.jpg"},
            {"roman": "IV",  "theme": "Aangans",      "title": "Private Garden Courtyards",
             "desc": "Checkerboard stone courtyards framed by scalloped Rajputana arches and fountains.",
             "img": "2021/05/cou-02.jpg"},
            {"roman": "V",   "theme": "Hospitality",  "title": "Swarn Mahal Royal Dining",
             "desc": "Hand-painted floral fresco ceilings and royal Rajasthani thalis by chandelier light.",
             "img": "2021/05/dining-01.jpg"},
        ]
    else:
        kicker = "THE PALACE"
        cards = [
            {"roman": "I",   "theme": "Architecture",   "title": "Gajdwar Sandstone Portal",
             "desc": "Carved Rajputana arches framing the grand arrival into quiet palace courtyards.",
             "img": "2021/06/Main-Gate.jpg"},
            {"roman": "II",  "theme": "Private Pools",  "title": "Presidential Villas",
             "desc": "Walled sandstone residences with heated private plunge pools and rose-petal decks.",
             "img": "2021/05/pv04.png"},
            {"roman": "III", "theme": "Ambar Taal",     "title": "Infinity Pool & Baradari",
             "desc": "A mirror-still infinity pool bordered by sandstone pavilions overlooking the hills.",
             "img": "2021/06/ambertallpool-img.jpg"},
            {"roman": "IV",  "theme": "Royal Dining",   "title": "Swarn Mahal Chambers",
             "desc": "Hand-painted floral fresco ceilings and royal Rajasthani thalis by chandelier light.",
             "img": "2021/05/dining-01.jpg"},
            {"roman": "V",   "theme": "Haveli Aangans", "title": "Courtyard Haveli Suites",
             "desc": "Private scalloped-arch verandas opening onto checkerboard stone aangans.",
             "img": "2021/05/cou-02.jpg"},
        ]

    total = len(cards)
    stroll_href = u("royal-heritage-stroll")
    blades = ""
    for i, c in enumerate(cards):
        act = " is-active" if i == 0 else ""
        blades += (
            f'<a class="pav-blade{act}" href="{stroll_href}" data-pav-idx="{i}" aria-label="{e(c["title"])} — Royal Palace Stroll">'
            f'{img(c["img"], c["title"], eager=True, cls="pav-img")}'
            f'<div class="pav-rail" aria-hidden="true">'
            f'<span class="pav-roman">{c["roman"]}</span>'
            f'<span class="pav-rail-lbl">{c["theme"]}</span>'
            f'</div>'
            f'<div class="pav-info">'
            f'<p class="pav-tag">{c["roman"]} &middot; {c["theme"]}</p>'
            f'<h3 class="pav-title">{c["title"]}</h3>'
            f'<p class="pav-desc">{c["desc"]}</p>'
            f'</div>'
            f'</a>'
        )

    return (
        f'<section class="story-chronicle" id="story">'
        f'<div class="pav-wrap">'
        f'<div class="pav-head">'
        f'<div class="pav-head-l">'
        f'<p class="lbl sc-kicker">{kicker}</p>'
        f'<h2 class="sc-title" data-split>{title_html}</h2>'
        f'</div>'
        f'<div class="pav-head-r">'
        f'<p class="sc-p" data-split="text">{text}</p>'
        f'</div>'
        f'</div>'
        f'<div class="pav-blades" data-pav-track>{blades}</div>'
        f'<div class="pav-foot">'
        f'<div class="sc-cta">{cta}</div>'
        f'<div class="pav-prog" aria-label="Chapter progress">'
        f'<span class="pav-count" data-pav-count>01 / 0{total}</span>'
        f'<div class="pav-bar"><span class="pav-fill" data-pav-fill></span></div>'
        f'</div>'
        f'</div>'
        f'</div></section>'
    )

DAY_CLOCK_ACTIVITIES = [
  {"time": "5:30 AM",  "period": "Dawn",      "angle_h": 162.5, "angle_m": 180,
   "label": "Sunrise Yoga & Pranayama",
   "img":   "activities/morning-yoga.jpg",
   "desc":  "Begin with guided yoga to birdsong as the sun crests the Aravalli ridge. Breathe in the cool dawn air and greet the day in stillness.",
   "palette": "#e8b89a", "txt": "#5c2f1a"},
  {"time": "8:00 AM",  "period": "Morning",   "angle_h": 240,   "angle_m": 0,
   "label": "Marwari Horseback Ride",
   "img":   "2021/06/horse-img.jpg",
   "desc":  "Saddle up on a noble Marwari stallion and trot through ancient Aravalli trails as golden morning light dapples the foothills.",
   "palette": "#f4e3b2", "txt": "#5a3e10"},
  {"time": "2:00 PM",  "period": "Afternoon", "angle_h": 60,    "angle_m": 0,
   "label": "Royal Jeep Safari",
   "img":   "activities/jeep-safari.jpg",
   "desc":  "Venture deep into the Aravallis on an open jeep safari. Spot migratory birds, ancient rock formations and wild Rajasthan in full afternoon light.",
   "palette": "#f0ead8", "txt": "#3a2a10"},
  {"time": "6:30 PM",  "period": "Evening",   "angle_h": 195,   "angle_m": 180,
   "label": "Rajasthani Folk Evening",
   "img":   "activities/folk-kalbelia.jpg",
   "desc":  "As dusk paints the hills amber, the palace courtyard comes alive with Kalbeliya dance, Ravanahatha strings and the warm glow of diyas.",
   "palette": "#c96a2a", "txt": "#fff3e8"},
  {"time": "9:00 PM",  "period": "Night",     "angle_h": 270,   "angle_m": 0,
   "label": "Starlit Palace Dinner",
   "img":   "2021/06/g3.jpg",
   "desc":  "Dine under a canopy of stars in the palace lawns. Crystal candelabras, royal thalis and the quiet symphony of the Aravalli night sky.",
   "palette": "#152038", "txt": "#d4af6e"},
]

def day_clock_section():
    slots_js = json.dumps([
        {"period": s["period"], "time": s["time"],
         "angle_h": s["angle_h"], "angle_m": s["angle_m"],
         "palette": s["palette"], "txt": s["txt"]}
        for s in DAY_CLOCK_ACTIVITIES
    ])
    import math as _m
    CX, CY = 100, 100

    # Minimal Jaipur horology dial on cream with subtle 12-petal Suryavanshi lotus compass
    outer_ring = (
        f'<circle cx="{CX}" cy="{CY}" r="90" fill="none" stroke="rgba(50,43,38,0.22)" stroke-width="0.9"/>'
        f'<circle cx="{CX}" cy="{CY}" r="76" fill="none" stroke="rgba(184,150,77,0.22)" stroke-width="0.6" stroke-dasharray="1.5 3.5"/>'
        f'<circle cx="{CX}" cy="{CY}" r="24" fill="none" stroke="rgba(184,150,77,0.28)" stroke-width="0.7"/>'
    )
    petals = ""
    for i in range(12):
        pa = _m.radians(i * 30)
        x1 = CX + 13 * _m.sin(pa); y1 = CY - 13 * _m.cos(pa)
        x2 = CX + 24 * _m.sin(pa); y2 = CY - 24 * _m.cos(pa)
        petals += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="rgba(184,150,77,0.28)" stroke-width="0.7"/>'
    ticks = petals
    for i in range(12):
        a = _m.radians(i * 30)
        is_cardinal = i % 3 == 0
        r_out, r_in = 90, (82 if is_cardinal else 85.5)
        sw = "1.3" if is_cardinal else "0.7"
        sc = "#322B26" if is_cardinal else "rgba(50,43,38,0.45)"
        x1 = CX + r_out * _m.sin(a); y1 = CY - r_out * _m.cos(a)
        x2 = CX + r_in  * _m.sin(a); y2 = CY - r_in  * _m.cos(a)
        ticks += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{sc}" stroke-width="{sw}" stroke-linecap="round"/>'

    nums = (
        f'<text x="{CX}" y="27" text-anchor="middle" dominant-baseline="middle" class="dcs-num">12</text>'
        f'<text x="173" y="{CY}" text-anchor="middle" dominant-baseline="middle" class="dcs-num">3</text>'
        f'<text x="{CX}" y="173" text-anchor="middle" dominant-baseline="middle" class="dcs-num">6</text>'
        f'<text x="27" y="{CY}" text-anchor="middle" dominant-baseline="middle" class="dcs-num">9</text>'
    )
    clock_dial = outer_ring + ticks + nums

    slides_html = ""
    for i, s in enumerate(DAY_CLOCK_ACTIVITIES):
        active = " is-active" if i == 0 else ""
        slides_html += f"""
      <div class="dcs-slide{active}" data-idx="{i}">
        <div class="dcs-img-wrap">
          <div class="dcs-img-inner">{img(s["img"], s["label"], eager=True)}</div>
        </div>
        <div class="dcs-info">
          <div class="dcs-line"></div>
          <p class="dcs-meta">{s["time"]} &middot; {s["period"]}</p>
          <h3 class="dcs-name">{s["label"]}</h3>
          <p class="dcs-desc">{s["desc"]}</p>
          <a class="dcs-cta ul" href="{u("yoga-spa-pool-luxury-resort-jaipur-rajasthan")}">Explore Experiences {ARR_R}</a>
        </div>
      </div>"""

    dots_html = ""
    for i, s in enumerate(DAY_CLOCK_ACTIVITIES):
        active = " is-active" if i == 0 else ""
        dots_html += f'<button class="dcs-dot{active}" data-idx="{i}" aria-label="{s["period"]} — {s["time"]}"><span class="dcs-dot-label">{s["period"]}</span></button>'

    return f"""
<section class="day-clock-section" id="experiences" data-fade>
  <div class="dcs-eyebrow">
    <div class="dcs-eyebrow-l">
      <p class="lbl">Daily Rhythm</p>
      <h2 class="dcs-heading">A Day at the Palace</h2>
    </div>
    <p class="dcs-sub">From morning light across the Aravallis to unhurried evenings beneath the stars.</p>
  </div>
  <div class="dcs-inner">
    <div class="dcs-clock-col">
      <div class="dcs-clock-wrap" id="dcsClockWrap">
        <svg class="dcs-clock-face" id="dcsClockSvg" viewBox="0 0 200 200" aria-hidden="true">
          {clock_dial}
          <g id="dcsHourHand" style="transform:rotate(162.5deg);transform-origin:100px 100px;transition:transform 1.1s cubic-bezier(0.22,1,0.36,1)">
            <line x1="100" y1="108" x2="100" y2="54" stroke="#322B26" stroke-width="2" stroke-linecap="round"/>
          </g>
          <g id="dcsMinHand" style="transform:rotate(180deg);transform-origin:100px 100px;transition:transform 1.1s cubic-bezier(0.22,1,0.36,1)">
            <line x1="100" y1="112" x2="100" y2="30" stroke="#9C7832" stroke-width="1.15" stroke-linecap="round"/>
          </g>
          <g id="dcsSecHand" style="transform:rotate(0deg);transform-origin:100px 100px">
            <line x1="100" y1="114" x2="100" y2="24" stroke="#B8964D" stroke-width="0.65" stroke-linecap="round" opacity="0.85"/>
          </g>
          <circle cx="100" cy="100" r="2.8" fill="#322B26"/>
        </svg>
        <div class="dcs-time-display">
          <span class="dcs-time-period" id="dcsTimePeriod">Dawn</span>
          <span class="dcs-time-val" id="dcsTimeVal">5:30 AM</span>
        </div>
      </div>
      <div class="dcs-dots" role="tablist">
        {dots_html}
      </div>
    </div>

    <div class="dcs-activity-col" id="dcsActivityCol">
      <div class="dcs-slides">
        {slides_html}
      </div>
    </div>
  </div>
  <script>
  (function(){{
    var SLOTS={slots_js};
    var section=document.getElementById('experiences');
    if(!section)return;
    var slides=[].slice.call(section.querySelectorAll('.dcs-slide'));
    var dots=[].slice.call(section.querySelectorAll('.dcs-dot'));
    var hourHand=section.querySelector('#dcsHourHand');
    var minHand=section.querySelector('#dcsMinHand');
    var secHand=section.querySelector('#dcsSecHand');
    var timePeriod=section.querySelector('#dcsTimePeriod');
    var timeVal=section.querySelector('#dcsTimeVal');
    var DURATION=4200;
    var current=0;
    var timer=null;
    var paused=false;
    var currentHourRot=SLOTS[0].angle_h;
    var currentMinRot=SLOTS[0].angle_m;

    function showSlot(idx){{
      slides[current].classList.remove('is-active');
      dots[current].classList.remove('is-active');
      current=(idx+SLOTS.length)%SLOTS.length;
      slides[current].classList.add('is-active');
      dots[current].classList.add('is-active');
      var s=SLOTS[current];

      var targetH=s.angle_h;
      var deltaH=(targetH - (currentHourRot % 360) + 360) % 360;
      if(deltaH === 0 && idx !== 0) deltaH = 360;
      currentHourRot += deltaH;

      var targetM=s.angle_m;
      var deltaM=(targetM - (currentMinRot % 360) + 360) % 360;
      if(deltaM === 0 && idx !== 0) deltaM = 360;
      currentMinRot += deltaM;

      hourHand.style.transform='rotate('+currentHourRot+'deg)';
      minHand.style.transform='rotate('+currentMinRot+'deg)';
      timePeriod.textContent=s.period;
      timeVal.textContent=s.time;
    }}

    function startTimer(){{
      clearTimeout(timer);
      timer=setTimeout(function(){{
        if(!paused)showSlot(current+1);
        startTimer();
      }},DURATION);
    }}

    /* Continuous horological sweep on the gold second hand */
    var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion:reduce)').matches;
    if(secHand&&!reduce){{
      var t0=performance.now();
      (function tick(now){{
        var deg=((now-t0)/1000)*36; /* smooth 10-second horological sweep */
        secHand.style.transform='rotate('+(deg%360).toFixed(2)+'deg)';
        requestAnimationFrame(tick);
      }})(t0);
    }}

    dots.forEach(function(d,i){{
      d.addEventListener('click',function(){{showSlot(i);startTimer();}});
    }});

    var dotsWrap=section.querySelector('.dcs-dots');
    if(dotsWrap){{
      dotsWrap.addEventListener('mouseenter',function(){{paused=true;}});
      dotsWrap.addEventListener('mouseleave',function(){{paused=false;startTimer();}});
    }}

    showSlot(0);
    startTimer();
  }})();
  </script>
</section>"""

def royal_expedition_section():
    stops = [
        {
            "id": "airport",
            "num": "01",
            "name": "Jaipur Airport",
            "tag": "30 km · 45m",
            "full_dist": "30 KM FROM PALACE · ~45 MIN DRIVE",
            "role": "Gateway of Rajasthan",
            "desc": "Where your princely journey begins. Chauffeur-driven luxury palace transfers glide northwards along the scenic highway directly into the peaceful Aravalli valley.",
            "tip": "Private airport transfers can be pre-arranged with the palace concierge."
        },
        {
            "id": "pinkcity",
            "num": "02",
            "name": "Hawa Mahal & Pink City",
            "tag": "19 km · 35m",
            "full_dist": "19 KM FROM PALACE · ~35 MIN DRIVE",
            "role": "Palace of Winds & Bazaars",
            "desc": "Maharaja Sawai Pratap Singh's 1799 architectural masterpiece with 953 honeycombed jharokhas, adjacent to the City Palace, Jantar Mantar, and bustling Johari gem bazaar.",
            "tip": "Visit in the morning when the rising sun illuminates the pink sandstone facade."
        },
        {
            "id": "jalmahal",
            "num": "03",
            "name": "Jal Mahal",
            "tag": "15 km · 25m",
            "full_dist": "15 KM FROM PALACE · ~25 MIN DRIVE",
            "role": "Sunlit Water Palace",
            "desc": "An ethereal pale yellow sandstone palace resting gracefully amidst the turquoise waters of Man Sagar Lake, framed by ancient rolling Aravalli peaks.",
            "tip": "A breathtaking photography viewpoint along Amer Road, especially at twilight."
        },
        {
            "id": "amber",
            "num": "04",
            "name": "Amber Fort",
            "tag": "12 km · 18m",
            "full_dist": "12 KM FROM PALACE · ~18 MIN DRIVE",
            "role": "Citadel of the Kachhwahas",
            "desc": "The colossal 16th-century mountain stronghold renowned for the glittering Sheesh Mahal (Mirror Palace), majestic elephant ramparts, and Maota Lake reflections.",
            "tip": "Enjoy the evening sound-and-light show before returning for high tea at the palace."
        },
        {
            "id": "vijayran",
            "num": "05",
            "name": "The Vijayran Palace",
            "tag": "Kukas · Sanctuary",
            "full_dist": "DESTINATION · KUKAS IN THE ARAVALLIS",
            "role": "Your Palatial Sanctuary",
            "desc": "Nestled in secluded tranquility among the ancient Aravalli hills. Thirty-five royal haveli suites and private pool villas, lush Mughal gardens, and timeless Rajasthani royalty.",
            "tip": "The ultimate haven for stillness, royal dining, and bespoke heritage stays."
        }
    ]

    stop_cards_html = ""
    for idx, s in enumerate(stops):
        active_cls = " is-active" if idx == 0 else ""
        stop_cards_html += (
            f'<button class="exp-stop-card{active_cls}" role="tab" data-stop-idx="{idx}" aria-selected="{"true" if idx==0 else "false"}" '
            f'data-name="{s["name"]}" data-dist="{s["full_dist"]}" data-role="{s["role"]}" data-desc="{s["desc"]}" data-tip="{s["tip"]}">'
            f'<span class="exp-stop-top"><span class="exp-stop-num">{s["num"]}</span><span class="exp-stop-tag">{s["tag"]}</span></span>'
            f'<span class="exp-stop-name">{s["name"]}</span>'
            f'<span class="exp-stop-role">{s["role"]}</span>'
            f'<span class="exp-stop-bar"><i class="exp-bar-fill"></i></span>'
            f'</button>'
        )

    s0 = stops[0]
    return f"""<section class="royal-expedition" id="territory-map" data-fade>
  <div class="exp-inner">
    <div class="exp-header" data-fade>
      <p class="exp-kicker lbl">ROYAL ITINERARY &amp; TERRITORY</p>
      <h2 class="exp-title" data-split>A Journey Through the Princely Realm</h2>
      <p class="exp-lead" data-split="text">Follow the historic royal route from the gates of Jaipur through ancient fortresses and serene waters, arriving at the secluded sanctuary of The Vijayran Palace in the Aravalli hills.</p>
    </div>

    <!-- 5-Stop Interactive Milestone Journey Bar -->
    <div class="exp-stop-cards" role="tablist" aria-label="Royal Route Milestones" data-fade>
      {stop_cards_html}
    </div>

    <!-- Interactive Toolbar: Auto-Ride, Reset, Live Status, 3D Perspective Hint -->
    <div class="exp-toolbar" data-fade>
      <div class="exp-tb-left">
        <button class="exp-btn exp-btn-play" id="expPlayBtn" aria-label="Toggle Royal Journey">
          <svg class="exp-icon-play" viewBox="0 0 24 24" fill="currentColor" width="16" height="16"><path d="M8 5v14l11-7z"/></svg>
          <svg class="exp-icon-pause" viewBox="0 0 24 24" fill="currentColor" width="16" height="16" style="display:none;"><path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/></svg>
          <span id="expPlayLabel">Auto-Ride Journey</span>
        </button>
        <button class="exp-btn exp-btn-reset" id="expResetBtn" aria-label="Reset Route">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="15" height="15"><path d="M1 4v6h6M23 20v-6h-6"/><path d="M20.49 9A9 9 0 0 0 5.64 5.64L1 10m22 4l-4.64 4.36A9 9 0 0 1 3.51 15"/></svg>
          <span>Reset</span>
        </button>
      </div>
      <div class="exp-tb-center">
        <div class="exp-status-pill">
          <span class="exp-status-dot"></span>
          <span id="expStatusText">Embarking from Jaipur Airport (30 km)</span>
        </div>
      </div>
      <div class="exp-tb-right">
        <span class="exp-3d-hint">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" width="16" height="16"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/></svg>
          <span>3D Perspective · Hover to Tilt</span>
        </span>
      </div>
    </div>

    <!-- The Grand 3D Interactive Map Stage -->
    <div class="exp-stage-3d" id="map3DStage" data-fade>
      <div class="exp-card-3d" id="map3DCard">
        <!-- SVG Map Container with Spline & Galloping Horse Rig -->
        <div class="exp-map-wrap">
          {get_map_svg(P.R)}
        </div>

        <!-- 3D Floating Landmark Vignette Card -->
        <div class="exp-float-card" id="expFloatingCard">
          <div class="efc-badge" id="efcBadge">{s0['full_dist']}</div>
          <h3 class="efc-title" id="efcTitle">{s0['name']}</h3>
          <p class="efc-desc" id="efcDesc">{s0['desc']}</p>
          <div class="efc-tip" id="efcTip"><b>Royal Tip:</b> {s0['tip']}</div>
          <div class="efc-actions">
            <a class="efc-link" href="{u('top-holiday-resort-in-jaipur-for-family')}">Explore All Jaipur Attractions &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>"""

def itinerary(title_html, text, cta):
    stops = [
        {
            "name": "The Vijayran Palace",
            "short": "Vijayran Palace",
            "dist": "0 km · Kukas",
            "drive": "Your Royal Sanctuary",
            "note": "Secluded Aravalli foothills estate along NH-8, twelve kilometres north of Amber Fort.",
            "img": "media/wp-content/uploads/2021/06/Main-Gate.jpg",
            "x": 745, "y": 132, "xp": 81.0, "yp": 21.3, "home": True,
            "ico": '<path d="M12 3v2M6 12c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5M4 12h16M6.5 12v7M12 12v7M17.5 12v7M3 19h18"/>',
        },
        {
            "name": "Amber Fort",
            "short": "Amber Fort",
            "dist": "12 km",
            "drive": "18 min drive",
            "note": "16th-century Kachhwaha hilltop citadel celebrated for the Sheesh Mahal and Maota Lake.",
            "img": "assets/img/jaipur/amber-fort.jpg",
            "x": 545, "y": 248, "xp": 59.2, "yp": 40.0, "home": False,
            "ico": '<path d="M3 19h18M5 19V9l3-2 3 2v10M13 19V7l3-2 3 2v12M8 13v2M16 11v2"/>',
        },
        {
            "name": "Jal Mahal",
            "short": "Jal Mahal",
            "dist": "15 km",
            "drive": "25 min drive",
            "note": "Sandstone water palace floating serenely on Man Sagar Lake beneath the Aravalli ridge.",
            "img": "assets/img/jaipur/jal-mahal.jpg",
            "x": 400, "y": 352, "xp": 43.5, "yp": 56.8, "home": False,
            "ico": '<path d="M5 15V10h14v5M8 10c0-2 1.8-3.5 4-3.5s4 1.5 4 3.5M3 17.5c2-1 4-1 6 0s4 1 6 0 4-1 6 0M5 20.5c2-.8 4-.8 6 0s4 .8 6 0"/>',
        },
        {
            "name": "Hawa Mahal",
            "short": "Hawa Mahal",
            "dist": "19 km · Pink City",
            "drive": "35 min drive",
            "note": "The iconic 1799 Palace of Winds with 953 hand-carved terracotta jharokha lattices.",
            "img": "assets/img/jaipur/hawa-mahal.jpg",
            "x": 252, "y": 462, "xp": 27.4, "yp": 74.5, "home": False,
            "ico": '<path d="M4 19h16M5 19v-4h14v4M7 15v-4h10v4M9 11V7.5L12 5l3 2.5V11M12 3v2"/>',
        },
        {
            "name": "City Palace",
            "short": "City Palace",
            "dist": "19 km · Pink City",
            "drive": "35 min drive",
            "note": "Chandra Mahal courtyards, Pitam Niwas Chowk gates, and royal Jaipur textile galleries.",
            "img": "assets/img/jaipur/city-palace.jpg",
            "x": 156, "y": 518, "xp": 17.0, "yp": 83.5, "home": False,
            "ico": '<path d="M3 19h18M6 19v-7h12v7M9 12V8h6v4M10.5 8c0-1.5 1.5-3 1.5-3s1.5 1.5 1.5 3M10 19v-3.5a2 2 0 0 1 4 0V19"/>',
        },
    ]

    rows_html = "".join(
        f'<button type="button" class="rm-stop{" is-active" if i == 1 else ""}" data-rm-idx="{i}" aria-pressed="{"true" if i == 1 else "false"}">'
        f'<span class="rm-stop-n">0{i + 1}</span>'
        f'<span class="rm-stop-name">{e(s["name"])}</span>'
        f'<i aria-hidden="true"></i>'
        f'<span class="rm-stop-dist">{e(s["dist"])}</span>'
        f'</button>'
        for i, s in enumerate(stops)
    )

    pins_html = "".join(
        f'<button type="button" class="iso-pin{" is-active" if i == 1 else ""}{" is-home" if s["home"] else ""}" '
        f'style="left:{s["xp"]}%;top:{s["yp"]}%" '
        f'data-rm-pin="{i}" data-x="{s["x"]}" data-y="{s["y"]}" '
        f'data-name="{e(s["name"])}" data-dist="{e(s["dist"])}" data-drive="{e(s["drive"])}" '
        f'data-note="{e(s["note"])}" data-img="{P.R}{e(s["img"])}" '
        f'aria-label="{e(s["name"])} — {e(s["dist"])}">'
        f'<span class="iso-pin-shadow" aria-hidden="true"></span>'
        f'<span class="iso-pin-stand">'
        f'<span class="iso-pin-badge"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{s["ico"]}</svg></span>'
        f'<span class="iso-pin-tag"><b>{e(s["short"])}</b><small>{e(s["dist"])}</small></span>'
        f'<span class="iso-pin-stem" aria-hidden="true"></span>'
        f'</span>'
        f'<span class="iso-pin-base" aria-hidden="true"></span>'
        f'</button>'
        for i, s in enumerate(stops)
    )

    s_init = stops[1]
    return f"""<section class="itin" id="itinerary">
  <div class="itin-copy">
    <p class="lbl">2.5D Royal Cartography &middot; Jaipur</p>
    <h2 class="t-m" data-split>{title_html}</h2>
    <p class="p" data-split="text">{text}</p>
    <div class="rm-list" role="tablist" aria-label="Jaipur Royal Route Landmarks">{rows_html}</div>
    <div class="itin-act">{cta}</div>
  </div>
  <div class="iso-stage" data-royal-map>
    <!-- 2.5D Isometric Tilted Terrain Diorama -->
    <div class="iso-viewport">
      <div class="iso-plate" id="isoPlate">
        <svg class="iso-svg" viewBox="0 0 920 620" role="img" aria-label="2.5D Isometric terrain map from The Vijayran Palace across the Aravalli hills to Amber Fort, Jal Mahal, Hawa Mahal, and City Palace">
          <defs>
            <linearGradient id="isoGround" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="var(--iso-ground-a)"/>
              <stop offset="100%" stop-color="var(--iso-ground-b)"/>
            </linearGradient>
            <linearGradient id="isoLakeG" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="var(--iso-lake-a)"/>
              <stop offset="100%" stop-color="var(--iso-lake-b)"/>
            </linearGradient>
            <filter id="isoGlow" x="-30%" y="-30%" width="160%" height="160%">
              <feGaussianBlur stdDeviation="3.5" result="b"/>
              <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
            </filter>
          </defs>

          <!-- Sculpted Terrain Surface & Cartographic Grid -->
          <rect x="0" y="0" width="920" height="620" fill="url(#isoGround)"/>
          <g stroke="var(--iso-grid)" stroke-width="0.8">
            <line x1="0" y1="155" x2="920" y2="155"/><line x1="0" y1="310" x2="920" y2="310"/><line x1="0" y1="465" x2="920" y2="465"/>
            <line x1="230" y1="0" x2="230" y2="620"/><line x1="460" y1="0" x2="460" y2="620"/><line x1="690" y1="0" x2="690" y2="620"/>
          </g>
          <rect x="16" y="16" width="888" height="588" fill="none" stroke="var(--iso-border)" stroke-width="1"/>

          <!-- Faceted 2.5D Aravalli Mountain Ridges (Sunlit & Shaded Faces) -->
          <g class="iso-hills">
            <!-- NE Kukas Aravalli Peaks -->
            <polygon points="560,115 675,28 730,108" fill="var(--iso-hill-lt)"/>
            <polygon points="675,28 820,82 730,108" fill="var(--iso-hill-dk)"/>
            <polygon points="735,105 845,32 910,126" fill="var(--iso-hill-lt)"/>
            <polygon points="845,32 920,108 910,126" fill="var(--iso-hill-dk)"/>
            <!-- NW Nahargarh & Jaigarh Escarpment -->
            <polygon points="54,238 195,142 268,236" fill="var(--iso-hill-lt)"/>
            <polygon points="195,142 365,204 268,236" fill="var(--iso-hill-dk)"/>
            <polygon points="285,222 418,122 492,205" fill="var(--iso-hill-lt)"/>
            <polygon points="418,122 548,178 492,205" fill="var(--iso-hill-dk)"/>
            <!-- Soft Contour Echo Lines -->
            <path d="M 520 135 C 625 98, 740 112, 900 158" fill="none" stroke="var(--iso-contour)" stroke-width="1"/>
            <path d="M 38 272 C 155 244, 295 268, 435 218" fill="none" stroke="var(--iso-contour)" stroke-width="1"/>
          </g>
          <text class="iso-geo" x="775" y="156" text-anchor="middle">ARAVALLI PEAKS</text>
          <text class="iso-geo" x="210" y="264" text-anchor="middle">NAHARGARH RIDGE</text>

          <!-- Shimmering Man Sagar Lake -->
          <g class="iso-lake">
            <path d="M 322 332 C 350 302, 432 298, 472 326 C 498 344, 488 386, 446 398 C 398 412, 336 398, 318 370 C 306 352, 310 342, 322 332 Z"
                  fill="url(#isoLakeG)" stroke="var(--iso-lake-edge)" stroke-width="1.2"/>
            <path class="iso-ripple" d="M 352 346 Q 388 338 424 346" fill="none" stroke="var(--iso-ripple)" stroke-width="1.1" stroke-linecap="round"/>
            <path class="iso-ripple" d="M 366 368 Q 405 361 444 368" fill="none" stroke="var(--iso-ripple)" stroke-width="1.1" stroke-linecap="round"/>
            <text class="iso-water" x="405" y="388" text-anchor="middle">Man Sagar Lake</text>
          </g>

          <!-- Walled Pink City Terracotta Quarter -->
          <g class="iso-city">
            <rect x="86" y="432" width="226" height="142" fill="var(--iso-city-bg)" stroke="var(--iso-city-line)" stroke-width="1"/>
            <line x1="161" y1="432" x2="161" y2="574" stroke="var(--iso-city-line)" stroke-width="0.8"/>
            <line x1="236" y1="432" x2="236" y2="574" stroke="var(--iso-city-line)" stroke-width="0.8"/>
            <line x1="86" y1="480" x2="312" y2="480" stroke="var(--iso-city-line)" stroke-width="0.8"/>
            <line x1="86" y1="528" x2="312" y2="528" stroke="var(--iso-city-line)" stroke-width="0.8"/>
          </g>
          <text class="iso-geo" x="200" y="592" text-anchor="middle">WALLED PINK CITY</text>

          <!-- Royal Compass Emblem -->
          <g transform="translate(86,86)" stroke="var(--iso-compass)" fill="none" stroke-width="1">
            <circle r="28" stroke-dasharray="2 3" stroke-opacity="0.55"/>
            <circle r="19"/>
            <path d="M0-24 L4-4 L24 0 L4 4 L0 24 L-4 4 L-24 0 L-4-4 Z" fill="var(--iso-compass-fill)"/>
            <text x="0" y="-31" text-anchor="middle" class="iso-comp-n">N</text>
          </g>

          <!-- Royal Highway Base & Glowing Gold Route -->
          <path id="itinRouteBase" d="M 745 132 C 675 152, 608 202, 545 248 C 482 292, 452 316, 400 352 C 344 392, 300 426, 252 462 C 216 488, 184 504, 156 518"
                fill="none" stroke="var(--iso-road-base)" stroke-width="2.4" stroke-dasharray="5 6" stroke-linecap="round"/>
          <path id="itinRouteTrail" d="M 745 132 C 675 152, 608 202, 545 248 C 482 292, 452 316, 400 352 C 344 392, 300 426, 252 462 C 216 488, 184 504, 156 518"
                fill="none" stroke="var(--iso-route)" stroke-width="3.2" stroke-linecap="round" filter="url(#isoGlow)"/>

          <!-- Gliding Golden Traveler Orb -->
          <g id="itinMarker" transform="translate(545,248)" aria-hidden="true">
            <circle r="12" fill="var(--iso-route)" fill-opacity="0.24"/>
            <circle r="5" fill="var(--iso-route)" stroke="#FAF8F4" stroke-width="1.4"/>
          </g>
        </svg>

        <!-- 5 Upright 3D Monument Markers standing off the tilted terrain -->
        <div class="iso-pins">{pins_html}</div>
      </div>
    </div>

    <!-- Floating Landmark Dossier Card -->
    <aside class="iso-card" aria-live="polite">
      <div class="iso-card-im"><img id="rmCardImg" src="{P.R}{e(s_init['img'])}" alt="{e(s_init['name'])}" decoding="async"></div>
      <div class="iso-card-body">
        <p class="iso-card-meta"><span id="rmCardDist">{e(s_init['dist'])}</span> &middot; <span id="rmCardDrive">{e(s_init['drive'])}</span></p>
        <h3 class="iso-card-title" id="rmCardTitle">{e(s_init['name'])}</h3>
        <p class="iso-card-note" id="rmCardNote">{e(s_init['note'])}</p>
      </div>
    </aside>
  </div>
</section>"""

def guest_voices():
    slides = ""
    for idx, (q, n) in enumerate(REVIEWS):
        act = " is-active" if idx == 0 else ""
        slides += (
            f'<figure class="gs-slide{act}" data-gs-slide="{idx}">'
            f'<blockquote class="gs-quote">“{q}”</blockquote>'
            f'<figcaption class="gs-attr">'
            f'<span class="gs-name">{n}</span>'
            f'</figcaption>'
            f'</figure>'
        )

    return (
        f'<section class="guest-salon" id="guest-reviews">'
        f'<div class="gs-inner">'
        f'{ORN}'
        f'<p class="lbl gs-kicker">GUEST CHRONICLES &middot; TRIPADVISOR 4.5 OF 5</p>'
        f'<div class="gs-stage">{slides}</div>'
        f'<div class="gs-progress" aria-hidden="true"><i class="gs-progress-bar"></i></div>'
        f'<div class="gs-foot">{btn("Read all reviews", u("testimonial"), "line")}</div>'
        f'</div></section>'
    )

def in_the_media():
    def render_cards(dup=False):
        out = ""
        for item in PRESS:
            tab_attr = ' tabindex="-1"' if dup else ""
            out += (
                f'<article class="press-card">'
                f'<a class="press-cover" href="{e(item["url"])}" target="_blank" rel="noopener noreferrer"{tab_attr}>'
                f'<img src="{P.R}{e(item["cover"])}" alt="{e(item["pub"])} — {e(item["title"])}" decoding="async">'
                f'</a>'
                f'<div class="press-meta">'
                f'<span class="press-pub">{e(item["pub"])}</span>'
                f'<span class="press-date">{e(item["date"])}</span>'
                f'</div>'
                f'<h3 class="press-headline"><a href="{e(item["url"])}" target="_blank" rel="noopener noreferrer"{tab_attr}>{e(item["title"])}</a></h3>'
                f'<p class="press-sum">{e(item["summary"])}</p>'
                f'<a class="press-link" href="{e(item["url"])}" target="_blank" rel="noopener noreferrer"{tab_attr}>Read Feature {ARR_R}</a>'
                f'</article>'
            )
        return out

    outlets = "".join(
        f'<a class="press-outlet" href="{e(href)}" target="_blank" rel="noopener noreferrer" aria-label="{e(name)}">'
        f'<img src="{P.R}{e(logo)}" alt="{e(name)}" style="--logo-h:{e(h)}" decoding="async">'
        f'</a>'
        for name, href, logo, h in PRESS_OUTLETS
    )
    return (
        f'<section class="press-sec" id="press">'
        f'<div class="press-inner">'
        f'<div class="press-head" data-fade>'
        f'<div class="press-head-top">'
        f'<div class="press-head-l">'
        f'<p class="lbl">In the Media</p>'
        f'<h2 class="t-m" data-split>Press &amp; <span class="soft">Editorial Features</span></h2>'
        f'</div>'
        f'<p class="p press-lead">Dispatches from lifestyle magazines, wedding chronicles, and national news profiling life inside The Vijayran Palace.</p>'
        f'</div>'
        f'<div class="press-bar">'
        f'<span class="press-bar-tag">Featured In</span>'
        f'<div class="press-outlets" aria-label="Featured Publications">{outlets}</div>'
        f'</div>'
        f'</div>'
        f'</div>'
        f'<div class="press-stage" aria-label="Press and Editorial Articles">'
        f'<div class="press-track">'
        f'<div class="press-half">{render_cards(False)}</div>'
        f'<div class="press-half" aria-hidden="true">{render_cards(True)}</div>'
        f'</div>'
        f'</div></section>'
    )

def feature(image, label, title, text, cta=None, rev=False, short=False):
    c = cta and btn(cta[0], cta[1], "line lt") or ""
    cls = "feat" + (" rev" if rev else "") + (" short" if short else "")
    return (f'<section class="{cls}"><div class="im">{img(image, title)}</div><div class="tx"><p class="lbl" data-fade>{label}</p>'
            f'<h2 class="h-m" data-split>{title}</h2><p class="p-l" data-split="text">{text}</p>{c}</div></section>')

def stack(title, text, items):
    out = f'<section class="stack"><div class="stack-head"><h2 class="h-m" data-split>{title}</h2><p class="p-l" data-split="text">{text}</p></div>'
    for i, it in enumerate(items):
        facts = "".join(f"<li>{f}</li>" for f in it.get("facts", []))
        acts = "".join(btn(t, h, k) for t, h, k in it.get("acts", []))
        out += (f'<div class="stack-item">{img(it["img"], it["name"])}<div class="stack-panel{" dark" if i % 2 else ""}"><p class="tag">{it.get("tag", it["name"])}</p>'
                f'<h3>{it["name"]}</h3><p class="p-s">{it["text"]}</p>' + (f"<ul>{facts}</ul>" if facts else "<div style='height:1.75rem'></div>") + f'<div class="acts">{acts}</div></div></div>')
    return out + "</section>"

def info(title, text, items, cta=None):
    acc = "".join(f'<div class="acc-i"><button class="acc-q" aria-expanded="false">{q}<span class="pl"></span></button><div class="acc-a"><div class="in"><p>{a}</p></div></div></div>' for q, a in items)
    c = cta or ""
    return f'<section class="info"><div><h2 class="h-m" data-split>{title}</h2><p class="p-l" data-split="text">{text}</p></div><div style="align-self:end;justify-self:end">{c}</div><div class="acc">{acc}</div></section>'

def quote(i=0):
    t, n = REVIEWS[i]
    return (f'<section class="quote">{ORN}<p class="quote-t" data-split>“{t}”</p><p class="sig" data-fade>{n.split()[0]}</p>'
            f'<cite data-fade>{n}<small>Guest of The Vijayran Palace</small></cite></section>')

def ph(label, title_html):
    return f'<section class="ph">{ORN_L}<p class="lbl" data-fade>{label}</p><h1 class="t-xl" data-split>{title_html}</h1></section>'

def room_items(rooms):
    return [{"img": r["card"], "title": r["name"], "meta": r["count"], "text": r["short"], "link_label": "Discover more", "href": u(r["slug"])} for r in rooms]

WEDDING_REELS_DATA = (
    ("reel-1", "kh.weddingstories", "https://www.instagram.com/reel/Dgfh2V0uOlM/"),
    ("reel-2", "hariom_clicks", "https://www.instagram.com/reel/DdLRb7LS5pe/"),
    ("reel-4", "mohnaandcompany_jaipur", "https://www.instagram.com/reel/DZ4zTLvScKG/"),
    ("reel-5", "gala_events_9588872008", "https://www.instagram.com/reel/DbqLieqv_CE/"),
    ("reel-6", "puneetbhojwaniphotography", "https://www.instagram.com/reel/Dak8V_EBm0j/"),
    ("reel-7", "karwaan_weddings", "https://www.instagram.com/reel/DZ-FTIVM08M/"),
)

def wedding_reels_band(standalone=False):
    cards_html = "".join(
        f'<article class="hw-reel-card" data-reel-card>'
        f'<div class="hw-reel-frame">'
        f'<video class="hw-reel-vid" src="{P.R}media/wp-content/uploads/wedding-reels/{fn}.mp4" '
        f'poster="{P.R}media/wp-content/uploads/wedding-reels/{fn}.jpg" '
        f'autoplay muted loop playsinline preload="metadata"></video>'
        f'<span class="hw-reel-audio" aria-hidden="true">'
        f'<svg class="ic-muted" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M11 5L6 9H2v6h4l5 4V5z"/><line x1="23" y1="9" x2="17" y2="15"/><line x1="17" y1="9" x2="23" y2="15"/></svg>'
        f'<svg class="ic-sound" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>'
        f'</span>'
        f'</div>'
        f'<div class="hw-reel-credit-row">'
        f'<a class="hw-reel-credit" href="{ig_url}" target="_blank" rel="noopener noreferrer">@{handle}</a>'
        f'</div>'
        f'</article>'
        for fn, handle, ig_url in WEDDING_REELS_DATA
    )
    inner = (
        f'<div class="hw-reels-band" id="weddingReels" aria-label="Live wedding films from The Vijayran Palace">'
        f'<div class="hw-reels-head">'
        f'<div><p class="lbl">Live Wedding Films</p><h3 class="hw-reels-title">Celebrations in Motion</h3></div>'
        f'<div class="hw-reels-head-r">'
        f'<p class="hw-reels-sub">Real wedding reels filmed across the palace lawns, haveli courtyards, and starlit amphitheatre.</p>'
        f'<div class="hw-reels-arrows">'
        f'<button type="button" class="hw-reels-arr" data-reels-prev aria-label="Previous wedding reels">&#8592;</button>'
        f'<button type="button" class="hw-reels-arr" data-reels-next aria-label="Next wedding reels">&#8594;</button>'
        f'</div></div></div>'
        f'<div class="hw-reels-rail" data-reels-rail>{cards_html}</div>'
        f'</div>'
    )
    return f'<section class="hw-reels-page-sec">{inner}</section>' if standalone else inner

def wedding_home():
    venues = [
        {
            "id": "vmb",
            "name": "Vijayran Mahal Bagh",
            "tag": "1,000–1,500 Guests",
            "setting": "Grand Front Lawn · Open Sky",
            "img": "wedding-drive/mahalbagh-ceremony-night.jpg",
            "desc": "The grand palace front lawn framed by the ancient Aravalli peaks. Designed for majestic royal baraat processions, colossal mandaps, and imperial banquets under the starlit sky.",
            "highlights": ["Capacity for up to 1,500 royal guests", "Regal elephant & horse procession entryway", "Starlit amphitheatre & banquet layout"]
        },
        {
            "id": "rm",
            "name": "Rang Mahal",
            "tag": "400–500 Guests",
            "setting": "Heritage Amphitheatre & Lawns",
            "img": "wedding-drive/sangeet-court-twilight.jpg",
            "desc": "Featuring an illuminated heritage jharokha stage and manicured royal gardens under the starlit sky. Ideal for sangeet spectacles, musical nights, and grand varmala ceremonies.",
            "highlights": ["Inbuilt architectural stone stage", "Acoustically tuned garden setting", "Dedicated cocktail pavilions & gazebos"]
        },
        {
            "id": "rajm",
            "name": "Raj Mahal Grand Banquet",
            "tag": "250–300 Guests",
            "setting": "Palatial Tapestry Hall",
            "img": "wedding-drive/rajmahal-chandelier-dome.jpg",
            "desc": "An opulent indoor banquet hall embellished with authentic Rajasthani tapestries, crystal chandeliers, hand-carved stone arches, and climate-controlled comfort.",
            "highlights": ["Artisanal gold-leafing & authentic mirrors", "Complete climate-controlled luxury", "Seamless foyer for royal receptions"]
        },
        {
            "id": "cbp",
            "name": "Char Bagh & Poolside",
            "tag": "100–250 Guests",
            "setting": "Mughal Fountain Courts & Ambar Taal",
            "img": "wedding-drive/haldi-peacock-portal.jpg",
            "desc": "Char Bagh's geometric fountain courtyards and the turquoise Ambar Taal pool deck. The ultimate intimate backdrop for vibrant Mehendi festivities and sun-drenched Haldi mornings.",
            "highlights": ["Four-quadrant Mughal fountain symmetry", "Turquoise reflection poolside setting", "Authentic Rajasthani shamiana setups"]
        }
    ]

    royal_icos = (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M12 2.5v2.2"/><circle cx="12" cy="2" r="0.9" fill="currentColor" stroke="none"/>'
        '<path d="M5.5 11c0-3.6 2.9-6.2 6.5-6.2s6.5 2.6 6.5 6.2"/><path d="M3.5 11h17"/>'
        '<path d="M7 11v7.5M12 11v7.5M17 11v7.5"/><path d="M4.5 18.5h15M3 21h18"/></svg>',

        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M5 20.5V11c0-2.2 1.5-3.6 3.2-3.8.5-1.8 2.1-3.2 3.8-3.7 1.7.5 3.3 1.9 3.8 3.7 1.7.2 3.2 1.6 3.2 3.8v9.5"/>'
        '<path d="M8.2 20.5v-7.2c0-1.6 1.7-2.9 3.8-3.6 2.1.7 3.8 2 3.8 3.6v7.2"/>'
        '<circle cx="12" cy="6.8" r="0.9" fill="currentColor" stroke="none"/><path d="M3.5 20.5h17"/></svg>',

        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M12 4.2c2.1 2.8 3 5.7 2.2 8.8-.7 1.7-2.2 2.8-2.2 2.8s-1.5-1.1-2.2-2.8C9 9.9 9.9 7 12 4.2z"/>'
        '<path d="M14.4 8.2c2.5.4 4.6 2.1 5.1 4.6-.9 2-3.2 3.1-5.9 3.1"/>'
        '<path d="M9.6 8.2c-2.5.4-4.6 2.1-5.1 4.6.9 2 3.2 3.1 5.9 3.1"/>'
        '<path d="M6.5 18.8c3.4-1 7.6-1 11 0"/><circle cx="12" cy="10.2" r="1" fill="currentColor" stroke="none"/></svg>',
    )

    tabs_html = ""
    for idx, v in enumerate(venues):
        active_cls = " is-active" if idx == 0 else ""
        tabs_html += (f'<button class="hw-tab{active_cls}" role="tab" data-index="{idx}" aria-selected="{"true" if idx==0 else "false"}" '
                      f'data-venue-id="{v["id"]}" data-num="0{idx+1}" data-img="{P.R}media/wp-content/uploads/{v["img"]}" '
                      f'data-title="{v["name"]}" data-tag="{v["tag"]}" data-setting="{v["setting"]}" data-desc="{v["desc"]}" '
                      f'data-hl1="{v["highlights"][0]}" data-hl2="{v["highlights"][1]}" data-hl3="{v["highlights"][2]}">'
                      f'<span class="hw-tab-name">{v["name"]}</span>'
                      f'<span class="hw-tab-cap">{v["tag"]}</span>'
                      f'<span class="hw-tab-progress"><i class="hw-progress-bar"></i></span>'
                      f'</button>')

    v0 = venues[0]
    return f"""<section class="home-wedding" id="weddings">
  <div class="hw-inner">
    <div class="hw-header" data-fade>
      <div class="hw-header-l">
        <p class="lbl">Destination Weddings</p>
        <h2 class="hw-title" data-split>Weddings at the Palace</h2>
      </div>
      <p class="hw-lead" data-split="text">Seven palatial settings framed by heritage architecture and the quiet Aravalli hills.</p>
    </div>

    <div class="hw-nav-tabs" role="tablist" aria-label="Palace Wedding Venues" data-fade>
      {tabs_html}
    </div>

    <div class="hw-stage" id="hwStage" data-fade>
      <div class="hw-stage-media">
        <div class="hw-arch-frame fr">
          <img id="hwMainImg" class="hw-main-img" src="{P.R}media/wp-content/uploads/{v0['img']}" alt="{v0['name']}">
        </div>
      </div>

      <div class="hw-stage-info">
        <div class="hw-venue-meta">
          <span class="hw-venue-setting" id="hwBadgeSetting">{v0['setting']}</span>
          <span class="hw-venue-sep">&middot;</span>
          <span class="hw-venue-cap" id="hwBadgeTag">{v0['tag']}</span>
        </div>
        <h3 class="hw-stage-title" id="hwCardTitle">{v0['name']}</h3>
        <p class="hw-stage-desc" id="hwCardDesc">{v0['desc']}</p>

        <div class="hw-features" id="hwFeatures">
          <div class="hw-feat-item"><span class="hw-royal-ico">{royal_icos[0]}</span> <span id="hwHl1">{v0['highlights'][0]}</span></div>
          <div class="hw-feat-item"><span class="hw-royal-ico">{royal_icos[1]}</span> <span id="hwHl2">{v0['highlights'][1]}</span></div>
          <div class="hw-feat-item"><span class="hw-royal-ico">{royal_icos[2]}</span> <span id="hwHl3">{v0['highlights'][2]}</span></div>
        </div>

        <div class="hw-actions">
          <a class="btn btn-dark" href="{u('best-destination-wedding-venues-in-jaipur')}#enquire">Plan Your Celebration</a>
          <a class="btn btn-line" href="{u('best-destination-wedding-venues-in-jaipur')}">Explore All 7 Venues</a>
        </div>
      </div>
    </div>
  </div>
  <div class="hw-collage-band" aria-label="Wedding celebrations visual collage">
    <div class="hw-collage-hdr">
      <p class="lbl">Moments captured at the palace</p>
      <p class="hw-collage-sub">Royal mandaps, sunlit Haldi mornings, moonlit Sangeet nights &amp; intimate courtyard portraits</p>
    </div>
    {"".join(
        f'<div class="hw-collage-row" data-collage-row="{ri}">'
        f'<div class="hw-collage-track {"is-fwd" if ri == 0 else "is-rev"}">'
        + "".join(
            '<div class="hw-collage-half"' + (' aria-hidden="true"' if dup else '') + '>'
            + "".join(
                f'<button type="button" class="hw-ctile" '
                f'{"data-collage-tile " if not dup else ""}data-lbl="{e(lbl)}" data-cap="{e(cap)}" '
                f'data-src="{P.R}media/wp-content/uploads/{p}" aria-label="{e(cap)}">'
                f'<img src="{P.R}media/wp-content/uploads/{p}" alt="{e(cap)}" decoding="async">'
                f'<span class="hw-ctile-cap"><span class="hw-ctile-tag">{e(lbl)}</span><span class="hw-ctile-tx">{e(cap)}</span></span>'
                f'</button>'
                for ti, (_, lbl, p, cap) in enumerate(chunk)
            )
            + '</div>'
            for dup in (False, True)
        )
        + '</div></div>'
        for ri, chunk in enumerate((WEDDING_GALLERY[:12], WEDDING_GALLERY[12:24]))
    )}
  </div>
  {wedding_reels_band(standalone=False)}
</section>"""

KOS_MINAR_SVG = (
    '<svg class="ms-kos-ico" viewBox="0 0 36 52" fill="none" aria-hidden="true">'
    '<path d="M18 3c-4.5 2.5-7 6.2-7 10.2h14C25 9.2 22.5 5.5 18 3z" fill="rgba(184,142,61,0.22)" stroke="#8D1711" stroke-width="1.2"/>'
    '<line x1="18" y1="0.5" x2="18" y2="3.5" stroke="#8D1711" stroke-width="1.2"/>'
    '<path d="M9 13.2h18M11.5 13.2L9.5 44h17l-2-30.8" stroke="#7A4B1E" stroke-width="1.25" fill="rgba(215,180,106,0.16)"/>'
    '<path d="M14.5 24c0-2.2 1.6-3.8 3.5-4.6 1.9.8 3.5 2.4 3.5 4.6v7h-7v-7z" stroke="#8D1711" stroke-width="1.1"/>'
    '<path d="M6 44h24M4 47.5h28" stroke="#7A4B1E" stroke-width="1.3" stroke-linecap="round"/>'
    '</svg>'
)

SURYA_SEAL_SVG = (
    '<svg class="ms-surya-svg" viewBox="0 0 120 120" fill="none" aria-hidden="true">'
    '<circle cx="60" cy="60" r="54" stroke="#8D1711" stroke-width="1.2" stroke-dasharray="3 3"/>'
    '<circle cx="60" cy="60" r="47" stroke="#9C7832" stroke-width="1.4"/>'
    '<path d="M60 6l4 11 9-8-2 11 11-4-6 10 12 1-9 7 10 6-11 3 7 9-11-1 3 11-10-5-2 11-7-9-6 10-3-11-9 7 1-12-10 4 5-10-11 0 9-7-10-6 11-3-7-9 11 1-3-11 10 5 2-11 7 9 6-10 3 11 9-7-1 12 10-4-5 10 11 0-9 7z" fill="rgba(215,180,106,0.22)" stroke="#9C7832" stroke-width="0.9"/>'
    '<circle cx="60" cy="60" r="21" fill="#F3E9D4" stroke="#8D1711" stroke-width="1.4"/>'
    '<circle cx="53.5" cy="56" r="1.6" fill="#8D1711"/><circle cx="66.5" cy="56" r="1.6" fill="#8D1711"/>'
    '<path d="M49 53c2.5-2.2 6-2.2 8.5 0M62.5 53c2.5-2.2 6-2.2 8.5 0" stroke="#7A4B1E" stroke-width="1.2" stroke-linecap="round"/>'
    '<path d="M60 55v7.5M54 66c3.5 2.4 8.5 2.4 12 0" stroke="#8D1711" stroke-width="1.3" stroke-linecap="round"/>'
    '</svg>'
)

SCROLL_TRAIL_SVG = (
    '<svg class="ms-trail-svg" viewBox="0 0 600 150" fill="none" preserveAspectRatio="none" aria-hidden="true">'
    '<path d="{d}" stroke="rgba(141,23,17,0.24)" stroke-width="1.4" stroke-dasharray="5 7"/>'
    '<path class="ms-trail-draw" d="{d}" stroke="#8D1711" stroke-width="1.8" stroke-linecap="round"/>'
    '</svg>'
)

def ms_trail(verse, note, flip=False):
    d = "M 430 4 C 430 72, 170 78, 170 146" if flip else "M 170 4 C 170 72, 430 78, 430 146"
    return f"""<div class="ms-trail">
  {SCROLL_TRAIL_SVG.format(d=d)}
  <div class="ms-trail-verse">
    <span class="ms-trail-note">{note}</span>
    <p class="ms-verse-words" data-ms-words>{verse}</p>
  </div>
</div>"""

def royal_stroll_section():
    kos_milestones = [
        ("12 km", "4 Kos South", "Amber Fort (Amer)", "Inspires our Gajdwar elephant portal, Suraj Pol forecourt symmetry & vaulted durbar halls"),
        ("15 km", "5 Kos South", "Jal Mahal · Man Sagar Lake", "Inspires Ambar Taal's pillared marble baradari arches & serene turquoise reflections"),
        ("15 km", "5 Kos · Aravalli Crest", "Nahargarh & Jaigarh Forts", "Inspire our Aravalli rooftop parapets, octagonal burj towers & walled hilltop privacy"),
        ("16 km", "5.5 Kos South", "Gaitore Royal Cenotaphs", "Inspires the ribbed yellow-sandstone chhatri cupolas & projecting chhajja eaves"),
        ("19 km", "6.5 Kos South", "Hawa Mahal · Pink City", "Inspires the hand-carved jaali lattices & cantilevered jharokhas of our upper suites"),
        ("19 km", "6.5 Kos South", "City Palace & Pitam Niwas", "Inspires Haveli Chowk, the four-quartered Char Bagh fountains & floral aaraish frescoes"),
        ("22 km", "7.5 Kos South", "Birla Marble Mandir", "White Makrana marble artistry reflected in our lotus fountains & cool carved steps"),
        ("30 km", "10 Royal Kos South", "Jaipur Airport · Sanganer", "Direct highway arrival bringing guests from Sanganer to Kukas along NH-8"),
        ("0 km", "The Living Synthesis", "The Vijayran Palace · Kukas", "Every classic Jaipur motif woven into 35 private-pool villas & haveli suites"),
    ]

    kos_html = "".join(
        f'<div class="ms-kos-item{" is-sanctuary" if km == "0 km" else ""}" data-ms-kos>'
        f'{KOS_MINAR_SVG}'
        f'<div class="ms-kos-body">'
        f'<div class="ms-kos-dist"><b>{km}</b><span>{kos}</span></div>'
        f'<h4>{place}</h4>'
        f'<p>{desc}</p>'
        f'</div></div>'
        for km, kos, place, desc in kos_milestones
    )

    chapters = [
        {
            "khand": "Architectural Pillar I &middot; Inspired by Amber’s Ganesh Pol &amp; Gaitore",
            "title": "Gajdwar Portal, Octagonal Burj Towers <span class=\"soft\">&amp;</span> Ribbed Chhatris",
            "rubric": "From Amer's royal fortress gates and Gaitore cenotaphs to our yellow-sandstone forecourt",
            "painting": f"{P.R}assets/img/scroll/02-gajdwar-arrival.webp",
            "paint_alt": "Watercolor architectural painting of The Vijayran Palace front facade, Gajdwar entrance porch, ribbed chhatris & lotus forecourt",
            "p1": (
                "Stand before Gajdwar and you immediately recognise the regal silhouette of <em>Amber Fort’s</em> Suraj Pol and Ganesh Pol twelve kilometres south. "
                "Built in hand-dressed Khatu and Dholpur yellow sandstone by hereditary Rajasthani silavats, our monumental arrival gate rises with a soaring cusped mehrab arch and upper <em>naqqarkhana</em> gallery where nagada kettle-drums announce guests beneath a shower of rose petals."
            ),
            "p2": (
                "Flanking the symmetric palace facade beyond the gate, twin octagonal corner bastions rise into fluted <em>chhatri</em> cupolas—echoing the carved royal cenotaphs of <em>Gaitore</em> (16 km south)—while deep projecting <em>chhajja</em> stone eaves shade the lime-plastered arcades above an axial Mughal lotus channel."
            ),
            "callouts": [
                ("Historic Blueprint", "<em>Amber Fort (12 km)</em> monumental elephant gates &amp; <em>Gaitore (16 km)</em> fluted chhatris"),
                ("Living Craft", "Hand-dressed Khatu sandstone blocks, cusped mehrab arches &amp; axial lotus parterre"),
                ("On the Estate", "Frames the welcoming forecourt leading into all 35 villas, suites &amp; courtyards"),
            ],
            "peep_img": "2021/06/g4.jpg",
            "peep_cap": "Gajdwar's sculpted sandstone arrival facade at Kukas today",
            "trail_after": (
                "Just as Jaipur's builders moved from fortress gateways into secluded climate-cooled courts, step inward beneath our scalloped arches to discover how Hawa Mahal and City Palace live on inside every courtyard.",
                "From Fortress Gateway · To Cool Courtyard Architecture",
            ),
            "reverse": False,
        },
        {
            "khand": "Architectural Pillar II &middot; Inspired by Hawa Mahal &amp; City Palace Chowks",
            "title": "Char Bagh Fountains, Haveli Chowk <span class=\"soft\">&amp;</span> Pierced Jharokha Galleries",
            "rubric": "Passive desert cooling, wind-catching jaali lacework &amp; four-quartered royal gardens",
            "painting": f"{P.R}assets/img/scroll/03-charbagh-haveli.webp",
            "paint_alt": "Watercolor architectural painting of Haveli Chowk courtyard columns, scalloped arches, marble courtyard floor & pierced jharokha galleries",
            "p1": (
                "Crossing into the heart of The Vijayran Palace reveals an architecture sculpted around climate and serenity—drawing directly from the nested courtyards of <em>City Palace</em> (19 km south) and the 953 wind-catching <em>jharokhas</em> of iconic <em>Hawa Mahal</em>. "
                "Four-quartered <em>Char Bagh</em> parterres and open <em>Haveli Chowk</em> plazas orient every breeze around a murmuring white-marble lotus fountain."
            ),
            "p2": (
                "Overhead, cantilevered sandstone <em>jharokhas</em> and pierced geometric <em>jaali</em> lattices soften fierce desert glare into cool lacework—creating natural cross-ventilation through our 1,345 sq ft Courtyard Haveli Suites, 800 sq ft Balcony Suites, 600 sq ft Jharoka Suites and 450 sq ft Haveli Rooms while giving couples and wedding guests timelessly framed portraits."
            ),
            "callouts": [
                ("Historic Blueprint", "<em>Hawa Mahal (19 km)</em> pierced jaali wind-screens &amp; <em>City Palace (19 km)</em> chowks"),
                ("Living Craft", "Four-quartered Char Bagh fountain square, blooming frangipani &amp; peacock parapets"),
                ("On the Estate", "Hosts intimate 100–250 guest Mehendi &amp; Haldi courts plus private suite aangans"),
            ],
            "peep_img": "2021/06/haveli-chowk-drive.jpg",
            "peep_cap": "Hand-carved jharokhas &amp; scalloped colonnades in Haveli Chowk",
            "trail_after": (
                "Beyond the sky-lit aangans lie the formal reception chambers—where Jaipur's traditions of hand-painted botanical frescoes and royal courtly patronage come alive.",
                "From Carved Stone Lace · To Painted Durbar Vaults",
            ),
            "reverse": True,
        },
        {
            "khand": "Architectural Pillar III &middot; Inspired by Amer’s Diwan-i-Khas &amp; Court Patronage",
            "title": "Raj Mahal Durbar Frescoes, Swarn Mahal <span class=\"soft\">&amp;</span> Rang Mahal Stage",
            "rubric": "Aaraish lime plaster, floral fresco vaults &amp; heritage amphitheatres under lantern light",
            "painting": f"{P.R}assets/img/scroll/04-durbar-rangmahal.webp",
            "paint_alt": "Watercolor architectural painting of Raj Mahal Durbar Banquet Hall's hand-painted floral ceiling vault, chandeliers & arched doors",
            "p1": (
                "Stepping inside <em>Raj Mahal</em> and <em>Swarn Mahal</em> recalls the glittering reception chambers and mirror-lit vaults of Amer’s <em>Diwan-i-Khas</em> and City Palace’s painted arches. "
                "Hand-painted floral borders, rich Rajputana tapestries and cusped plaster vaults warm our grand banquet hall for 250–300 guests alongside Swarn Mahal, where royal Mewari and Awadhi recipes meet organic herbs from our own kitchen gardens."
            ),
            "p2": (
                "Outward through eastern stone colonnades rises <em>Rang Mahal</em>—an open-air sandstone heritage amphitheatre for 400–500 guests inspired by the royal <em>Gunijankhana</em> guild of Jaipur musicians and dancers. "
                "Quiet wings nearby shelter 60-minute Ayurvedic rituals at the Rang Mahal Spa by day, while brass diyas awaken after sunset for bowed Ravanahatha ballads, Kalbeliya and Ghoomar."
            ),
            "callouts": [
                ("Historic Blueprint", "Amer’s <em>Diwan-i-Khas</em> vaulted fresco halls &amp; royal <em>Gunijankhana</em> court stages"),
                ("Living Craft", "Mineral-pigment floral arches, chandeliers, tapestry walls &amp; tiered sandstone stage"),
                ("On the Estate", "Raj Mahal (300 guests), Rang Mahal (500 guests), Swarn Mahal &amp; Rang Mahal Spa"),
            ],
            "peep_img": "2021/05/dining-01.jpg",
            "peep_cap": "Painted floral vaults, tapestries &amp; chandeliers inside Swarn Mahal &amp; Raj Mahal",
            "trail_after": (
                "Turning from painted durbar walls toward the open Aravalli ridge reveals how Jaipur's lakeside pleasure pavilions and hilltop zenana retreats shaped our waters and private pool villas.",
                "From Painted Halls · To Lakeside Baradaris &amp; Hill Parapets",
            ),
            "reverse": False,
        },
        {
            "khand": "Architectural Pillar IV &middot; Inspired by Jal Mahal &amp; Nahargarh Hilltop Retreats",
            "title": "Ambar Taal Water Pavilion, Private Pool Villas <span class=\"soft\">&amp;</span> Mahal Bagh",
            "rubric": "Man Sagar baradari reflections, secluded hilltop estates &amp; starlit celebratory lawns",
            "painting": f"{P.R}assets/img/scroll/05-ambartaal-mahalbagh.webp",
            "paint_alt": "Watercolor architectural painting of Ambar Taal infinity pool mirroring the yellow sandstone palace colonnade, domed pavilion & Aravalli foothills",
            "p1": (
                "Along the valley rim, pillared white-marble <em>baradari</em> pavilions frame <em>Ambar Taal</em>—our signature infinity pool sculpted after the floating sandstone grace of <em>Jal Mahal</em> on Man Sagar Lake (15 km south). "
                "Above and beside it, five walled <em>Presidential Villas</em> with private plunge pools and elevated <em>Terrace Haveli Suites</em> translate the secluded hilltop quarters of <em>Nahargarh Fort</em> into serene sanctuaries overlooking unbroken Aravalli crags."
            ),
            "p2": (
                "Stretching across the palace threshold lies the grand emerald amphitheatre of <em>Vijayran Mahal Bagh</em>—conceived for royal celebrations of 1,000 to 1,500 guests beside our Marwari equestrian stables. "
                "As twilight settles behind Kukas, hundreds of golden lamps trace every dome, arch and carved parapet along the facade, completing a living tribute to Jaipur's golden architectural age."
            ),
            "callouts": [
                ("Historic Blueprint", "<em>Jal Mahal (15 km)</em> floating baradaris &amp; <em>Nahargarh (15 km)</em> ridge-top private suites"),
                ("Living Craft", "Marble pool pavilions, walled garden plunges &amp; sweeping illuminated parade lawns"),
                ("On the Estate", "5 Private-Pool Presidential Villas, Ambar Taal, Stables &amp; 1,500-guest Mahal Bagh"),
            ],
            "peep_img": "2021/06/ambertallpool-img.jpg",
            "peep_cap": "Ambar Taal mirroring the Aravalli sky at The Vijayran Palace",
            "trail_after": None,
            "reverse": True,
        },
    ]

    chapters_html = ""
    for ch in chapters:
        rev_cls = " is-reverse" if ch["reverse"] else ""
        calls_html = "".join(
            f'<div class="ms-callout"><b>{k}</b><span>{v}</span></div>'
            for k, v in ch["callouts"]
        )
        chapters_html += f"""
      <section class="ms-chapter{rev_cls}" data-ms-chapter>
        <header class="ms-ch-head">
          <p class="ms-khand">{ch["khand"]}</p>
          <h2 class="ms-ch-title">{ch["title"]}</h2>
          <p class="ms-ch-rubric">{ch["rubric"]}</p>
        </header>

        <figure class="ms-fresco" data-ms-fresco>
          <img class="ms-fresco-img" src="{ch["painting"]}" alt="{e(ch["paint_alt"])}" decoding="async">
        </figure>

        <div class="ms-story-grid">
          <div class="ms-story-prose">
            <p class="ms-dropcap">{ch["p1"]}</p>
            <p>{ch["p2"]}</p>
            <div class="ms-callouts">{calls_html}</div>
          </div>
          <aside class="ms-peep-card" data-ms-peep>
            <div class="ms-peep-arch">
              {img(ch["peep_img"], ch["peep_cap"], cls="ms-peep-img")}
            </div>
            <p class="ms-peep-cap">{ch["peep_cap"]}</p>
          </aside>
        </div>
      </section>"""

        if ch["trail_after"]:
            t_v, t_n = ch["trail_after"]
            chapters_html += ms_trail(t_v, t_n, flip=not ch["reverse"])

    return f"""<div class="ms-stage">
  <div class="maharaja-scroll" id="maharaja-scroll">
    <div class="ms-roller ms-roller-top" aria-hidden="true">
      <span class="ms-finial ms-finial-l"></span>
      <span class="ms-rod"></span>
      <span class="ms-finial ms-finial-r"></span>
    </div>

    <div class="ms-parchment">
      <div class="ms-hashiya ms-hashiya-l" aria-hidden="true"></div>
      <div class="ms-hashiya ms-hashiya-r" aria-hidden="true"></div>

      <div class="ms-inner">
        <!-- HERITAGE ARCHITECTURAL SCROLL HEADER -->
        <header class="ms-header">
          <div class="ms-seal-top">{SURYA_SEAL_SVG}</div>
          <h1 class="ms-main-title">Born of <span class="soft">Old Jaipur’s</span> Timeless Architecture</h1>
          <div class="ms-orn-crimson">{ORN}</div>
          <p class="ms-preamble">
            Every archway, carved balcony, frescoed banquet hall and water pavilion at <strong>The Vijayran Palace</strong> is an architectural love letter to historic Jaipur. Just as the royal master-builders (<em>silavats</em>) and court painters (<em>chiteras</em>) of Amber and the Pink City shaped stone, shade and reflection across the Aravallis, unroll this painted chronicle to discover how the great forts and palaces within a short drive of Kukas directly inspired every corner of our estate.
          </p>
        </header>

        <!-- ARCHITECTURAL LINEAGE & FORT DISTANCES FROM THE PALACE -->
        <section class="ms-chapter ms-route-chapter" data-ms-chapter>
          <header class="ms-ch-head">
            <p class="ms-khand">Architectural Lineage &middot; Our Ancestral Inspirations Across Jaipur</p>
            <h2 class="ms-ch-title">How <span class="soft">Amber, Jal Mahal &amp; Hawa Mahal</span> Live Inside Vijayran</h2>
            <p class="ms-ch-rubric">Each historic Jaipur landmark—how close it stands to Kukas, and which motif it lent to our palace</p>
          </header>

          <figure class="ms-fresco ms-fresco-hero" data-ms-fresco>
            <img class="ms-fresco-img" src="{P.R}assets/img/scroll/01-pinkcity-amer.webp" alt="Hand-painted architectural watercolor panorama of The Vijayran Palace estate nestled in the Aravalli hills of Kukas, Jaipur" decoding="async">
          </figure>

          <div class="ms-cartography-row">
            <div class="ms-map-vignette" data-ms-peep>
              <img src="{P.R}assets/img/map-jaipur-watercolor.webp" alt="Hand-painted watercolour heritage map showing distances from The Vijayran Palace at Kukas to Amber Fort, Jal Mahal, Hawa Mahal and Jaipur Airport" loading="lazy" decoding="async">
            </div>
            <div class="ms-route-story">
              <p class="ms-dropcap">
                Cradled in Kukas just twelve kilometres north of <em>Amber Fort</em>, The Vijayran Palace stands at the northern threshold of one of India’s richest architectural corridors. Rather than imitating a fortress by ornament alone, our estate translates centuries-old structural wisdom—the thick thermal sandstone of <em>Amer</em>, the wind-cooling <em>jaali</em> screens of <em>Hawa Mahal</em> (19 km), the four-quartered courts of <em>City Palace</em>, and the tranquil lake <em>baradaris</em> of <em>Jal Mahal</em> (15 km)—into a serene 21st-century sanctuary.
              </p>
              <p>
                Below, trace each ancestral monument surrounding Kukas—the exact distance from our gates and the enduring Rajputana architectural motif it inspired across our courtyards, suites, halls and pools.
              </p>
            </div>
          </div>

          <div class="ms-kos-band">
            <p class="ms-kos-heading"><span>Architectural Lineage &middot; Distances from Historic Monuments to The Vijayran Palace</span></p>
            <div class="ms-kos-grid">
              {kos_html}
            </div>
          </div>
        </section>

        {ms_trail("Walk our estate chamber by chamber to see how each classical Jaipur motif—from Amer's elephant gates to Jal Mahal's water pavilions—takes living form inside The Vijayran Palace.", "Tracing Historic Blueprints Inside Every Courtyard", flip=False)}

        <!-- FOUR ARCHITECTURAL PILLARS OF THE PALACE -->
        {chapters_html}

        <!-- SHAHI MOHAR COLOPHON -->
        <footer class="ms-colophon" data-fade>
          <div class="ms-mohar">
            <img src="{P.R}assets/img/crest.png" alt="Royal Quest Resorts Crest" width="84" height="86">
            <span>The Vijayran Palace &middot; Kukas, Jaipur</span>
          </div>
          <p class="ms-colophon-script" aria-hidden="true">Padharo Mhare Des</p>
          <h2 class="ms-colophon-title">Experience <span class="soft">Living Jaipur Heritage.</span></h2>
          <p class="ms-colophon-text">
            Thirty-five sunlit haveli suites and private-pool villas crafted in the architectural spirit of old Jaipur—resting in quiet Aravalli solitude just twelve kilometres north of Amber Fort.
          </p>
          <div class="ms-colophon-acts">
            {btn("Reserve Your Royal Stay", BOOK, "gold")}
            {btn("Explore 35 Suites & Villas", u("accommodation"), "dark")}
            {btn("Plan a Palace Wedding", u("best-destination-wedding-venues-in-jaipur"), "line")}
          </div>
        </footer>
      </div>
    </div>

    <div class="ms-roller ms-roller-bot" aria-hidden="true">
      <span class="ms-finial ms-finial-l"></span>
      <span class="ms-rod"></span>
      <span class="ms-finial ms-finial-r"></span>
    </div>
  </div>
</div>"""

HOTEL_LD = {"@context":"https://schema.org","@type":"Resort","name":"The Vijayran Palace by Royal Quest Resorts","url":SITE,"telephone":PHONE_ROOMS,"email":EMAIL,
 "address":{"@type":"PostalAddress","streetAddress":"NH-8, Kukas, Village Kacherawala","addressLocality":"Jaipur","addressRegion":"Rajasthan","postalCode":"302028","addressCountry":"IN"},
 "checkinTime":"14:00","checkoutTime":"11:00","aggregateRating":{"@type":"AggregateRating","ratingValue":"4.5","reviewCount":"284","bestRating":"5"},"sameAs":[h for _, h in SOCIAL]}

STORY_IMGS = ["2021/06/Main-Gate.jpg","2021/06/g3.jpg","2021/06/g9.jpg","2021/06/g6.jpg","2021/05/wedding01.jpg"]

# ---------------------------------------------------------------- pages
def build():
    pass  # assets/ and media/ live at the repo root and are served as-is

    # HOME — same section order as thesujanlife.com
    P.R = ""
    exp_items = [{"img": p, "title": t, "text": d} for t, p, d in EXPERIENCES]
    body = (hero("assets/video/hero-poster.jpg", "Where dreams come true, and once-in-a-lifetime <em>memories</em> are born.", video="assets/video/hero.mp4")
      + intro('A palace for the <span class="soft">romantic,</span> the celebrant, and those in search of <span class="soft">stillness.</span>',
              "<p>Soaring yellow-sandstone chhatris, hand-carved jharokha balconies and tranquil Mughal courtyards, twelve kilometres north of Amber Fort and a world away from the city.</p>")
      + stays_rail('Ways to live <span class="soft">like royalty</span>', "Six kinds of residence, from private-pool villas to a suite framed by a hand-carved jharoka.",
                   room_items(ROOMS))
      + cert(["wedding-drive/courtyard-floral-canopy.jpg", "zip-stays/pv-master-bed.jpg", "zip-stays/jharokha-palace-facade.jpg", "wedding-drive/mahalbagh-mandap-night.jpg", "zip-stays/pv-dine-pool.jpg"], "Tripadvisor · 4.5 of 5", f"“{REVIEWS[1][0]}”")
      + story('A heritage palace <span class="soft">woven into</span> the Aravalli hills',
              "Old-world Jaipur craftsmanship paired with private-pool sanctuary and unhurried Aravalli hospitality.",
              btn("Discover our story", u("about-us-luxury-resort-of-jaipur"), "dark") + btn("Royal Palace Stroll", u("royal-heritage-stroll"), "line"), STORY_IMGS)
      + day_clock_section()
      + wedding_home()
      + itinerary('Discover the <span class="soft">royal heritage</span> of Jaipur from our doorstep.',
                  "Amber Fort is about 12 km away and the walled Pink City around 19 km. Hawa Mahal, City Palace, Jal Mahal and the cenotaphs of Gaitore are all within easy reach, with fairytale palaces, colourful temples and splendid havelis to explore before returning to the calm of the palace.",
                  btn("Explore", u("top-holiday-resort-in-jaipur-for-family"), "line"))
      + guest_voices()
      + in_the_media())
    page("index.html", "The Vijayran Palace | 5 Star Luxury Heritage Resort in Jaipur",
         "The Vijayran Palace by Royal Quest Resorts: a royal heritage resort in Jaipur, Rajasthan, with private pool villas, haveli suites and destination weddings.", body, schema=HOTEL_LD)

    # OUR STAYS — stacking full-screen cards (Sujan "Tents & tented suites")
    P.R = "../"
    st_items = [{"img": r["hero"], "name": r["name"], "tag": r["count"], "text": r["body"][0], "facts": r["facts"][:6],
                 "acts": [("Discover", u(r["slug"]), "line"), ("Book", BOOK, "gold")]} for r in ROOMS]
    body = (hero("2021/05/img01.jpg", "Our Stays", "Villas, haveli suites & rooms")
      + intro("Thirty-five ways to live like royalty, each with its own courtyard, terrace, jharoka or private pool.",
              "<p>From the Presidential Villas with their secluded plunge pools and walled gardens to haveli suites framed by hand-carved sandstone jharokas, every residence pairs fine Rajasthani tapestry and period artistry with generous sunlit proportions.</p>"
              "<p>Thoughtfully arranged across quiet courtyards and mountain-facing terraces, each stay includes round-the-clock palace service and unhurried access to Ambar Taal, Swarn Mahal dining and curated Aravalli experiences.</p>", tpl=True, kicker="ROYAL ACCOMMODATION &middot; 35 SUITES &amp; VILLAS")
      + stack("Villas, suites & rooms", "Six categories across the palace, each designed around the needs of our guests, for every kind of traveller from those seeking the ultimate indulgence to those on a lighter budget.", st_items)
      + info("Palace Information", "Everything you need to plan your stay, from directions and check-in times to what to pack and the best time to visit.", INFO, btn("Read all FAQs", u("faq"), "line"))
      + quote(0) + gallery(GALLERY[:8], GALLERY_ALT[:8]))
    page("accommodation/index.html", "Rooms, Suites & Private Pool Villas | The Vijayran Palace Jaipur",
         "All stays at The Vijayran Palace: Presidential Villas with private pools, Terrace, Courtyard, Balcony and Jharoka Haveli Suites, and Haveli Rooms.", body)

    # ROOM PAGES — Sujan camp template
    for r in ROOMS:
        P.R = "../"
        others = [x for x in ROOMS if x is not r]
        body = (hero(r["hero"], r["name"], r["count"])
          + intro(r["lead"], "".join(f"<p>{p}</p>" for p in r["body"]), tpl=True)
          + feature(r["panel"], r["short"], r["name"], r["body"][1], ("Check availability", BOOK))
          + stack("In the suite" if "Suite" in r["name"] else "In the room" if "Room" in r["name"] else "In the villa",
                  f'{r["count"]}. Every stay includes round-the-clock service and access to the palace pool, gardens, dining and activities.',
                  [{"img": r["gallery"][0], "name": r["name"], "tag": r["count"], "text": r["body"][0], "facts": r["facts"],
                    "acts": [("Book now", BOOK, "gold"), ("Call " + PHONE_ROOMS, f"tel:{TEL_ROOMS}", "line")]}])
          + room_gallery(r)
          + experiences("Experiences", "Every stay at The Vijayran Palace is an invitation to explore Rajasthan's culture, its hills and its wildlife, or simply to slow down.",
                        [{"img": p, "title": t, "text": d} for t, p, d in EXPERIENCES])
          + feature("activities/folk-kalbelia.jpg", "Every evening", "Rajasthani folk music under the stars",
                    "The land of the Ravanahatha, Kalbeliya and Ghoomar. The palace comes alive with an evening of dance, music and festivity, filled with traditional Rajasthani folk songs.", rev=True, short=True)
          + info("Palace Information", "Everything you need to prepare for your stay, from directions to what to pack and the best time to visit.", INFO, btn("Read all FAQs", u("faq"), "line"))
          + quote(0)
          + collection("Our Stays", "Discover the other villas, suites and rooms of The Vijayran Palace.", btn("All stays", u("accommodation"), "line"), room_items(others), split=True))
        page(f'{r["slug"]}/index.html', r["seo"], r["desc"], body,
             schema={"@context":"https://schema.org","@type":"HotelRoom","name":r["name"],"description":r["desc"],"containedInPlace":{"@type":"Resort","name":"The Vijayran Palace"}})

    # ABOUT
    P.R = "../"
    body = (hero("2021/06/Main-Gate.jpg", "Our Story", "The Vijayran Palace by Royal Quest Resorts")
      + intro('An escape from the <span class="soft">busy world,</span> in the lap of <span class="soft">nature.</span>',
              "<p>Have you ever wondered what an escape from your demanding life would feel like, in the lap of nature, with luxurious service and a peaceful environment? At Vijayran, the dream of a relaxed holiday where you are king comes true.</p>"
              "<p>Set amidst emerald Aravalli peaks and quiet stone-paved courtyards at Kukas, our heritage estate brings together centuries-old Rajputana architecture, organic garden gastronomy and heartfelt, unhurried hospitality.</p>")
      + cert("2021/06/g8.jpg", "Royal Quest Resorts", "“Rich heritage, natural beauty and a refreshing ambience, combined with remarkable service.”")
      + story('Old-world vibes <span class="soft">meet</span> the new age',
              "Royal Quest Resorts developed The Vijayran Palace around a unique idea: an experience laden with luxury, world-class service and an atmosphere of solitude. Away from the worldly chaos, lose yourself in a fortress of solitude and magnificence. We await all our guests with open arms and excellent hospitality, because you deserve it.",
              btn("Explore our stays", u("accommodation"), "dark") + btn("Take the Palace Stroll", u("royal-heritage-stroll"), "line"), ["2021/06/g2.jpg","2021/06/g4.jpg","2021/06/g11.jpg","2021/06/g5.jpg","2021/05/view.jpg"])
      + feature("2021/05/wedding01.jpg", "For every traveller", "Suites for every kind of stay",
                "Vijayran strikes a delicate balance between culture, tradition and modern luxury. Our luxury suites, honeymoon suites, junior suites and double rooms suit every budget, from those seeking the ultimate indulgence to those travelling light.",
                ("Plan a wedding", u("best-destination-wedding-venues-in-jaipur")))
      + quote(2))
    page("about-us-luxury-resort-of-jaipur/index.html", "About The Vijayran Palace | Luxury Heritage Resort in Jaipur",
         "One of Jaipur's most luxurious heritage resorts, with palace architecture, luxury accommodation, huge lawns, banquet venues and restaurants.", body)

    # ROYAL HERITAGE STROLL (/royal-heritage-stroll/)
    P.R = "../"
    stroll_body = (royal_stroll_section()
      + collection("Step Inside Our Residences", "Thirty-five private-pool villas, terrace suites and haveli rooms await along the palace courtyards you have just walked.",
                   btn("Explore all stays", u("accommodation")), room_items(ROOMS), kicker="CONTINUE YOUR JOURNEY &middot; 35 SUITES &amp; VILLAS"))
    page("royal-heritage-stroll/index.html", "Architectural Heritage Stroll | Inspired by Old Jaipur | The Vijayran Palace",
         "Explore how The Vijayran Palace in Kukas takes architectural inspiration from Amber Fort, Jal Mahal, Hawa Mahal, City Palace, Gaitore and Nahargarh—plus distances and a full property tour.", stroll_body, light=True)

    # WEDDINGS
    venue_items = [{"img": "wedding-drive/dusk-mandap-chandelier.jpg", "name": "Vijayran Mahal Bagh", "tag": "1,000–1,500 guests", "text": "The grand front lawn, for the largest celebrations under the open sky."},
                   {"img": "wedding-drive/sangeet-palace-reception.jpg", "name": "Rang Mahal", "tag": "400–500 guests", "text": "An inbuilt stage with a heritage backdrop and gardens."},
                   {"img": "wedding-drive/couple-chandelier-hall.jpg", "name": "Raj Mahal", "tag": "250–300 guests", "text": "Our grand banquet, styled with royal tapestry and artistic décor."},
                   {"img": "wedding-drive/haldi-poolside-parasols.jpg", "name": "Courtyards & Pool", "tag": "100–250 guests", "text": "Char Bagh's fountain square, the Trantal pool area, the Royal Courtyard and Haveli Chowk: intimate settings for Mehendi, Haldi and musical nights."}]
    for v in venue_items: v["acts"] = [("Enquire", "#enquire", "gold")]
    wex = [("Pre-wedding shoots","wedding-drive/prewed-checkered-aerial.jpg","Architecture, lush greenery, jharokas, the rugged hills and poolside sunsets: every frame is a royal portrait."),
           ("Mehendi & Haldi","wedding-drive/haldi-saffron-mandap.jpg","A Haldi ceremony in our lush gardens, or a Mehendi in the royal aangan-style courtyard."),
           ("Musical nights","wedding-drive/sangeet-velvet-lounge.jpg","A scintillating musical night with a band or DJ right beside the pool."),
           ("Exclusive cultural show","wedding-drive/couple-lantern-twilight.jpg","On-demand folk songs, folk dances and the much-loved Ghoomar, exclusively for your guests."),
           ("Wedding feasts","wedding-drive/palace-crest-night-feast.jpg","Our chefs craft menus with you, from Awadhi and Hyderabadi delicacies to contemporary cuisine.")]
    vt = "".join(f'<tr><td>{n}</td><td class="n">{c} guests</td><td>{d}</td></tr>' for n, c, d in VENUES)
    form = f"""<section class="split" id="enquire"><div><h2 class="h-m" data-split>Plan your celebration</h2><p class="p-l" data-split="text">Tell us about your event and our weddings team will be in touch.</p>
<p class="p-l" style="margin-top:2rem;color:var(--brown)">Weddings &amp; events<br><a class="ul" href="tel:{TEL_EVENTS}">{PHONE_EVENTS}</a><br><a class="ul" href="mailto:{EMAIL_SALES}">{EMAIL_SALES}</a></p></div>
<div><form class="form" data-form data-endpoint="">
<div class="full checks" role="group" aria-label="Event type"><label><input type="checkbox" name="event[]" value="Wedding"> Wedding</label><label><input type="checkbox" name="event[]" value="Pre-wedding"> Pre-wedding shoot</label><label><input type="checkbox" name="event[]" value="Corporate"> Corporate event</label><label><input type="checkbox" name="event[]" value="Social"> Social gathering</label></div>
<label>Event date*<input type="date" name="event_date" required></label><label>Number of guests*<input type="number" name="guests" min="1" required></label>
<label>Your name*<input name="name" required autocomplete="name"></label><label>Email*<input type="email" name="email" required autocomplete="email"></label>
<label>Phone*<input type="tel" name="phone" required autocomplete="tel"></label><label>Rooms required<input type="number" name="rooms" min="0"></label>
<label class="full">Message<textarea name="message"></textarea></label><div class="full"><button class="btn btn-dark" type="submit">{roll('Send enquiry')}</button></div></form>
<p class="form-ok">Thank you. Our weddings team will contact you shortly.</p></div></section>"""
    w_drive_rail = [
        ("wedding-drive/haldi-marigold-backdrop.jpg", "Marigold floral Haldi stage in the palace gardens"),
        ("wedding-drive/haldi-terrace-brunch.jpg", "Sunlit Haldi terrace brunch at The Vijayran Palace"),
        ("wedding-drive/courtyard-chiavari-seating.jpg", "Royal courtyard banquet seating with golden chairs"),
        ("wedding-drive/couple-courtyard-sunset.jpg", "Couple portrait in the sandstone courtyard at sunset"),
        ("wedding-drive/haldi-rose-petals.jpg", "Rose-petal courtyard celebration at the palace"),
        ("wedding-drive/prewed-arches.jpg", "Pre-wedding portrait beneath hand-carved sandstone arches"),
        ("wedding-drive/courtyard-lounge-haldi.jpg", "Festive daytime courtyard lounge for Mehendi and Haldi"),
        ("wedding-drive/sangeet-floral-sofa.jpg", "Illuminated floral stage seating for evening Sangeet"),
        ("wedding-drive/prewed-balcony-frame.jpg", "Sandstone jharokha balcony portrait at The Vijayran Palace"),
        ("wedding-drive/prewed-teal-fresco.jpg", "Heritage fresco chamber pre-wedding portrait"),
        ("wedding-drive/mahalbagh-ceremony-night.jpg", "Starlit royal wedding ceremony on Vijayran Mahal Bagh lawn"),
        ("wedding-drive/rajmahal-chandelier-dome.jpg", "Chandelier-lit dome inside Raj Mahal Grand Banquet"),
        ("wedding-drive/haldi-floral-arch.jpg", "Floral arch walkway for daytime palace celebrations"),
        ("wedding-drive/sangeet-fairylight-tunnel.jpg", "Fairy-light canopy tunnel leading to evening festivities"),
    ]
    w_rail_paths = [p for p, _ in w_drive_rail]
    w_rail_alts = [c for _, c in w_drive_rail]
    body = (hero("wedding-drive/mahalbagh-mandap-night.jpg", "Weddings like the kings and queens of yesteryear", "Destination weddings")
      + intro('More amazing than its <span class="soft">photographs</span> can describe.',
              "<p>Medieval interiors for a palatial royal wedding, and sprawling manicured gardens for starlit outdoor ceremonies. Whether it is a contemporary celebration, a traditional Hindu wedding, a Christian ceremony or a nikah, you can trust The Vijayran Palace to weave its magic.</p>"
              "<p>Across seven distinct indoor and outdoor venues accommodating from 100 to 1,500 guests, our creative planners, master chefs and palace concierges choreograph every ritual from the welcoming baraat to the final farewell.</p>", kicker="ROYAL CELEBRATIONS &middot; SEVEN PALATIAL VENUES")
      + feature("wedding-drive/courtyard-floral-canopy.jpg", "Themes & décor", "Awe-inspiring themes, curated by our creative team",
                "Royal tapestry, artistic décor and an exotic ambience. Rustic, authentic feasts, exotic backdrops for pre- and post-wedding shoots, themed décor and a lovely musical night: you ask, and The Vijayran Palace provides.", ("Send an enquiry", "#enquire"))
      + stack("Venues", "Seven venues across the palace, from intimate courtyards for 100 guests to the grand Vijayran Mahal Bagh for up to 1,500.", venue_items)
      + experiences("Celebrations", "From the first Haldi to the last dance, every ritual has its setting at The Vijayran Palace.", [{"img": p, "title": t, "text": d} for t, p, d in wex])
      + wedding_reels_band(standalone=True)
      + f'<section class="split"><div><h2 class="h-m" data-split>Venues &amp; capacity</h2></div><table class="venues"><thead><tr><th>Venue</th><th>Capacity</th><th>Setting</th></tr></thead><tbody>{vt}</tbody></table></section>'
      + quote(2) + form + gallery(w_rail_paths, w_rail_alts, title="Wedding celebrations")
      + f'<div class="gal-more-cta">{btn("View Complete Wedding Gallery", u("heritage-wedding-resort-jaipur-rajasthan") + "#wedding-gallery", "dark")}</div>')
    page("best-destination-wedding-venues-in-jaipur/index.html", "Destination Wedding Venues in Jaipur | Palace Weddings at The Vijayran Palace",
         "A palace destination wedding venue in Jaipur for 100 to 1,500 guests, with themed décor, pre-wedding shoots, Mehendi, Haldi, musical nights and cultural shows.", body)

    # ACTIVITIES
    body = (hero("2021/06/ambertallpool-img.jpg", "Activities", "Culture, adventure & stillness")
      + intro('The <span class="soft">“actual India”,</span> at your doorstep.',
              "<p>A village safari, a majestic elephant ride, a trail on spirited Marwari horses, an open jeep expedition, or simply gazing at the magnificent night sky. Set in a culturally vibrant region, the palace introduces its guests to an India rich in customs, traditions and living artistry.</p>"
              "<p>Every day unfolds at the pace you choose—from dawn pranayama on dewy lawns and birdwatching across over 150 native species to evening Ravanahatha and Kalbeliya performances around flickering lanterns.</p>", kicker="CURATED EXPERIENCES &middot; CULTURE &amp; WILDERNESS")
      + experiences("Experiences", "Choose your pace: active mornings, cultural evenings and quiet moments in between.", [{"img": p, "title": t, "text": d} for t, p, d in EXPERIENCES])
      + feature("activities/folk-kalbelia.jpg", "Every evening", "Rajasthani folk music under the stars",
                "The land of the Ravanahatha, Kalbeliya and Ghoomar. The Vijayran Palace brings you an evening of dance, music and festivity filled with traditional Rajasthani folk songs and dances.")
      + story('Slow mornings, <span class="soft">wild</span> afternoons',
              "Begin with guided yoga to birdsong, spend the afternoon on horseback or on a jeep safari in the Aravallis, and end the day by the Ambar Taal pool as the sun sets over the hills.",
              btn("Explore our stays", u("accommodation"), "dark"), ["activities/morning-yoga.jpg","2021/06/horse-img.jpg","activities/camel-caravan.jpg","activities/jeep-safari.jpg","activities/bird-watching.jpg"])
      + feature("activities/elephant-amber.jpg", "Near Amer", "Elephant ride with lunch or dinner",
                "A short drive takes you through the scenic beauty of Amer. Feed the elephants, ride through the hills, spot birds and finish with local delicacies.", rev=True, short=True)
      + info("Good to know", "Plan your activities with our front office team on arrival.", [("Safety", FAQ[7][1]), ("What to pack", PACK), ("Weather", '<span class="wx-inline" data-wx="inline" hidden></span>' + WEATHER)])
      + quote(1))
    page("yoga-spa-pool-luxury-resort-jaipur-rajasthan/index.html", "Activities at The Vijayran Palace | Yoga, Pool, Safaris & Folk Music, Jaipur",
         "Yoga, the Ambar Taal pool, elephant, horse and camel rides, jeep safaris, village walks, bird watching and Rajasthani folk evenings at The Vijayran Palace.", body)

    # DINING
    body = (hero("2021/05/dining-01.jpg", "Dining", "A paradise for every gourmand")
      + intro('From <span class="soft">Lucknowi kebabs</span> to <span class="soft">Italian ravioli.</span>',
              "<p>Our Executive Chef and his brigade combine authentic royal cuisines of Rajasthan and India with global culinary classics—crafted daily with fresh spices, herbs and seasonal produce harvested straight from our organic kitchen gardens.</p>"
              "<p>Savour slow-cooked Awadhi and Mewari delicacies inside tapestry-draped Swarn Mahal, share a poolside feast beside Ambar Taal, or reserve a private candlelit table strewn with roses beneath the Aravalli stars.</p>", kicker="CULINARY HERITAGE &middot; SWARN MAHAL &amp; AL FRESCO")
      + feature("2021/05/dining-02.jpg", "Dinner under the sky", "A magical evening under the stars",
                "A lavish spread of delicacies and the scent of evening primroses. If this isn't heaven, we don't know what is.", ("Plan an evening", u("get-in-touch-resort-in-kukas-jaipur")))
      + experiences("Ways to dine", "In our restaurant, by the pool, under the sky or in the comfort of your room.", [{"img": p, "title": t, "text": d} for t, p, d in DINING])
      + cert("2021/05/dining-04.jpg", "A curated romantic dinner", "“Tables strewn with roses, aromatic candles and candlelight with a Mughal-e-Azam feel.”")
      + quote(0))
    page("best-luxury-dining-resort-in-jaipur/index.html", "Luxury Dining in Jaipur | Poolside & Romantic Dinners | The Vijayran Palace",
         "Fine dining, dinner under the sky, romantic curated dinners and poolside feasts at The Vijayran Palace, a luxury resort in Jaipur.", body)

    # ATTRACTIONS
    body = (hero("2021/05/view.jpg", "Attractions", "The land of the Maharajas")
      + intro('A destination in itself, with <span class="soft">Jaipur</span> on the doorstep.',
              "<p>Time stands still in our quiet Aravalli valley. Take in unbroken views of India's oldest mountain range, then set out at leisure for fairytale forts, colourful bazaars, sacred marble temples and storied royal cenotaphs.</p>"
              "<p>Positioned just twelve kilometres north of Amber Fort and nineteen kilometres from the walled Pink City, our concierge gladly arranges private chauffeurs, historians and bespoke heritage itineraries.</p>", kicker="THE PRINCELY REALM &middot; AMER &amp; THE PINK CITY")
      + itinerary('Explore the <span class="soft">Pink City</span> and its forts.', "The palace is about 12 km from Amber Fort and around 19 km from Hawa Mahal in the walled city. Our team will happily arrange cars and guides.", btn("Contact us", u("get-in-touch-resort-in-kukas-jaipur"), "line"))
      + experiences("Nearby", "Five landmarks within easy reach of The Vijayran Palace.", [{"img": p, "title": t, "text": d} for t, p, d in ATTRACTIONS])
      + cert("2021/05/AmberFort.jpg", "Amber Fort", "“The fort still stands as a perfect picture of ancient Indian architecture.”")
      + info("Getting here", "Directions, timings and travel tips for exploring Jaipur from the palace.", INFO))
    page("top-holiday-resort-in-jaipur-for-family/index.html", "Attractions near The Vijayran Palace | Holiday Resort in Jaipur for Families",
         "Amber Fort, Hawa Mahal, City Palace, Birla Mandir and Gaitore: discover Jaipur's attractions from The Vijayran Palace.", body)

    # DAY OUTING & STAY PACKAGES
    pk = [("Summer Splash","Day Outing · 2:00 PM – 9:00 PM","Ambar Taal swimming pool access, artisanal evening high tea and a curated set-menu dinner at Swarn Mahal, paired with horse riding and light poolside music.","₹2,500 + taxes per person","Add a day-use heritage room for ₹5,000 + taxes."),
          ("Family Fiesta","Royal Stay Package","Daily breakfast and one additional meal at Swarn Mahal, a complimentary 60-minute Rang Mahal spa treatment for mothers, daily supervised Kids' Hour with games and goodies, and an Elephant Safari in the Aravalli hills with transfers.","Special Courtesies · On Request",f"Call {PHONE_PACKAGES} or email {EMAIL_SALES}."),
          ("Horse Safari in Jaipur","Couples & Family Stay Package","Daily breakfast and one additional meal at Swarn Mahal, a complimentary 60-minute Rang Mahal spa treatment for each partner, daily supervised Marwari horse riding, and Kids' Hour with games and goodies.","Special Courtesies · On Request",f"Call {PHONE_PACKAGES} or email {EMAIL_SALES}."),
          ("Elephant Safari in Jaipur","Heritage Stay Package","Daily breakfast and one additional meal at Swarn Mahal, complimentary round-trip Jaipur International Airport transfers, and a guided Elephant Safari in the scenic Aravalli hills near Amer.","Special Courtesies · On Request",f"Call {PHONE_PACKAGES} or email {EMAIL_SALES}.")]
    pks = "".join(f'<article data-fade><p class="lbl">{k}</p><h3>{t}</h3><p class="p">{d}</p><p class="price">{pr}</p><p class="p-s">{n}</p></article>' for t, k, d, pr, n in pk)
    body = (hero("2021/04/LUCK7602.jpg", "Day Outing", "Just outside Jaipur")
      + intro('Spend a day <span class="soft">like royalty.</span>',
              "<p>Turquoise waters at Ambar Taal, emerald Aravalli vistas, artisanal high tea and starlit dining—all an effortless scenic drive from Jaipur. Thoughtfully curated for families, couples and gatherings of friends.</p>"
              "<p>Enjoy full access to our palace gardens, poolside leisure, equestrian rides and Swarn Mahal hospitality, with optional day rooms and private safaris tailored to your group.</p>", kicker="ROYAL DAY RETREATS &middot; JUST OUTSIDE JAIPUR")
      + f'<section class="pk">{pks}</section><div style="display:flex;gap:1rem;justify-content:center;padding:0 var(--g) 6rem;flex-wrap:wrap">{btn("Book Online", BOOK, "gold")}{btn("Call " + PHONE_PACKAGES, "tel:" + TEL_PACKAGES, "dark")}{btn("Email Packages Desk", "mailto:" + EMAIL_SALES, "line")}</div>'
      + feature("2021/06/riding.jpg", "Add-ons", "Horse riding, games and the Ambar Taal pool", "Round off your day with a horse ride, games on the lawns or a swim, then dinner with a view of the Aravallis.", rev=True)
      + info("Good to know", "Everything you need before you visit.", INFO))
    page("resort-near-jaipur-for-day-outing/index.html", "Day Outing Resort near Jaipur | Packages | The Vijayran Palace",
         "Day outing packages near Jaipur at The Vijayran Palace: pool access, high tea and dinner, plus family, horse riding and elephant safari packages.", body)

    # SEASONAL & STAY PACKAGES (/winter-summer-package/)
    pkg_body = (hero("2021/06/horse-img.jpg", "Curated Palace Packages", "Seasonal stays & royal courtesies")
      + intro('Bespoke <span class="soft">holiday packages</span> with spa, safaris &amp; Swarn Mahal dining.',
              "<p>Whether planning a family escape, an equestrian retreat or a celebratory weekend in the Aravallis, our seasonal stay packages bundle our most-loved experiences with thoughtful palace courtesies.</p>"
              "<p>Enjoy daily dining at Swarn Mahal, complimentary sixty-minute Rang Mahal spa therapies, supervised children's hours, airport transfers and guided horse or elephant safaris.</p>", kicker="SPECIAL OFFERS &middot; WINTER &amp; SUMMER PACKAGES")
      + f'<section class="pk">{pks}</section><div style="display:flex;gap:1rem;justify-content:center;padding:0 var(--g) 6rem;flex-wrap:wrap">{btn("Check Rates & Book", BOOK, "gold")}{btn("Call " + PHONE_PACKAGES, "tel:" + TEL_PACKAGES, "dark")}{btn("Email " + EMAIL_SALES, "mailto:" + EMAIL_SALES, "line")}</div>'
      + experiences("Included Experiences", "Signature palace activities woven into our curated stay packages.", [{"img": p, "title": t, "text": d} for t, p, d in EXPERIENCES[:6]])
      + quote(4))
    page("winter-summer-package/index.html", "Resort Packages & Offers in Jaipur | Family, Spa & Safari Stays | The Vijayran Palace",
         "Explore winter, summer and weekend stay packages at The Vijayran Palace, Jaipur: Swarn Mahal dining, 60-minute spa treatments, horse riding and elephant safaris.", pkg_body)

    # GUEST TESTIMONIALS (/testimonial/)
    rev_contexts = [
        "Presidential Villa &amp; Private Pool",
        "Aravalli Heritage Suite",
        "Royal Destination Wedding",
        "Family Retreat &amp; Bespoke Dining",
        "Folk Evenings &amp; Hospitality",
        "Courtyard &amp; Jharoka Suites",
    ]
    rev_rows = "".join(
        f'<article class="gs-ledger-item" data-fade>'
        f'<div class="gs-orn">{ORN}</div>'
        f'<blockquote class="gs-quote">“{q}”</blockquote>'
        f'<div class="gs-attr">'
        f'<span class="gs-sig" aria-hidden="true">{n.split()[0]}</span>'
        f'<span class="gs-name">{n}</span>'
        f'<span class="gs-ctx">{rev_contexts[i % len(rev_contexts)]} &middot; Verified Tripadvisor Review</span>'
        f'</div></article>'
        for i, (q, n) in enumerate(REVIEWS)
    )
    rev_body = (ph("Guest Chronicles", 'Words from those who called <span class="soft">the palace</span> home.')
      + f'<section class="gs-ledger">{rev_rows}</section>'
      + cert("2023/05/banner-01-1.jpg", "Tripadvisor · 4.5 of 5 from 284 Reviews", f"“{REVIEWS[4][0]}”")
      + f'<div style="display:flex;gap:1rem;justify-content:center;padding:5rem var(--g) 6rem;flex-wrap:wrap">{btn("Book Your Stay", BOOK, "gold")}{btn("Plan a Celebration", u("best-destination-wedding-venues-in-jaipur"), "line")}</div>')
    page("testimonial/index.html", "Guest Reviews & Testimonials | The Vijayran Palace, Jaipur",
         "Read verified guest reviews and wedding testimonials for The Vijayran Palace by Royal Quest Resorts in Kukas, Jaipur.", rev_body, light=True)

    # GALLERY
    all_gal = list(WEDDING_GALLERY) + [("palace", "Palace Architecture", p, a) for p, a in zip(GALLERY, GALLERY_ALT)]
    gal_cats = [("all", "All Celebrations"), ("mandap", "Mandap & Decor"), ("haldi", "Haldi & Mehendi"), ("sangeet", "Sangeet Nights"), ("prewed", "Pre-Wedding"), ("palace", "Palace Architecture")]
    filters = "".join(f'<button type="button" class="gal-filter{" is-active" if s == "all" else ""}" data-gal-filter="{s}" aria-pressed="{"true" if s == "all" else "false"}">{lbl}</button>' for s, lbl in gal_cats)
    figs = "".join(
        f'<figure data-reveal data-cat="{cat}" data-lbl="{e(lbl)}" data-cap="{e(cap)}" tabindex="0" role="button">'
        f'{img(p, cap)}'
        f'<figcaption class="gal-cap"><span class="gal-cap-tag">{e(lbl)}</span><span class="gal-cap-tx">{e(cap)}</span></figcaption>'
        f'</figure>'
        for cat, lbl, p, cap in all_gal
    )
    gal_section = (
        f'<section class="gal-suite" id="wedding-gallery">'
        f'<div class="gal-head">{ORN}<p class="lbl">Curated Visual Archive</p><h2 class="h-m" data-split>Royal weddings &amp; palace celebrations</h2>'
        f'<div class="gal-filters" role="group" aria-label="Filter gallery by event">{filters}</div></div>'
        f'<div class="masonry" data-gal-grid>{figs}</div>'
        f'</section>'
    )
    body = hero("wedding-drive/mahalbagh-ceremony-night.jpg", "Wedding &amp; Palace Gallery", "The palace in celebrations") + gal_section
    page("heritage-wedding-resort-jaipur-rajasthan/index.html", "Wedding & Palace Gallery | The Vijayran Palace, Jaipur",
         "Explore real wedding mandaps, Haldi, Sangeet nights, pre-wedding shoots and heritage architecture at The Vijayran Palace in Kukas, Jaipur.", body)

    # CONTACT
    body = (ph("Contact", 'We await you with <span class="soft">open arms.</span>')
      + f"""<section class="contact-cols">
 <div data-fade><h3>Reservations</h3><p class="p-l"><a class="ul" href="tel:{TEL_ROOMS}">{PHONE_ROOMS}</a><br><a class="ul" href="mailto:{EMAIL}">{EMAIL}</a></p>{btn('Book a stay', BOOK)}</div>
 <div data-fade><h3>Weddings &amp; events</h3><p class="p-l"><a class="ul" href="tel:{TEL_EVENTS}">{PHONE_EVENTS}</a><br><a class="ul" href="mailto:{EMAIL_SALES}">{EMAIL_SALES}</a></p>{btn('Send an enquiry', u('best-destination-wedding-venues-in-jaipur') + '#enquire', 'line')}</div>
 <div data-fade><h3>The Palace</h3><p class="p-l">The Vijayran Palace by Royal Quest Resorts<br>{ADDRESS}</p></div></section>
<iframe class="map-frame" title="Map to The Vijayran Palace" loading="lazy" src="https://www.google.com/maps?q=The+Vijayran+Palace,+Kukas,+Jaipur&output=embed"></iframe>
<section class="split"><div><h2 class="h-m" data-split>Write to us</h2><p class="p-l" data-split="text">Questions, special requests or feedback: leave your details and we'll respond shortly.</p></div>
<div><form class="form" data-form data-endpoint=""><label>Your name*<input name="name" required autocomplete="name"></label><label>Email*<input type="email" name="email" required autocomplete="email"></label>
<label class="full">Phone<input type="tel" name="phone" autocomplete="tel"></label><label class="full">Message<textarea name="message"></textarea></label>
<div class="full"><button class="btn btn-dark" type="submit">{roll('Send message')}</button></div></form><p class="form-ok">Thank you. We'll be in touch soon.</p></div></section>""")
    page("get-in-touch-resort-in-kukas-jaipur/index.html", "Contact The Vijayran Palace | Resort in Kukas, Jaipur",
         f"Contact The Vijayran Palace for reservations on {PHONE_ROOMS} or {EMAIL}, and for weddings and events on {PHONE_EVENTS}.", body, light=True)

    # FAQ
    body = ph("FAQ", 'Frequently asked <span class="soft">questions</span>') + info("Before you arrive", "Enjoy a holiday in a royal setting, away from the noise and crowds of the city. Here is everything you might want to know.", FAQ, btn("Ask us anything", u("get-in-touch-resort-in-kukas-jaipur"), "line"))
    page("faq/index.html", "FAQ | The Vijayran Palace, Jaipur", "Answers to frequently asked questions about staying at The Vijayran Palace.", body, light=True,
         schema={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in FAQ]})

    # CAREERS
    body = (hero("2021/05/wedding01.jpg", "Careers", "Grow with The Vijayran Palace")
      + f"""<section class="split"><div><h2 class="h-m" data-split>Work with us</h2><p class="p-l" data-split="text">We believe every guest deserves our very best, and so does every member of our team. If you share our passion for heritage hospitality, we would love to hear from you.</p></div>
<div><form class="form" data-form data-endpoint=""><label>Your name*<input name="name" required autocomplete="name"></label><label>Email*<input type="email" name="email" required autocomplete="email"></label>
<label>Phone<input type="tel" name="phone" autocomplete="tel"></label><label>Your CV<input type="file" name="cv" accept=".pdf,.doc,.docx"></label>
<label class="full">Message*<textarea name="message" required></textarea></label><div class="full"><button class="btn btn-dark" type="submit">{roll('Apply')}</button></div></form>
<p class="form-ok">Thank you for applying. Our HR team will review your profile.</p></div></section>""")
    page("career/index.html", "Careers | The Vijayran Palace, Jaipur", "Build your career in luxury hospitality at The Vijayran Palace, Jaipur.", body)

    # TERMS
    T = [("Proprietary information and copyright","All information on this website, including text, images, videos, animation, sounds, links, software and other materials, is the exclusive property of The Vijayran Palace and its affiliated and related entities. No one may display, recreate, link, publish, broadcast, translate, modify, transfer, sell or otherwise deal with this information by any means without prior written permission from The Vijayran Palace."),
         ("Trademark notice","This website contains the trademarks VIJAYRAN, VIJAYRAN PALACE and other “VIJAYRAN”-prefixed trademarks and business identifiers owned by Vijayran Palace. These are protected under national and international law and may not be reproduced, copied or reused without prior written consent."),
         ("Purchase of service",f"Services are purchased from Vijayran Palace, a company registered in Jaipur with its office at {ADDRESS}. For any queries, contact our customer service team at {EMAIL_SALES} or +91 99997 66809."),
         ("Disclaimer","Every effort is made to ensure that the information on this website, including rooms and availability, is accurate and reliable. However, Vijayran is not bound by any omission or error and is not liable for any loss arising from one. Vijayran makes no warranty regarding this website or any linked site, including merchantability, completeness, fitness for a particular purpose, or freedom from viruses or other harmful code, and may revise these terms or any information at any time without notice. Under no circumstances will Vijayran be liable for any loss, injury, damage, harm or expense, direct or indirect, arising in any way from the unavailability of information, marks, the website or any link, including through the negligence of Vijayran's staff or officers."),
         ("Communications","Communications with Vijayran, including queries, suggestions and feedback, are not treated as confidential. Vijayran may reproduce, use or disclose them, and may use any ideas, concepts or techniques they contain for any purpose. Customers who send confidential, personal or private information by email do so at their own risk."),
         ("Links","This website may include links to sites not connected to Vijayran. Vijayran does not verify or monitor such content and does not endorse or recommend the material or services they provide. Please use your own judgement when visiting them."),
         ("Applicable law and jurisdiction",f"Any dispute relating to this website is governed by the laws of Rajasthan, India, and you agree to submit to the non-exclusive jurisdiction of the courts of Rajasthan. Please direct all enquiries to The Vijayran Palace by Royal Quest Resorts, {ADDRESS}.")]
    body = ph("Legal", "Terms &amp; Conditions") + '<section class="prose"><p>By accessing, viewing or using this website, you confirm that you have read these terms and conditions and agree to be bound by them. If you do not accept any of them, please discontinue your access to and use of the website.</p>' + "".join(f"<h3>{h}</h3><p>{t}</p>" for h, t in T) + "</section>"
    page("terms-and-conditions/index.html", "Terms & Conditions | The Vijayran Palace", "Terms and conditions for using the website of The Vijayran Palace, Jaipur.", body, light=True)

    # sitemap / robots
    locs = []
    for d, _, fs in os.walk(OUT):
        if "index.html" in fs and not any(x in d for x in ("/assets", "/media", "/_build", "/.git")):
            rel = os.path.relpath(d, OUT); locs.append(SITE if rel == "." else SITE + rel + "/")
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{l}</loc></url>\n" for l in sorted(locs)) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    print("pages:", len(locs))

if __name__ == "__main__":
    build()
