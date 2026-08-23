import json, os

with open("projects.json") as f:
    projects = json.load(f)

def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2],16) for i in (0,2,4))

def darken(hexcolor, factor=0.35):
    r,g,b = hex_to_rgb(hexcolor)
    r,g,b = [int(c*factor) for c in (r,g,b)]
    return f"#{r:02x}{g:02x}{b:02x}"

NAV = """<div class="topbar">
  <a href="index.html" class="brand">md_junaead<span class="dot">.</span></a>
  <div class="topbar-links">
    <a href="index.html#work">Work</a>
    <a href="https://instagram.com/md_junaead" target="_blank">Instagram</a>
    <a href="#" class="topbar-cta">Get a Free Mockup</a>
  </div>
</div>"""

FOOTER = """<div class="hub-footer">
  <div>&copy; 2026 md_junaead — Website Redesign Studio</div>
  <div>All case studies on this site are concept redesigns for portfolio purposes.</div>
</div>"""

# ---------------- INDEX ----------------
cards = []
for p in projects:
    cards.append(f"""
    <a class="card" href="projects/{p['slug']}.html">
      <div class="card-visual">
        <div class="layer before">
          <span class="cvbadge">Before</span>
        </div>
        <div class="layer after" style="background:linear-gradient(160deg, {p['accent']}, {darken(p['accent'])});">
          <span class="cvbadge">After</span>
          <h4>{p['name']}</h4>
        </div>
      </div>
      <div class="card-info">
        <div class="niche">{p['niche']}</div>
        <h3>{p['name']}</h3>
        <div class="arrow">View before / after &rarr;</div>
      </div>
    </a>""")

index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>md_junaead — Website Redesign Case Studies</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
{NAV}
<div class="hub-hero">
  <div class="eyebrow">Website Redesign Portfolio — Construction Industry</div>
  <h1>Old contractor sites, <em>rebuilt</em> to win more bids.</h1>
  <p>50 concept redesigns for general contractors, roofers, remodelers, and every kind of construction business across Greater Boston. Drag the slider on any case study to see the transformation.</p>
  <div class="hub-stats">
    <div class="hub-stat"><div class="num">50</div><div class="lbl">Case Studies</div></div>
    <div class="hub-stat"><div class="num">25</div><div class="lbl">Construction Specialties</div></div>
    <div class="hub-stat"><div class="num">7-10</div><div class="lbl">Day Turnaround</div></div>
  </div>
</div>
<div class="grid-wrap" id="work">
  <div class="grid-head">
    <h2>All Case Studies</h2>
    <div class="tag">HOVER TO PREVIEW / CLICK TO COMPARE</div>
  </div>
  <div class="grid">
    {''.join(cards)}
  </div>
</div>
{FOOTER}
</body>
</html>"""

with open("index.html","w") as f:
    f.write(index_html)

# ---------------- DETAIL PAGES ----------------
def detail_page(p):
    accent = p['accent']
    dark = darken(accent, 0.25)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{p['name']} — Before / After Redesign</title>
<link rel="stylesheet" href="../style.css">
</head>
<body>
<div class="topbar">
  <a href="../index.html" class="brand">md_junaead<span class="dot">.</span></a>
  <div class="topbar-links">
    <a href="../index.html#work">All Work</a>
    <a href="https://instagram.com/md_junaead" target="_blank">Instagram</a>
    <a href="#" class="topbar-cta">Get a Free Mockup</a>
  </div>
</div>

<div class="detail-hero">
  <a href="../index.html#work" class="back">&larr; Back to all case studies</a>
  <div class="niche" style="color:{accent};">{p['niche']} — {p['town']}, MA</div>
  <h1>{p['name']}</h1>
  <p>A concept redesign showing how {p['name']} could move from a dated, hard-to-use site to something modern, fast, and built to convert visitors into calls.</p>
</div>

<div class="compare-wrap">
  <div class="compare">
    <div class="pane before">
      <div class="pbar">
        <div class="pdot" style="background:#ff5f57;"></div>
        <div class="pdot" style="background:#febc2e;"></div>
        <div class="pdot" style="background:#28c840;"></div>
        <div class="purl">www.{p['slug'].replace('-','')}.com</div>
      </div>
      <div class="pane-body">
        <div class="oldlogo">{p['name']}</div>
        <div class="oldnav">
          <span>HOME</span><span>ABOUT</span><span>SERVICES</span><span>GALLERY</span><span>CONTACT</span>
        </div>
        <div class="oldbanner">
          <b>Welcome To Our Website!</b><br>
          <span style="font-size:11px;">Your #1 Choice for {p['niche']} Services</span>
        </div>
        <div class="oldgrid">
          <div></div><div></div><div></div>
        </div>
      </div>
    </div>

    <div class="pane after" style="background:linear-gradient(165deg, {dark}, {accent});">
      <div class="pbar">
        <div class="pdot" style="background:rgba(255,255,255,0.4);"></div>
        <div class="pdot" style="background:rgba(255,255,255,0.4);"></div>
        <div class="pdot" style="background:rgba(255,255,255,0.4);"></div>
        <div class="purl" style="color:#fff;">{p['slug'].replace('-','')}.com</div>
      </div>
      <div class="pane-body" style="color:#fff;">
        <div class="anav">
          <div class="alogo">{p['name'].split()[0].upper()}<span style="opacity:.6;">.</span></div>
          <div class="abtn" style="background:#fff; color:{dark};">Get a Quote</div>
        </div>
        <div class="ahero">
          <div class="aeyebrow">{p['niche']} &mdash; {p['town']}, MA</div>
          <h2>{p['headline']}</h2>
          <div class="astats">
            <div><div class="n">{p['years']}+</div><div class="l">Years</div></div>
            <div><div class="n">{p['projectsdone']}</div><div class="l">Clients Served</div></div>
            <div><div class="n">{p['s1']}</div><div class="l">Featured Service</div></div>
          </div>
        </div>
      </div>
    </div>

    <div class="slider-handle"><div class="grip">&#8596;</div></div>
    <input type="range" min="0" max="100" value="50" class="compare-range">
  </div>
  <div class="compare-labels"><span>Before</span><span>After</span></div>
  <div class="drag-hint">Drag the handle to compare</div>
</div>

<div class="detail-cta">
  <h3>Want this for your business?</h3>
  <a href="https://instagram.com/md_junaead" target="_blank" class="abtn2">DM on Instagram</a>
</div>

<div class="hub-footer">
  <div>&copy; 2026 md_junaead — Website Redesign Studio</div>
  <div>Concept redesign for portfolio purposes — not an actual client project.</div>
</div>
<script src="../script.js"></script>
</body>
</html>"""

os.makedirs("projects", exist_ok=True)
for p in projects:
    with open(f"projects/{p['slug']}.html","w") as f:
        f.write(detail_page(p))

print(f"built index.html + {len(projects)} detail pages")
