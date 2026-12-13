#!/usr/bin/env python3
"""Builds antwashere.com from works.json. Run: python3 build.py"""
import json, html, pathlib

D = json.load(open('works.json'))
WORKS, WIP = D['works'], D['wip']
IG = "https://ig.me/m/antxwasxhere"
MAIL = "mailto:apgallozzi2@gmail.com"

def head(title, desc, depth=0):
    up = '../' * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" type="image/png" href="{up}art/tagc-orange.png">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<header>
  <div class="wrap">
    <a class="mark" href="{up}index.html"><img src="{up}art/tagc-orange.png" alt=""><span>ANT WAS HERE</span></a>
    <nav>
      <a href="{up}works.html">Works</a>
      <a href="{up}about.html">About</a>
      <a href="{up}contact.html">Contact</a>
    </nav>
  </div>
</header>
<main>"""

def foot(depth=0):
    up = '../' * depth
    return f"""</main>
<footer><div class="wrap">
  <img src="{up}art/tagc-orange.png" alt="">
  <span>The mark means it's done</span>
  <span class="sp">&copy; 2026 ANT WAS HERE</span>
</div></footer>
</body>
</html>"""

def tile(w, depth=0):
    """A thumbnail sized in true proportion to the real painting."""
    up = '../' * depth
    widest = max(x['w'] for x in WORKS + WIP) or 24
    width = f"calc(var(--scale-base) * {round(w['w']/widest, 3)})"
    year = f"<span>{html.escape(w['year'])}</span>" if w['year'] else ""
    held = " &middot; Private collection" if w['status'] == 'private' else ""
    return f"""      <a class="piece" href="{up}work/{w['slug']}.html" style="width:{width}">
        <img src="{up}{w['img']}" alt="{html.escape(w['title'])}, {html.escape(w['medium'])}" loading="lazy" style="aspect-ratio:{w['w']}/{w['h']}">
        <span class="info">
          <span class="nm">{html.escape(w['title'])}</span>
          <span class="dt">{html.escape(w['medium'])} &middot; {w['w']} &times; {w['h']} in{held}</span>
          <span class="no">ANT No. {w['no']}</span>
        </span>
      </a>"""

# ---------- home ----------
hero_art = WORKS[0]
hero_b = WORKS[3] if len(WORKS) > 3 else WORKS[-1]
wip_block = ""
if WIP:
    wip_block = f"""
  <hr class="rule">
  <section>
    <div class="wrap">
      <div class="head"><div><div class="label side">Side A / 2</div><h2>In Progress</h2></div></div>
      <div class="shelf">
{chr(10).join(tile(w) for w in WIP)}
      </div>
    </div>
  </section>"""

home = head("ANT WAS HERE", "ANT WAS HERE. Original paintings about existing. Lewisville, Texas.") + f"""
  <section class="hero">
    <div class="wrap">
      <h1>Ant<br>Was<br>Here</h1>
      <div class="hero-row">
        <figure class="hero-me"><img src="{hero_b['img']}" alt="{html.escape(hero_b['title'])}"></figure>
        <figure class="hero-art"><img src="{hero_art['img']}" alt="{html.escape(hero_art['title'])}"></figure>
      </div>
    </div>
    <hr class="rule">
    <div class="wrap"><div class="stamp">
      <span class="label">Original paintings</span>
      <span class="label">Lewisville, Texas</span>
      <span class="label">Acrylic</span>
    </div></div>
  </section>

  <section class="statement">
    <div class="wrap">
      <p>This is what it feels like to exist inside my head.</p>
      <p>This is how I survive existing.</p>
    </div>
  </section>

  <hr class="rule">

  <section>
    <div class="wrap">
      <div class="head">
        <div><div class="label side">Side A</div><h2>The Work</h2></div>
        <a class="more" href="works.html">See all works &rarr;</a>
      </div>
      <div class="shelf">
{chr(10).join(tile(w) for w in WORKS)}
      </div>
    </div>
  </section>
{wip_block}
  <hr class="rule">

  <section>
    <div class="wrap">
      <div class="head">
        <div><div class="label side">Side B</div><h2>The Artist</h2></div>
        <a class="more" href="about.html">About &rarr;</a>
      </div>
      <div class="artist" style="grid-template-columns:1fr">
        <div>
          <p>Before I painted, I served: Navy, the Naval Academy, then the Marine Corps as an intelligence officer and company commander. Now I paint in acrylic from Lewisville, Texas.</p>
          <p><a class="inquire" href="about.html">Read more &rarr;</a></p>
        </div>
      </div>
    </div>
  </section>
