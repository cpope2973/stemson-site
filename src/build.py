#!/usr/bin/env python3
"""Builds the Stemson site from src/ into the repo root.
Run: python3 src/build.py   (edit page content below, then rebuild)."""
import re, pathlib
SRC = pathlib.Path(__file__).parent
ROOT = SRC.parent
r = lambda n: (SRC / n).read_text()

SITE = "https://cpope2973.github.io/stemson/"
EMAIL = "hello@stemson.works"

NAV = [("approach.html", "Approach"), ("services.html", "Services"),
       ("gcc.html", "GCC &amp; Middle East"), ("proof.html", "Proof"),
       ("about.html", "About"), ("insights.html", "Insights")]

# old single-page anchors -> new pages
LINKMAP = {'href="#offers"': 'href="services.html#offers"', 'href="#insight"': 'href="approach.html#insight"',
           'href="#approach"': 'href="approach.html#approach"', 'href="#proof"': 'href="proof.html"',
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
        <ul><h5>Stemson</h5><li><a href="approach.html">Approach</a></li><li><a href="services.html">Services</a></li><li><a href="proof.html">Proof</a></li><li><a href="about.html">About</a></li></ul>
        <ul><h5>Where we work</h5><li><a href="index.html#regions">UK &amp; Europe</a></li><li><a href="gcc.html">GCC &amp; Middle East</a></li><li><a href="insights.html">Insights</a></li></ul>
        <ul><h5>Connect</h5><li><a href="partners.html">Partners</a></li><li><a href="giving-back.html">Giving back</a></li><li><a href="contact.html">Contact</a></li><li><a href="https://www.linkedin.com/company/stemson" target="_blank" rel="noopener">LinkedIn</a></li></ul>
      </div>
    </div>
    <div class="legal"><span>© 2027 Stemson. [Registered company details]</span><span>UK · EMEA · GCC</span></div>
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
        lead="Fixed fee. Senior people. A clear recommendation you can take to the board, whether or not you work with us afterwards."):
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
    'Transformation leadership · UK, EMEA &amp; the GCC').replace(
    '<a class="btn btn-ghost" href="#insight">Why isn\'t it landing?</a>',
    '<a class="btn btn-ghost" href="gcc.html">Working in the GCC?</a>')

regions = f'''<section id="regions" class="alt">
  <div class="wrap">
    {head("Where we work", "Two markets. The same stubborn problem.",
          "Whether the platform went live in London or Riyadh, the pattern is the same: the technology works, the outcome doesn't. What differs is the pressure behind it.")}
    <div class="regions reveal">
      <div class="region">
        <div class="eyebrow">UK &amp; Europe</div>
        <h3>Mature estates. Tighter budgets. Louder questions.</h3>
        <p>Platforms that have been live for years, with costs that keep climbing and benefits nobody can quite point to.</p>
        <ul><li>The replace-or-fix debate, usually at renewal time</li><li>A new CIO inheriting someone else's programme</li><li>Partners paid for effort, not outcomes</li><li>Boards and investors asking what they actually got</li></ul>
        <a class="more" href="services.html">How we help →</a>
      </div>
      <div class="region">
        <div class="eyebrow">GCC &amp; Middle East</div>
        <h3>Big ambition. Fast regulation. Thin operating models.</h3>
        <p>National transformation agendas are moving faster than the delivery models meant to land them.</p>
        <ul><li>Platforms bought ahead of the operating model to run them</li><li>AI already in production, without clear ownership</li><li>Data protection and AI rules moving from guidance to audit</li><li>Programmes that end at go-live, where the value should start</li></ul>
        <a class="more" href="gcc.html">Stemson in the GCC →</a>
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

home = home_hero + r("old_problem.html") + regions + r("old_offers.html") + proof_strip + cta()

# ------------------------------------------------------------------ APPROACH
lifecycle = '''<section id="lifecycle" class="alt">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">Beyond go-live</div><h2 style="margin-top:16px">Go-live is where the value starts. Most programmes stop there.</h2></div>
      <p>The usual model funds the deployment, celebrates the launch and moves the team on. The decisions nobody made along the way become the costs you pay for years. We stay engaged across the whole life of the change.</p>
    </div>
    <div class="lifecycle reveal">
      <div class="phase"><div class="dot">i</div><h3>Before go-live</h3>
        <div class="goes"><b>What usually happens</b>Success is defined as "live on time". Nobody writes down what the business should get, or who owns getting it.</div>
        <div class="we"><b>What we do</b>Agree the outcomes and how they'll be measured, name the owner, and make sure the operating model is funded alongside the build.</div></div>
      <div class="phase now"><div class="dot">ii</div><h3>At go-live</h3>
        <div class="goes"><b>What usually happens</b>The programme closes, the partner rolls off and the people who understood the design go with them.</div>
        <div class="we"><b>What we do</b>Hand over to a team that can run it, with adoption, ownership and decision rights in place, not just a support contract.</div></div>
      <div class="phase"><div class="dot">iii</div><h3>After go-live</h3>
        <div class="goes"><b>What usually happens</b>The board asks what it got and receives a slide of adoption metrics. Benefits are promised, never checked.</div>
        <div class="we"><b>What we do</b>Track benefits against the original case, report them at board level, and keep improving until the value is visible.</div></div>
    </div>
  </div>
