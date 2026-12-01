#!/usr/bin/env python3
"""Builds the Elevate preview pages under site/preview/elevate-content-marketing/ from sources.json.
Run from the repository root:  python3 research/elevate-content-marketing/build-preview.py
Every page gets: noindex, the unofficial notice with a link to their real site, and the 14 link-preview tags.
"""
import json, html, os
ROOT = 'site/preview/elevate-content-marketing'
HOST = 'https://showcase.sites.cells.sovereignweb.site'
BASE = '/preview/elevate-content-marketing/'
REAL = 'https://www.elevatecontentmarketing.com/'
CARD = HOST + '/assets/share/card-1200x630.jpg'
SRC = json.load(open('research/elevate-content-marketing/sources.json'))['facts']
e = html.escape

NOTICE = (f'<div class="notice" role="note"><strong>Not the official website of Elevate Content Marketing.</strong> '
          f'Made by Sovereign Website from public information. Their real site is '
          f'<a href="{REAL}">elevatecontentmarketing.com</a>.</div>')

NAV = [('', 'Overview'), ('story/', 'Story'), ('directions/', 'Design directions'), ('before-after/', 'Before and after'),
       ('asks/', "What we'd need"), ('sources/', 'Sources')]

def page(path, title, desc, body):
    url = HOST + BASE + path
    t = e(f'{title}: Elevate showcase preview')
    d = e(desc)
    nav = ''.join(f'<a href="{BASE}{p}"{" aria-current=\"page\"" if p == path else ""}>{e(n)}</a>' for p, n in NAV)
    out = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Showcase sites">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{CARD}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Showcase sites">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{CARD}">
<link rel="canonical" href="{url}">
<link rel="stylesheet" href="{BASE}preview.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header>
{NOTICE}
<div class="bar"><span class="crumb">Showcase cell preview, for Dinis: Elevate Content Marketing</span>
<nav aria-label="Preview pages">{nav}</nav></div>
</header>
<main id="main">
{body}
</main>
<footer><p>A working preview by the Showcase cell (b.showcase), drafted 1 December 2026 from public sources only. Each fact is on the <a href="{BASE}sources/">sources page</a> with the date it was read. Not indexed by search engines. <a href="/">Showcase sites</a></p></footer>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, path), exist_ok=True)
    open(os.path.join(ROOT, path, 'index.html'), 'w').write(out)

def src(i):
    return f'<a class="src" href="{BASE}sources/#{i}">{i}</a>'

# Overview
page('', 'Overview', 'Working preview of the Elevate Content Marketing showcase site: story, design directions, before and after, and asks.', f'''
<h1>Elevate Content Marketing: showcase preview</h1>
<p class="lede">Where the showcase site for Elevate stands, for Dinis to review before it is built in its own repository.</p>
<ul class="cards">
<li><a href="{BASE}story/"><strong>Story</strong><span>The lead line, three proofs, the call to action and the page plan.</span></a></li>
<li><a href="{BASE}directions/"><strong>Design directions</strong><span>Four directions side by side. Pick one.</span></a></li>
<li><a href="{BASE}before-after/"><strong>Before and after</strong><span>Their current site's gaps beside what the new one does, fairly.</span></a></li>
<li><a href="{BASE}asks/"><strong>What we'd need from you</strong><span>Nine short asks for the meeting.</span></a></li>
<li><a href="{BASE}sources/"><strong>Sources</strong><span>{len(SRC)} public sources, each with its URL and the date read.</span></a></li>
</ul>
<h2>Waiting on</h2>
<ul>
<li>The meeting date, which sets the timeline.</li>
<li>Push access to the site repository, SovereignWebsite/Site__Company__Elevate-Content-Marketing, where the chosen direction will be built.</li>
<li>Your pick of a design direction.</li>
</ul>
''')

