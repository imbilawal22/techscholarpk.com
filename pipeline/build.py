"""Builds the website pages from data/published.json. No AI and no API key needed here."""
import json, os, zipfile
from datetime import date
from html import escape as e
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent
# Only these belong to the website. Never zip or publish the whole folder: it also holds pipeline/.env
WEBSITE_FILES = ["*.html", "css/*", "images/*", "sw.js", "robots.txt", "sitemap.xml"]
PUBLISHED = HERE / "data" / "published.json"

def write(path, text):
    """Write to a temporary file first, so a crash never leaves a half-written page."""
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    os.replace(tmp, path)

def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []

# Monetag ad code. Set this to "" to turn all ads off, then run build.py.
ADS = '<script src="https://quge5.com/88/tag.min.js" data-zone="327405" async data-cfasync="false"></script>'

NAV=[("scholarships.html","Scholarships"),("internships.html","Internships"),("courses.html","Courses"),("about.html","About")]
def page(out,f,title,desc,body):
    nav="\n".join(f'        <li><a href="{h}"{" aria-current=\"page\"" if h==f else ""}>{t}</a></li>' for h,t in NAV)
    url="https://techscholarpk.com/"+("" if f=="index.html" else f)
    meta='<meta name="robots" content="noindex">' if f=="404.html" else f'<link rel="canonical" href="{url}">'
    # 404 can be served at any depth, so it needs root-relative paths
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  {meta}
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:type" content="website">
  <meta name="theme-color" content="#07492f">
  <meta name="monetag" content="902b3c6875b28cc17b0d167b8242e3ab">
  {ADS if f != "404.html" else ""}
  <link rel="icon" href="images/logo.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..700&display=swap">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>

  <header class="site-header">
    <div class="wrap">
      <a class="logo" href="index.html"><img src="images/logo.svg" alt="" width="28" height="28">TechScholarPK</a>
      <nav aria-label="Main">
      <ul class="nav">
{nav}
      </ul>
      </nav>
    </div>
  </header>

  <main id="main">
{body.strip(chr(10))}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <p>TechScholarPK is an independent guide. We never charge a fee, and you always apply on the official website.</p>
      <p><a href="privacy.html">Privacy policy</a></p>
      <p>&copy; 2026 techscholarpk.com</p>
    </div>
  </footer>
</body>
</html>
'''
    if f=="404.html":
        for a in ("css/","images/","index.html","privacy.html")+tuple(h for h,_ in NAV): html=html.replace(f'href="{a}',f'href="/{a}').replace(f'src="{a}',f'src="/{a}')
        html=html.replace('"/index.html"','"/"')
    write(out/f,html)

DOCUMENTS = '''    <section class="section tint">
      <div class="wrap two-col">
        <div>
          <h2>Get your documents ready first</h2>
          <p class="lead">Most applications ask for the same papers. Attestation can take weeks, so start before a programme opens.</p>
        </div>
        <ul class="checklist">
          <li><strong>CNIC and passport</strong><span>Apply for the passport early if you want to study abroad.</span></li>
          <li><strong>Attested degrees and transcripts</strong><span>From your board, IBCC or HEC, depending on the level.</span></li>
          <li><strong>One-page CV and a GitHub profile</strong><span>Two finished projects say more than ten half-done ones.</span></li>
          <li><strong>Two recommendation letters</strong><span>Ask teachers who know your work, and give them time.</span></li>
          <li><strong>English test score</strong><span>Check first whether your programme needs IELTS or accepts something else.</span></li>
        </ul>
      </div>
    </section>'''

about='''    <div class="wrap page-head">
      <h1>About TechScholarPK</h1>
      <p class="lead">Good opportunities are easy to miss when they are spread over dozens of websites. We put the useful ones for Pakistani tech students in one place.</p>
    </div>

    <div class="wrap prose">
      <h2>How to use this site</h2>
      <p>Pick a programme, open its official site, and read the current eligibility rules and deadline there. Dates change every year, so the official page is always right.</p>

      <h2>Stay safe from scams</h2>
      <ul>
        <li>Nobody can guarantee you a scholarship or an internship.</li>
        <li>Do not pay an agent to fill in a form you can fill in yourself.</li>
        <li>Send your CNIC, passport or bank details only through the official website.</li>
      </ul>

      <h2 id="contact">Contact</h2>
      <p>Found a broken link, or know a programme we should add? <a href="https://github.com/imbilawal22/techscholarpk.com/issues">Tell us on GitHub</a>.</p>
    </div>'''

privacy = '''    <div class="wrap page-head">
      <h1>Privacy policy</h1>
      <p class="lead">Last updated 25 December 2026.</p>
    </div>

    <div class="wrap prose">
      <h2>What we collect</h2>
      <p>TechScholarPK has no accounts and no forms. We do not ask for your name, email, CNIC or any other personal details.</p>

      <h2>Advertising</h2>
      <p>This site shows ads from <a href="https://monetag.com/" target="_blank" rel="noopener">Monetag</a>, which help pay for it. Monetag and its advertising partners may use cookies and similar technology, and may receive details such as your IP address, browser, device and the pages you view. We do not control what they collect. Their own privacy policy explains it.</p>
      <p>We do not choose or check each ad, and an ad is not our recommendation. Never pay for a scholarship through an ad. Use only the official links in our lists.</p>

      <h2>Notifications</h2>
      <p>An ad may ask to send you notifications. You can say no and still use the whole site. If you allowed them, you can turn them off in your browser under site settings, notifications.</p>

      <h2>Other services</h2>
      <p>The site is hosted on GitHub Pages and loads its font from Google Fonts. Both receive your IP address when you open a page.</p>

      <h2>Your choices</h2>
      <p>You can block or delete cookies in your browser settings. The scholarship lists work without them.</p>

      <h2>Contact</h2>
      <p>Questions about this policy? <a href="https://github.com/imbilawal22/techscholarpk.com/issues">Ask us on GitHub</a>. Issues there are public, so please do not post personal details.</p>
    </div>'''

LEVELS = {"bachelor": "Bachelor's", "master": "Master's", "phd": "PhD"}

def nice(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"

# Everything below comes from the web through the AI, so every value is escaped.
def row(x):
    levels = [l for l in LEVELS if l in x["levels"]]
    return f'''        <li class="{" ".join(["row"] + levels)}">
          <div>
            <h2 class="row-title">{e(x["title"])}</h2>
            <p>{e(x["summary"])}</p>
          </div>
          <div class="facts"><strong>Apply by {nice(x["deadline"])}</strong><span>{e(x["country"])}, {e(", ".join(LEVELS[l] for l in levels))}</span></div>
          <a class="button" href="{e(x["official_url"])}" target="_blank" rel="noopener">Official site<span class="hidden-text"> of {e(x["title"])} (opens in a new tab)</span></a>
        </li>'''

FILTER = '''      <!-- Filter works with CSS only: see .listing:has(...) in style.css -->
      <fieldset class="filter">
        <legend>Which degree do you want to study?</legend>
        <div class="options">
          <input type="radio" name="level" id="level-all" checked><label for="level-all">All</label>
          <input type="radio" name="level" id="level-bachelor"><label for="level-bachelor">Bachelor's</label>
          <input type="radio" name="level" id="level-master"><label for="level-master">Master's</label>
          <input type="radio" name="level" id="level-phd"><label for="level-phd">PhD</label>
        </div>
      </fieldset>