</section>'''

stages = '''<section id="maturity" class="dark">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">Where are you on the curve?</div><h2 style="margin-top:16px">Five stages. Be honest about which one you're in.</h2></div>
      <p>Every platform journey runs the same way: from a working system to one that runs itself. A Sounding tells you honestly where you are, and what's blocking the next step.</p>
    </div>
    <div class="stages reveal">
      <div class="stage"><div class="bh"><div class="bar"></div></div><span class="n">01</span><h4>Live</h4><p>The platform works. Old workarounds and spreadsheets still sit alongside it.</p></div>
      <div class="stage"><div class="bh"><div class="bar"></div></div><span class="n">02</span><h4>Joined up</h4><p>One front door for IT, HR, finance and facilities, with work handed off cleanly between them.</p></div>
      <div class="stage"><div class="bh"><div class="bar"></div></div><span class="n">03</span><h4>Owned</h4><p>Every service has a named owner, a measure of performance and someone accountable for the result.</p></div>
      <div class="stage"><div class="bh"><div class="bar"></div></div><span class="n">04</span><h4>Intelligent</h4><p>AI triages, routes and summarises at scale, under governance the board can see.</p></div>
      <div class="stage"><div class="bh"><div class="bar"></div></div><span class="n">05</span><h4>Self-running</h4><p>Agents handle routine work end to end. People focus on the exceptions and the decisions.</p></div>
    </div>
    <div class="stages-axis reveal"><span>A working system</span><span>A transformation</span></div>
  </div>
</section>'''

blockers = '''<section id="blockers">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">What blocks the next stage</div><h2 style="margin-top:16px">It's rarely the technology. It's usually one of three things.</h2></div>
      <p>Skip any of these and the next investment, especially in AI, scales the problem rather than the value.</p>
    </div>
    <div class="cards c3 reveal">
      <div class="card"><div class="ic"><svg width="44" height="44"><use href="#i-ownership"/></svg></div><h3>Nobody owns the service layer</h3><p>IT owns the technology. Operations owns the outcomes. Nobody owns the layer in between, where the design decisions and the accountability actually sit.</p><div class="foot">We give it a name and a measure.</div></div>
      <div class="card"><div class="ic"><svg width="44" height="44"><use href="#i-governance"/></svg></div><h3>Data you can't trust</h3><p>Incomplete records, stale knowledge and case data built on workarounds. Put AI on top and it gives the wrong answer faster than anyone can correct it.</p><div class="foot">We tell you if it's fit for the next stage.</div></div>
      <div class="card"><div class="ic"><svg width="44" height="44"><use href="#i-board"/></svg></div><h3>AI you can't defend</h3><p>Most organisations can tell you what AI they run. Few can show who owns it, what it decides and how it's checked. Regulators and boards are starting to ask.</p><div class="foot">We put the governance in before the audit.</div></div>
    </div>
  </div>
</section>'''

approach = (hero("Our approach", 'Change how you run, <em class="brass">not just what you run.</em>',
                 "We look at your change the way a leader who owns the outcome would: people and operating model first, technology last. Then we stay long enough to prove the value landed.")
            + r("old_insight.html") + r("old_approach.html") + lifecycle + stages + blockers + cta())

# ------------------------------------------------------------------ SERVICES
focus = '''<section id="focus" class="alt">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">Focused Soundings</div><h2 style="margin-top:16px">Got a specific question? Point the Sounding at it.</h2></div>
      <p>Same method, same fixed fee, same senior people, aimed at the question that's keeping you up. Each one ends with a clear recommendation and a plan for the next step.</p>
    </div>
    <div class="cards c4 reveal">
      <div class="card"><div class="k">Replace or fix</div><h3>Is the platform the problem?</h3><p>Before you sign a renewal or a replacement business case.</p><ul><li>What's really driving cost and frustration</li><li>What fixing it would take</li><li>An answer the board can act on</li></ul></div>
      <div class="card"><div class="k">AI governance</div><h3>Your AI is live. Can you defend it?</h3><p>For organisations already running AI, or about to.</p><ul><li>What's running, and who owns it</li><li>Gaps against the rules that apply to you</li><li>The controls to put in first</li></ul></div>
      <div class="card"><div class="k">Data foundation</div><h3>Is your data fit for what's next?</h3><p>Before you invest in AI or automation.</p><ul><li>A plain fit-or-not verdict</li><li>The records and knowledge that need work</li><li>Who should own them</li></ul></div>
      <div class="card"><div class="k">Partners &amp; spend</div><h3>Are you paying for effort or outcomes?</h3><p>When partner costs climb and delivery doesn't.</p><ul><li>Where the money is actually going</li><li>How the commercial model rewards activity</li><li>A reset that holds partners to results</li></ul></div>
    </div>
  </div>