# Story
page('story/', 'Story', 'The story for the Elevate showcase site: senior content people, big-agency pedigree, none of the overhead.', f'''
<h1>The story</h1>
<p class="big">Senior content people, big-agency pedigree, none of the overhead.</p>
<p class="lede">In their own words: "agile, proven expertise and award-winning creative capability, to elevate the team you already have in place." {src('S03')}</p>
<h2>Three proofs</h2>
<ol class="proofs">
<li><strong>The pedigree, in the partners' own account.</strong> David Roberts and Chris Parker first worked together as Editor in Chief and Creative Director at John Brown Media {src('S05')}. Georgia Gallone headed a global content team for Unilever across more than 10 countries, with David {src('S07')}. On the site these are "brands from the partners' careers", never Elevate case studies, and never with logos.</li>
<li><strong>What clients say.</strong> Sappi Europe {src('S13')} {src('S15')} and Digital Science {src('S14')} speak about Elevate itself in testimonials on Elevate's site. Simon Linacre's title goes in the past tense {src('S27')}.</li>
<li><strong>The model.</strong> Three partners and "a rich, on-demand pool of superb writers, illustrators, video makers and motion graphic designers" {src('S09')}, in London and Lisbon {src('S01')}.</li>
</ol>
<h2>Call to action</h2>
<p>"Talk to the partners", linking to their official site, whose only contact route is a form {src('S24')}. We publish no contact details.</p>
<h2>Pages</h2>
<ol>
<li>Home: lead line, the three proofs, the call to action.</li>
<li>The partners: three cards, only what their site says.</li>
<li>Brands from the partners' careers: grouped by who and when, as their site tells it.</li>
<li>What clients say: the three business testimonials, short, attributed as published.</li>
<li>How we work: elevate your team, your content, your brand; the on-demand pool; two cities.</li>
<li>Sources, and About this site (who made it, the safeguards, how to ask for removal).</li>
</ol>
<h2>Left out on purpose</h2>
<ul>
<li>The testimonial from a private individual, until she and Elevate agree.</li>
<li>Their "elevate_" wordmark styling and any logo: we write the name in plain type.</li>
<li>"Award-winning" except as their own quoted claim, until they name an award.</li>
<li>Any founding date, company number or year we cannot source.</li>
</ul>
''')

# Directions
DIRS = [
  ('a', 'Editorial', 'A magazine cover. Serif headlines, cream paper, a contents list for the proofs. It speaks to where the partners started: making magazines and content for big brands.',
   'Warm, credible, unmistakably "content people". Risk: can feel print-first if the type is too delicate.', ['#f4efe6', '#1f1b16', '#9b3d2a']),
  ('b', 'Two cities', 'London and Lisbon as the frame. A split hero, river-at-dusk blues against a warm clay accent, the two city names as a quiet rhythm through the page.',
   'Memorable and particular to them; makes the second base a feature. Risk: must not turn into a travel brochure.', ['#13293d', '#f6f1ea', '#c8643b']),
  ('c', 'Lean studio', 'Stark and fast. Black, white and one signal colour, very large type, the lead line doing all the work. Three partners, two cities, one pool of specialists.',
   'Says "none of the overhead" by being visibly lean. Risk: colder; testimonials need room to soften it.', ['#ffffff', '#111111', '#2f5bd3']),
  ('d', 'People first', 'The three partners up top, then what clients say. Soft neutrals, rounded cards, plenty of white space. The pedigree follows the people.',
   'Closest to how they sell: a "small but mighty trio". Risk: with no published photos, the cards must carry it with words alone.', ['#f7f5f2', '#2a2a2a', '#4c7a64']),
]
cards = ''
for k, name, what, why, sw in DIRS:
    swatches = ''.join(f'<span class="sw" style="background:{c}" title="{c}"></span>' for c in sw)
    cards += f'''<article class="dir">
<h2>{k.upper()}. {e(name)}</h2>
<div class="mock m-{k}" role="img" aria-label="Sketch of direction {k.upper()}: the home page first screen">
<p class="m-kicker">Elevate Content Marketing</p>
<p class="m-head">Senior content people, big-agency pedigree, none of the overhead.</p>
<p class="m-sub">{'London and Lisbon' if k == 'b' else 'Three partners. An on-demand pool of specialists.'}</p>
<p class="m-cta"><span>Talk to the partners</span></p>
</div>
<div class="swatches" aria-hidden="true">{swatches}</div>
<p>{e(what)}</p>
<p class="why">{e(why)}</p>
</article>
'''
page('directions/', 'Design directions', 'Four design directions for the Elevate showcase site, side by side, for Dinis to choose one.', f'''
<h1>Four design directions</h1>
<p class="lede">The same lead line in four directions. Each is a sketch of the home page's first screen. Pick one (or say what to mix) and it gets built in the site repository. None uses Elevate's logo or wordmark; the name is in plain type.</p>
<div class="dirs">
{cards}</div>
''')

