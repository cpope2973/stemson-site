#!/usr/bin/env python3
"""Builds the Stemson site from src/ into the repo root.
Run: python3 src/build.py   (edit page content below, then rebuild)."""
import re, pathlib
SRC = pathlib.Path(__file__).parent
ROOT = SRC.parent
r = lambda n: (SRC / n).read_text()

SITE = "https://cpope2973.github.io/stemson-site/"
EMAIL = "hello@stemson.works"

NAV = [("services.html", "Services"), ("vertex.html", "Vertex Framework"),
       ("where-we-work.html", "Where we work"), ("proof.html", "Proof"),
       ("insights.html", "Insights"), ("about.html", "About")]

# old single-page anchors -> new pages
LINKMAP = {'href="#offers"': 'href="services.html#offers"', 'href="#insight"': 'href="vertex.html#insight"',
           'href="#approach"': 'href="vertex.html"', 'href="#proof"': 'href="proof.html"',
           'href="#people"': 'href="about.html#people"', 'href="#why"': 'href="about.html#why"',
           'href="#problem"': 'href="index.html#problem"', 'href="#contact"': 'href="contact.html"',
           'href="index.html#start"': 'href="services.html#offers"'}

def fix(html):
    for a, b in LINKMAP.items():
        html = html.replace(a, b)
    return html