'''

def listing(head, lead, content):
    return f'''    <div class="wrap page-head">
      <h1>{head}</h1>
      <p class="lead">{lead}</p>
    </div>

    <div class="wrap listing">
{content}
    </div>'''

def empty(title, text):
    return f'''      <div class="empty">
        <h2>{title}</h2>
        <p>{text}</p>
      </div>'''

def build(items, out=SITE, zip_path=None):
    items = sorted(items, key=lambda x: x["deadline"])
    if items:
        panel = "<h2>Closing soonest</h2>\n        <ul>\n" + "\n".join(
            f'          <li><a href="scholarships.html"><strong>{e(x["title"])}</strong><span>{e(x["country"])}, apply by {nice(x["deadline"])}</span></a></li>' for x in items[:3]) + "\n        </ul>"
        schol = FILTER + '      <ul class="rows">\n' + "\n".join(map(row, items)) + '''
      </ul>
      <p class="note">Deadlines can change. Always confirm them on the official site before you apply.</p>'''
    else:
        panel = "<h2>No scholarships listed yet</h2>\n        <p>We add one only after checking its deadline and eligibility on the official page. Until then, use the checklist below to get your documents ready.</p>"
        schol = empty("No open scholarships listed yet", "We add one only after checking its deadline and eligibility on the official page. Please check back soon.")
    home = f'''    <section class="wrap intro">
      <div>
        <h1>Scholarships, internships and free courses for tech students in Pakistan</h1>
        <p class="lead">One clear list for CS and IT students. Every entry links to the official website, so you can check the rules and apply there yourself.</p>
      </div>

      <div class="panel">
        {panel}
      </div>
    </section>

''' + DOCUMENTS
    page(out, "index.html", "TechScholarPK: scholarships, internships and free courses for tech students", "Scholarships, internships and free IT courses for CS and IT students in Pakistan, with links to every official website.", home)
    page(out, "scholarships.html", "Scholarships for Pakistani tech students | TechScholarPK", "Open scholarships in Pakistan and abroad, checked on their official pages.", listing("Scholarships", "Open programmes in Pakistan and around the world for CS and IT students.", schol))
    page(out, "internships.html", "Internships for Pakistani tech students | TechScholarPK", "Internships for CS and IT students in Pakistan.", listing("Internships", "Remote programmes, research placements and companies in Pakistan.", empty("No internships listed yet", "We will add them here once we have checked them.")))
    page(out, "courses.html", "Free IT courses | TechScholarPK", "Free courses for CS and IT students.", listing("Free courses", "Programming, data, networking and freelancing.", empty("No courses listed yet", "We will add them here once we have checked them.")))
    page(out, "about.html", "About | TechScholarPK", "What TechScholarPK is, how to use it, and how to contact us.", about)
    page(out, "privacy.html", "Privacy policy | TechScholarPK", "How ads, cookies and other services work on TechScholarPK.", privacy)
    page(out, "404.html", "Page not found | TechScholarPK", "This page does not exist.", '''    <div class="wrap page-head">
      <h1>We could not find that page</h1>
      <p class="lead">The link may be old or mistyped. <a href="index.html">Go to the home page</a> to find what you need.</p>
    </div>''')
    if zip_path:
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(p for pattern in WEBSITE_FILES for p in out.glob(pattern)):
                if p.is_file():
                    z.write(p, p.relative_to(out).as_posix())

if __name__ == "__main__":
    build(load(PUBLISHED), zip_path=HERE.parent / "techscholarpk.zip")
    print("Website rebuilt:", SITE)