# Before and after
ROWS = [
  ('Page title and preview', 'The browser tab and link previews read the template\'s "Your Title Here"; the meta description is empty.', 'S23', 'A title and description that say who they are, and a link preview card.'),
  ('Structure', 'One long page; the strong copy is all there, in one scroll.', 'S10', 'Short pages for the partners, the pedigree, clients and how they work, so each can be linked and shared.'),
  ('The pedigree', 'The big brand names sit inside a paragraph about the partners\' careers.', 'S05', 'Grouped by who and when, and labelled honestly as the partners\' earlier careers.'),
  ('Proof', 'Four testimonials, undated, one with a title that has since changed.', 'S27', 'Business testimonials with organisation and role as published, and the date read.'),
  ('Blog', 'The blog section still holds the template\'s sample posts.', 'S10', 'Left out until there is something to publish; the asks page invites case studies.'),
  ('Contact', 'A form only; no email, LinkedIn or social link.', 'S24', 'The same: we point to their form. Adding LinkedIn links is one of the asks.'),
  ('Footer', 'The web designer\'s credit link is missing a "w", so it does not open.', 'S25', 'Not applicable to our site; a one-character fix on theirs.'),
  ('Sources', 'None needed on their own site.', 'S23', 'Every fact linked to its public source, because this site is made by someone else.'),
]
rows = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)} {src(s)}</td><td>{e(c)}</td></tr>' for a, b, s, c in ROWS)
page('before-after/', 'Before and after', 'Elevate Content Marketing\'s current site beside the showcase site, fairly and point by point.', f'''
<h1>Before and after</h1>
<p class="lede">Their current site has strong, confident copy. What it lacks is structure and proof that a reader can follow. This page sets each gap beside what the showcase site does, read on 1 December 2026.</p>
<div class="tablewrap"><table>
<caption>Their site today, and the showcase site</caption>
<thead><tr><th scope="col">Point</th><th scope="col">Today</th><th scope="col">Showcase site</th></tr></thead>
<tbody>{rows}</tbody>
</table></div>
<h2>What stays</h2>
<p>Their voice. The showcase site reuses their own lines, briefly quoted and linked: "Because content marketing counts when you want to tell a story that sticks." {src('S02')}</p>
''')

# Asks
asks = [l.split('. ', 1)[1] for l in open('research/elevate-content-marketing/asks.md').read().splitlines() if l[:2].rstrip('.').isdigit()]
page('asks/', "What we'd need from you", 'Nine short asks for Elevate Content Marketing, so the showcase site can say more, with their agreement.', f'''
<h1>What we'd need from you</h1>
<p class="lede">All optional. Nothing goes on the site without a yes.</p>
<ol class="asks">{''.join(f'<li>{e(a)}</li>' for a in asks)}</ol>
''')

# Sources
rows = ''.join(f'<tr id="{s["id"]}"><th scope="row">{s["id"]}</th><td>{e(s["claim"])}</td><td><a href="{e(s["url"])}">{e(s["url"].split("//")[1].split("/")[0])}</a></td><td>{s["date_read"]}</td></tr>' for s in SRC)
page('sources/', 'Sources', 'Every public source used for the Elevate showcase site, with its URL and the date it was read.', f'''
<h1>Sources</h1>
<p class="lede">Public pages only, read without signing in. A claim marked as their own has no independent source.</p>
<div class="tablewrap"><table>
<caption>{len(SRC)} sources</caption>
<thead><tr><th scope="col">Id</th><th scope="col">What it says</th><th scope="col">Where</th><th scope="col">Read</th></tr></thead>
<tbody>{rows}</tbody>
</table></div>
''')
print('built', ROOT)