def header(active):
    items = "\n".join(
        f'        <li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<header id="top">
  <div class="wrap nav">
    <a class="logo" href="index.html" aria-label="Stemson home">
      <svg width="26" height="32" style="color:#F2EFE9"><use href="#i-stem"/></svg>
      <span class="word">STEMSON</span>
    </a>
    <nav>
      <ul id="menu">
{items}
        <li><a class="btn btn-brass" href="contact.html"{" aria-current=\"page\"" if active == "contact.html" else ""}>Talk to us</a></li>
      </ul>
    </nav>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false" id="menuBtn">
      <svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 8h20M3 13h20M3 18h20"/></svg>
    </button>
  </div>
</header>'''

FOOTER = f'''<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="logo" href="index.html" aria-label="Stemson home">
          <svg width="22" height="27" style="color:#F2EFE9"><use href="#i-stem"/></svg>
          <span class="word" style="font-size:18px">STEMSON</span>
        </a>
        <div class="tagline">We've sat in the chair.</div>
      </div>
      <div class="foot-links">
        <ul><h5>Stemson</h5><li><a href="services.html">Services</a></li><li><a href="vertex.html">Vertex Framework™</a></li><li><a href="proof.html">Proof</a></li><li><a href="about.html">About</a></li></ul>
        <ul><h5>Where we work</h5><li><a href="gcc.html">GCC &amp; Middle East</a></li><li><a href="uk-europe.html">UK &amp; Europe</a></li><li><a href="insights.html">Insights</a></li></ul>
        <ul><h5>Connect</h5><li><a href="partners.html">Partners</a></li><li><a href="giving-back.html">Giving back</a></li><li><a href="contact.html">Contact</a></li><li><a href="https://www.linkedin.com/company/stemson" target="_blank" rel="noopener">LinkedIn</a></li></ul>
      </div>
    </div>
    <div class="legal"><span>© 2027 Stemson. [Registered company details] · Vertex Framework™ is a trademark of Stemson.</span><span>GCC · UK · EMEA</span></div>
  </div>
</footer>'''

def page(fname, title, desc, body, active=None, extra_js=""):
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<!-- Pre-launch: remove the robots line on launch day -->
<meta name="robots" content="noindex, nofollow">
{r("fav.txt")}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Stemson">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{"" if fname == "index.html" else fname}">
<meta property="og:image" content="{SITE}assets/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
{r("sprite.svg")}
{header(active or fname)}
<main>
{fix(body)}
</main>
{FOOTER}
<script src="assets/site.js"></script>
{extra_js}
</body>
</html>
'''

STEM_ART = '''<svg class="hero-art-sm" viewBox="0 0 520 360" fill="none" aria-hidden="true">
    <path d="M220 340C300 310 380 200 420 20" stroke="#F2EFE9" stroke-opacity=".5" stroke-width="10" stroke-linecap="round"/>
    <path d="M190 330C268 296 340 196 374 30" stroke="#B08D57" stroke-width="3.5" stroke-linecap="round"/>
  </svg>'''

def hero(eyebrow, h1, lead, extra=""):
    return f'''<section class="hero page-hero">
  {STEM_ART}
  <div class="wrap">
    <div class="eyebrow">{eyebrow}</div>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    {extra}
  </div>
</section>'''

def cta(eyebrow="Start with a Sounding",
        h2="In under two weeks, we'll tell you why the value isn't landing, and what to change first.",
        lead="Senior people. A clear recommendation you can take to the board, whether or not you work with us afterwards."):
    return f'''<section class="contact" id="contact">
  <svg class="bg-art" viewBox="0 0 520 360" fill="none" aria-hidden="true">
    <path d="M220 340C300 310 380 200 420 20" stroke="#F2EFE9" stroke-opacity=".5" stroke-width="10" stroke-linecap="round"/>
    <path d="M190 330C268 296 340 196 374 30" stroke="#B08D57" stroke-width="3.5" stroke-linecap="round"/>
  </svg>
  <div class="wrap reveal">
    <div class="eyebrow">{eyebrow}</div>
    <h2 style="margin-top:18px">{h2}</h2>
    <p class="lead">{lead}</p>
    <div class="ctas">
      <a class="btn btn-brass" href="contact.html">Talk to us <span class="arrow">→</span></a>
      <span class="addr">or email <b>{EMAIL}</b></span>
    </div>
  </div>
</section>'''

def head(eyebrow, h2, p):
    return f'''<div class="section-head reveal">
      <div><div class="eyebrow">{eyebrow}</div><h2 style="margin-top:16px">{h2}</h2></div>
      <p>{p}</p>
    </div>'''

# ------------------------------------------------------------------ HOME
home_hero = r("old_hero.html").replace(
    'ServiceNow &amp; enterprise platforms · EMEA &amp; GCC',
    'Transformation leadership · GCC, UK &amp; EMEA').replace(
    '<a class="btn btn-ghost" href="#insight">Why isn\'t it landing?</a>',
    '<a class="btn btn-ghost" href="where-we-work.html">Where we work</a>')

regions = f'''<section id="regions" class="alt">
  <div class="wrap">
    {head("Where we work", "Two markets. The same stubborn problem.",
          "Whether the platform went live in London or Riyadh, the pattern is the same: the technology works, the outcome doesn't. What differs is the pressure behind it.")}
    <div class="regions reveal">
      <div class="region region-dark">
        <div class="eyebrow">GCC &amp; Middle East</div>
        <h3>Big ambition. Fast regulation. Thin operating models.</h3>
        <p>National transformation agendas are moving faster than the delivery models meant to land them.</p>
        <ul><li>Platforms bought ahead of the operating model to run them</li><li>AI already in production, without clear ownership</li><li>Data protection and AI rules moving from guidance to audit</li><li>Programmes that end at go-live, where the value should start</li></ul>
        <a class="more" href="gcc.html">Stemson in the GCC →</a>
      </div>
      <div class="region">
        <div class="eyebrow">UK &amp; Europe</div>
        <h3>Mature estates. Tighter budgets. Louder questions.</h3>
        <p>Platforms that have been live for years, with costs that keep climbing and benefits nobody can quite point to.</p>
        <ul><li>The replace-or-fix debate, usually at renewal time</li><li>A new CIO inheriting someone else's programme</li><li>Partners paid for effort, not outcomes</li><li>Boards and investors asking what they actually got</li></ul>
        <a class="more" href="uk-europe.html">Stemson in the UK &amp; Europe →</a>
      </div>
    </div>
  </div>
</section>'''

proof_strip = '''<section id="proof-strip">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">Lessons from the chair</div><h2 style="margin-top:16px">Proof, not adjectives.</h2></div>
      <p>Real outcomes from programmes we've led, owned and rescued. Client names are shared only with permission.</p>
    </div>
    <div class="proof-strip reveal">
      <a href="proof.html#p1"><b>10 days</b><span>Idea to value, down from 6–8 weeks</span><small>Global top-50 services &amp; technology provider</small></a>
      <a href="proof.html#p2"><b>2,000+</b><span>Hours a week handed back to the business</span><small>Fortune 500 logistics company</small></a>
      <a href="proof.html#p3"><b>’000s</b><span>SharePoint portals replaced by one employee experience</span><small>Global top-10 IT services provider</small></a>
    </div>
    <a class="link-more reveal" href="proof.html">Read the stories →</a>
  </div>
</section>'''


exec((SRC / "vertex_block.py").read_text())
home = home_hero + r("old_problem.html") + framework_band + offers_v + proof_strip + cta()
where = (hero("Where we work", 'The GCC, UK <em class="brass">and wider EMEA.</em>',
              "We work wherever leaders are carrying a technology programme that hasn't delivered yet. Most of our work is in the GCC, UK and wider EMEA, and the same Vertex Framework™ runs underneath all of it.")
         + regions.replace('<section id="regions" class="alt">', '<section id="regions">').replace('<div class="eyebrow">Where we work</div>', '<div class="eyebrow">Two markets</div>', 1) + cta())

# ------------------------------------------------------------------ GCC
gcc_stats = '''<section class="stat-band">
  <div class="wrap reveal">
    <div class="eyebrow label">The context</div>
    <div class="stats3">
      <div><b>$59bn</b><span>Middle East digital transformation spend in 2025, heading for $146bn by 2031</span></div>
      <div><b>34%</b><span>Saudi Arabia's share of that regional spend in 2025</span></div>
      <div><b>68%</b><span>of ServiceNow applications bought globally still not deployed after 180 days</span></div>
    </div>
    <p class="sources">Sources: Mordor Intelligence, Middle East Digital Transformation Market (2026); ServiceNow data cited by Capgemini, "Bridging the gap between ServiceNow potential and reality" (2026).</p>
  </div>
</section>'''

gcc_gap = '''<section id="gap">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">The gap</div><h2 style="margin-top:16px">The platform promised a transformation. Most organisations got a system.</h2></div>
      <p>The money is real and so is the ambition. But the way these programmes are bought and delivered hasn't caught up with the scale of what's being asked of them.</p>
    </div>
    <div class="cards c3 reveal">
      <div class="card"><div class="n">i.</div><h3>Delivery spread too thin</h3><p>The big partners run many clients, platforms and priorities at once. That gives them scale, and it costs you consistency. The constraint is rarely the technology. It's how it gets delivered.</p></div>
      <div class="card"><div class="n">ii.</div><h3>Ambition outpacing the model</h3><p>National agendas are raising the pace and the stakes every year. Delivery approaches built for slower markets leave a gap between strategic intent and what actually lands.</p></div>
      <div class="card"><div class="n">iii.</div><h3>Bought to go live, not to run</h3><p>Programmes are procured to reach go-live. The operating model that should run the platform afterwards is left unfunded, so value stalls just when it should start compounding.</p></div>
    </div>
  </div>
</section>'''

gcc_regs = '''<section id="regulation" class="alt">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">Regulation</div><h2 style="margin-top:16px">The rules are moving from guidance to audit.</h2></div>
      <p>Data protection and AI rules across the Gulf now carry real legal force, at different levels and in different places. When a regulator or the board asks for evidence, a working system isn't the answer. A documented, owned and risk-assessed one is.</p>
    </div>
    <div class="regs reveal">
      <div class="reg"><span class="where">Saudi Arabia</span><h4>Personal Data Protection Law (PDPL)</h4><p>Obligations for how personal data is processed, assessed and evidenced, including when AI is doing the processing.</p></div>
      <div class="reg"><span class="where">UAE · DIFC</span><h4>DIFC Data Protection Regulation 10</h4><p>Rules for personal data processed by autonomous and semi-autonomous systems inside the financial centre.</p></div>
      <div class="reg"><span class="where">Qatar</span><h4>Qatar Central Bank requirements</h4><p>Governance expectations for financial institutions using AI in customer-facing and operational systems.</p></div>
      <div class="reg"><span class="where">UAE · Dubai</span><h4>Dubai AI Seal</h4><p>Dubai's certification for trusted AI, increasingly part of how government entities choose who to work with.</p></div>
    </div>
    <p class="note reveal">We're not lawyers, and we'll always bring yours in. What we do is make sure the evidence exists before anyone asks for it.</p>
  </div>
</section>'''

gcc_qs = '''<section id="ai-questions" class="dark">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">AI governance</div><h2 style="margin-top:16px">Five questions your board will ask about AI.</h2></div>
      <p>Most organisations can answer the first one. Very few can answer all five. The gap is usually governance that arrives after the AI is already live.</p>
    </div>
    <ol class="qs reveal">
      <li><h4>Who owns it?</h4><p>Every AI asset needs a named owner and a risk assessment before it reaches production, not after something goes wrong.</p></li>
      <li><h4>What does it decide?</h4><p>When an agent detects, decides and acts without a person in the loop, every action has to trace back to someone accountable.</p></li>
      <li><h4>Is the data under it any good?</h4><p>AI rarely fails because the model is wrong. It fails because the data underneath it is incomplete, stale or built on workarounds.</p></li>
      <li><h4>Could you show a regulator today?</h4><p>Policies on paper aren't evidence. An inventory, assessments and an audit trail are.</p></li>
      <li><h4>Who's watching it after go-live?</h4><p>Governance has to run for the life of the AI, with regular reporting, not just a sign-off at launch.</p></li>
    </ol>
    <a class="link-more reveal" href="vertex.html#practices" style="color:var(--brass-light)">How AI Control works →</a>
  </div>
</section>'''

gcc_sectors = '''<section id="sectors">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">Operational Intelligence</div><h2 style="margin-top:16px">Built for the organisations carrying the ambition.</h2></div>
      <p>The Vertex Framework™, configured for the realities of each sector: its regulators, its operational technology and its procurement culture.</p>
    </div>
    <div class="cards c3 reveal">
      <div class="card"><div class="k">Government &amp; smart infrastructure</div><h3>Citizen services that join up</h3><p>Digital government and connected infrastructure programmes that need services, data and IoT to work as one, with data sovereignty built in from day one.</p></div>
      <div class="card"><div class="k">Financial services &amp; regulators</div><h3>AI inside the rules</h3><p>Banks, insurers and regulators working under data residency mandates, who need to use AI without stepping outside their compliance obligations.</p></div>
      <div class="card"><div class="k">Energy, industrial &amp; manufacturing</div><h3>Where IT meets OT</h3><p>Operations where plant systems, sensors and enterprise platforms have to behave as one governed system, from the asset to the boardroom.</p></div>
    </div>
  </div>
</section>'''

gcc_how = '''<section id="how-gcc" class="alt">
  <div class="wrap two-col">
    <div class="reveal"><div class="eyebrow">How we work here</div>
      <p class="pull" style="margin-top:18px">Platform value compounds after go-live. Staying for that part is the difference between a system and a transformation.<small>Why we stay engaged beyond launch</small></p></div>
    <div class="prose reveal">
      <p><strong>Senior people, in the room.</strong> The people who scope the work do the work. No pyramid, no juniors learning on your programme.</p>
      <p><strong>Independent of the build.</strong> We lead and advise. We don't compete for the implementation, so our advice is on your side, and we work alongside your systems integrator and regional partners rather than against them.</p>
      <p><strong>One governed method.</strong> Every engagement runs on the Vertex Framework™, designed for the scale and regulatory pressure of GCC enterprise.</p>
      <p><strong>Outcomes agreed up front.</strong> Before anything is scoped, you'll know what success looks like and how it'll be measured. No deferred definitions.</p>
      <p><strong>Honest, even when it's awkward.</strong> We'll tell you what's achievable and what isn't. If there's a better path than the one you're on, we'll say so.</p>
    </div>
  </div>
</section>'''

gcc = (hero("GCC &amp; the Middle East", 'Big ambition. <em class="brass">Real accountability.</em>',
            "Across the Gulf, national transformation agendas are moving faster than the delivery models meant to land them. Platforms are bought, programmes go live, and the value stalls. We help leaders close the gap between what was promised and what the organisation actually gets, using the Vertex Framework™, built for GCC enterprise scale.",
            '<div class="ctas" style="display:flex;gap:14px;flex-wrap:wrap;margin-top:34px"><a class="btn btn-brass" href="contact.html">Talk to us <span class="arrow">→</span></a><a class="btn btn-ghost" href="#regulation">The regulatory picture</a></div>')
       + gcc_stats + gcc_regs + gcc_qs + gcc_sectors + gcc_how
       + cta("Start with a Sounding", "Find out where you sit on the Vertex maturity curve, in under two weeks.",
             "A clear read on ownership, data and AI governance, and what to change first. Senior people, a clear recommendation, whether or not you work with us afterwards."))

exec((SRC / "uk_block.py").read_text())

# ------------------------------------------------------------------ PROOF
proof_sec = r("old_proof.html").replace('<section id="proof" style="padding-top:0">', '<section id="proof">')
for i in (1, 2, 3):
    proof_sec = proof_sec.replace('<div class="proof real">', f'<div class="proof real" id="p{i}">', 1)
proof_sec = re.sub(r'<div class="section-head reveal">[\s\S]*?</div>\s*</div>\s*(?=<div class="proof-grid)', '', proof_sec, count=1)
proof = (hero("Lessons from the chair", 'Proof, <em class="brass">not adjectives.</em>',
              "Real stories from programmes we've led, owned and rescued. Client names are shared only with permission, and every number here happened.")
         + proof_sec + cta())

# ------------------------------------------------------------------ ABOUT
traits = '''<section id="traits">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">How we show up</div><h2 style="margin-top:16px">Four things you can hold us to.</h2></div>
      <p>The way we work matters as much as what we know. These are the standards we hold ourselves to in every room.</p>
    </div>
    <div class="traits reveal">
      <div class="trait"><h3>Direct. <em>Not blunt.</em></h3><p>We say what's true, including what you'd rather not hear, and we say it with care.</p></div>
      <div class="trait"><h3>Senior. <em>Not distant.</em></h3><p>Experienced leaders who roll their sleeves up, not partners who appear at the readout.</p></div>
      <div class="trait"><h3>Independent. <em>Not detached.</em></h3><p>No build to sell, so our advice is on your side. But we care about the result as if it were ours.</p></div>
      <div class="trait"><h3>Rooted. <em>Not parochial.</em></h3><p>Built on experience in the GCC, UK and wider EMEA, and honest about what travels and what doesn't.</p></div>
    </div>
  </div>
</section>'''
story = r("old_story.html").replace('id="story"', 'id="name"')
about = (hero("About Stemson", 'We\'ve sat <em class="brass">in the chair.</em>',
              "We've owned these programmes, carried the risk and answered to the board for the results. That's why we lead with outcomes, not frameworks, and why we stay until the change sticks.")
         + r("old_why.html") + traits + story + r("old_people.html") + cta())

# ------------------------------------------------------------------ INSIGHTS
arts = [("Execution", "Go-live is where the value starts", "Why programmes stop at the moment platform value should start compounding, and how to fund the operating model alongside the build."),
        ("Operating model", "The service layer nobody owns", "IT owns the technology, operations owns the outcomes. The layer in between is where accountability goes missing, and AI makes that impossible to ignore."),
        ("AI governance", "Your AI is live. Can you defend it?", "The five questions every board should be able to answer about the AI already running in their organisation."),
        ("GCC", "The Gulf regulatory picture, in plain English", "PDPL, DIFC, QCB and the Dubai AI Seal: what's already in force, what it means for your platform, and where to start."),
        ("Replace or fix", "The most expensive question in enterprise technology", "Why replacement is usually the expensive answer to the wrong question, and how to tell when it isn't."),
        ("Leadership", "What the board actually needs from a transformation update", "Fewer adoption dashboards, more evidence of value. A simple structure for reporting that boards trust.")]
grid = "\n".join(f'<article class="article"><div class="meta">{k} · <span class="soon">Coming soon</span></div><h3>{t}</h3><p>{d}</p></article>' for k, t, d in arts)
insights = (hero("Insights", 'Thinking from <em class="brass">the chair.</em>',
                 "Points of view on transformation, operating models and AI, written by people who've run them. One idea per piece, no fluff.")
            + f'''<section id="articles"><div class="wrap"><div class="insights-grid reveal">{grid}</div>
<p class="note reveal" style="margin-top:40px">Want these when they land? Follow <a href="https://www.linkedin.com/company/stemson" target="_blank" rel="noopener" style="color:var(--brass)">Stemson on LinkedIn</a>.</p></div></section>'''
            + cta("Rather talk it through?", "Every piece starts with a conversation we've had with a leader like you.", "If one of these questions is live for you, we'd rather hear about it directly."))

# ------------------------------------------------------------------ carry-over pages
def body_of(name):
    b = r(f"old_{name}_body.html")
    b = re.sub(r'\s*<a class="back-link"[^>]*>[\s\S]*?</a>', '', b)
    return b

partners_body = body_of("partners").replace(
    '<h4>Complementary boutiques</h4>',
    '<h4>Regional partners in the GCC</h4><p>Local delivery partners we work alongside, so clients get regional presence and independent senior leadership in the same programme.</p></div>\n      <div class="partner"><h4>Complementary boutiques</h4>', 1) if '<h4>Complementary boutiques</h4>' in r("old_partners_body.html") else body_of("partners")

PAGES = [
    ("index.html", "Stemson — We've sat in the chair",
     "Stemson turns technology investment into business outcomes that are adopted, owned and run well. Transformation leadership and C-suite advisory across the GCC, UK and wider EMEA.", home),
    ("vertex.html", "The Vertex Framework™ — Stemson", "The Vertex Framework™: Stemson's governed method for turning technology investment into measurable outcomes. Three practices, a five-stage maturity model, and accountability beyond go-live.", vertex),
    ("services.html", "Services — Stemson", "Stemson Sounding, Helm and Refit: diagnose, advise and lead the change. Plus focused Soundings on AI governance, data and partner spend.", services),
    ("where-we-work.html", "Where we work — Stemson", "Stemson works across the GCC, UK and wider EMEA: the same stubborn problem in two very different markets.", where),
    ("uk-europe.html", "UK & Europe — Stemson", "Transformation leadership for the UK and Europe: proving value from mature platforms, meeting resilience and AI rules, and answering the replace-or-fix question with evidence.", uk),
    ("gcc.html", "GCC & Middle East — Stemson", "Transformation leadership for the Gulf: closing the gap between national ambition, AI and data regulation, and platform value.", gcc),
    ("proof.html", "Proof — Stemson", "Real stories from programmes we've led, owned and rescued.", proof),
    ("about.html", "About — Stemson", "Why Stemson, how we show up, the story behind our name and the people you'll work with.", about),
    ("insights.html", "Insights — Stemson", "Points of view on transformation, operating models and AI from people who've run them.", insights),
    ("partners.html", "For partners — Stemson", "We lead and advise. We don't compete for the build.", partners_body),
    ("giving-back.html", "Giving back — Stemson Slipway", "Stemson Slipway helps young people out of work, education or training take their first step into technology careers.", body_of("giving-back")),
    ("contact.html", "Talk to us — Stemson", "Tell us what's going on. We reply within one working day.", body_of("contact"), r("old_contact_scripts.html")),
]

ACTIVE = {"gcc.html": "where-we-work.html", "uk-europe.html": "where-we-work.html"}

if __name__ == "__main__":
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets/site.css").write_text(r("base.css") + "\n" + r("new.css"))
    (ROOT / "assets/site.js").write_text(r("site.js"))
    for p in PAGES:
        fname, title, desc, body = p[:4]
        js = p[4] if len(p) > 4 else ""
        (ROOT / fname).write_text(page(fname, title, desc, body, active=ACTIVE.get(fname), extra_js=js))
        print("built", fname)