</section>'''
services = (hero("Services", 'Diagnose. Advise. <em class="brass">Lead the change.</em>',
                 "Three ways to work with us, in the order most clients use them. Start small with a Sounding, and go further only when the evidence says it's worth it.")
            + r("old_offers.html").replace('<section class="offers" id="offers">', '<section class="offers" id="offers" style="padding-top:96px">')
            + focus + r("old_who.html") + cta())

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
  </div>
</section>'''

gcc_sectors = '''<section id="sectors">
  <div class="wrap">
    <div class="section-head reveal">
      <div><div class="eyebrow">Who we work with in the region</div><h2 style="margin-top:16px">Built for the organisations carrying the ambition.</h2></div>
      <p>The same approach, adapted to the realities of each sector: its regulators, its operational technology and its procurement culture.</p>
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
      <p><strong>Outcomes agreed up front.</strong> Before anything is scoped, you'll know what success looks like and how it'll be measured. No deferred definitions.</p>
      <p><strong>Honest, even when it's awkward.</strong> We'll tell you what's achievable and what isn't. If there's a better path than the one you're on, we'll say so.</p>
    </div>
  </div>
</section>'''

gcc = (hero("GCC &amp; the Middle East", 'Big ambition. <em class="brass">Real accountability.</em>',
            "Across the Gulf, national transformation agendas are moving faster than the delivery models meant to land them. Platforms are bought, programmes go live, and the value stalls. We help leaders close the gap between what was promised and what the organisation actually gets.",
            '<div class="ctas" style="display:flex;gap:14px;flex-wrap:wrap;margin-top:34px"><a class="btn btn-brass" href="contact.html">Talk to us <span class="arrow">→</span></a><a class="btn btn-ghost" href="#regulation">The regulatory picture</a></div>')
       + gcc_stats + gcc_gap + gcc_regs + gcc_qs + gcc_sectors + gcc_how
       + cta("Start with a Sounding", "Find out where your programme really stands, in under two weeks.",
             "A fixed-fee read on ownership, data and AI governance, and what to change first. Senior people, a clear recommendation, whether or not you work with us afterwards."))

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
      <div class="trait"><h3>Rooted. <em>Not parochial.</em></h3><p>Built on experience in the UK, Europe and the Gulf, and honest about what travels and what doesn't.</p></div>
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
     "Stemson turns technology investment into business outcomes that are adopted, owned and run well. Transformation leadership and C-suite advisory across the UK, EMEA and the GCC.", home),
    ("approach.html", "Our approach — Stemson", "People and operating model first, technology last, and engaged beyond go-live until the value is visible.", approach),
    ("services.html", "Services — Stemson", "Stemson Sounding, Helm and Refit: diagnose, advise and lead the change. Plus focused Soundings on AI governance, data and partner spend.", services),
    ("gcc.html", "GCC & Middle East — Stemson", "Transformation leadership for the Gulf: closing the gap between national ambition, AI and data regulation, and platform value.", gcc),
    ("proof.html", "Proof — Stemson", "Real stories from programmes we've led, owned and rescued.", proof),
    ("about.html", "About — Stemson", "Why Stemson, how we show up, the story behind our name and the people you'll work with.", about),
    ("insights.html", "Insights — Stemson", "Points of view on transformation, operating models and AI from people who've run them.", insights),
    ("partners.html", "For partners — Stemson", "We lead and advise. We don't compete for the build.", partners_body),
    ("giving-back.html", "Giving back — Stemson Slipway", "Stemson Slipway helps young people out of work, education or training take their first step into technology careers.", body_of("giving-back")),
    ("contact.html", "Talk to us — Stemson", "Tell us what's going on. We reply within one working day.", body_of("contact"), r("old_contact_scripts.html")),
]

if __name__ == "__main__":
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets/site.css").write_text(r("base.css") + "\n" + r("new.css"))
    (ROOT / "assets/site.js").write_text(r("site.js"))
    for p in PAGES:
        fname, title, desc, body = p[:4]
        js = p[4] if len(p) > 4 else ""
        (ROOT / fname).write_text(page(fname, title, desc, body, extra_js=js))
        print("built", fname)