""" + foot()

# ---------- works ----------
def big(w):
    year = f"<span>{html.escape(w['year'])}</span>" if w['year'] else ""
    if w['status'] == 'private':
        acts = '<div class="cap-meta"><span class="held">Private collection</span></div>'
    else:
        acts = f'<a class="inquire" href="work/{w["slug"]}.html">See this piece &rarr;</a>'
    return f"""      <figure id="{w['slug']}">
        <a href="work/{w['slug']}.html"><img src="{w['img']}" alt="{html.escape(w['title'])}, {html.escape(w['medium'])}" loading="lazy"></a>
        <figcaption>
          <div class="cap-top"><h3>{html.escape(w['title'])}</h3><span class="label no">ANT No. {w['no']}</span></div>
          <div class="cap-meta"><span>{html.escape(w['medium'])}</span><span>{w['w']} &times; {w['h']} in</span>{year}</div>
          {acts}
        </figcaption>
      </figure>"""

works_page = head("Works &middot; ANT WAS HERE", "Every finished painting by ANT WAS HERE.") + f"""
  <section>
    <div class="wrap">
      <div class="head"><div><div class="label side">Side A</div><h2>Works</h2></div></div>
      <div class="works">
{chr(10).join(big(w) for w in WORKS)}
      </div>
    </div>
  </section>
""" + foot()

# ---------- about ----------
about_page = head("About &middot; ANT WAS HERE", "About ANT. Paintings about existing, made in Lewisville, Texas.") + """
  <section>
    <div class="wrap">
      <div class="head"><div><div class="label side">Side B</div><h2>The Artist</h2></div></div>
      <div class="artist">
        <img src="art/portrait-chest-b.webp" alt="ANT">
        <div>
          <p>Before I painted, I served: Navy, the Naval Academy, then the Marine Corps as an intelligence officer and company commander. Now I paint in acrylic from Lewisville, Texas.</p>
          <p>I, ANT, am here because I have no other choice. I'm compelled to create. It's my purpose, and I've finally accepted that.</p>
          <p class="facts">U.S. Navy veteran. U.S. Naval Academy graduate, Bachelor of Science, Operations Research. U.S. Marine Corps Captain: intelligence officer and company commander.</p>
          <p><a class="inquire" href="contact.html">Get in touch &rarr;</a></p>
        </div>
      </div>
    </div>
  </section>
""" + foot()

# ---------- contact ----------
contact_page = head("Contact &middot; ANT WAS HERE", "Contact ANT WAS HERE.") + f"""
  <section>
    <div class="wrap">
      <div class="head"><div><h2>Contact</h2></div></div>
      <div class="contact">
        <a href="{IG}" rel="noopener"><span>Message on Instagram</span><span>&rarr;</span></a>
        <a href="{MAIL}?subject=ANT%20WAS%20HERE"><span>Email</span><span>&rarr;</span></a>
        <a href="https://www.instagram.com/antxwasxhere/" rel="noopener"><span>@antxwasxhere</span><span>&rarr;</span></a>
      </div>
    </div>
  </section>
""" + foot()

# ---------- one page per piece ----------
pathlib.Path('work').mkdir(exist_ok=True)
for w in WORKS + WIP:
    if w['status'] == 'private':
        act = '<li><b>Status</b><span>Private collection</span></li>'
        buttons = ''
    else:
        act = '<li><b>Status</b><span>Available &middot; price on request</span></li>'
        buttons = f'<a class="inquire" href="{IG}" rel="noopener">Inquire on Instagram</a><br><a class="inquire" href="{MAIL}?subject=Inquiry%3A%20{w["title"].replace(" ","%20")}">Inquire by email</a>'
    year = f'<li><b>Year</b><span>{html.escape(w["year"])}</span></li>' if w['year'] else ''
    page = head(f"{w['title']} &middot; ANT WAS HERE", f"{w['title']} by ANT WAS HERE. {w['medium']}, {w['w']} x {w['h']} in.", depth=1) + f"""
  <div class="wrap">
    <div class="single">
      <div class="frame"><img src="../{w['img']}" alt="{html.escape(w['title'])}, {html.escape(w['medium'])}"></div>
      <div>
        <div class="label" style="color:var(--accent)">ANT No. {w['no']}</div>
        <h1 class="title">{html.escape(w['title'])}</h1>
        <ul class="spec">
          <li><b>Medium</b><span>{html.escape(w['medium'])}</span></li>
          <li><b>Size</b><span>{w['w']} &times; {w['h']} in</span></li>
          {year}
          {act}
        </ul>
        <p style="padding-top:18px">{buttons}</p>
        <a class="backlink" href="../works.html">&larr; See all works</a>
      </div>
    </div>
  </div>
""" + foot(depth=1)
    open(f"work/{w['slug']}.html", 'w').write(page)

open('index.html','w').write(home)
open('works.html','w').write(works_page)
open('about.html','w').write(about_page)
open('contact.html','w').write(contact_page)
print(f"built: index, works, about, contact + {len(WORKS)+len(WIP)} piece pages")
