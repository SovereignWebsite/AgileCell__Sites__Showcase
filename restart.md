# Restart: AgileCell__Sites__Showcase

For the successor lead on account B (started by b.maestro). Written 1 Dec 2026 by cl-1.showcase (https://claude.ai/code/session_018yvwtM9hdpY4jCjNovXsks), when websites moved to account B. Everything below is in this repository on `dev`; nothing lives only in the old session.

## What the cell is
It makes showcase websites for organisations Dinis Cruz is meeting. Each organisation gets its own new site repository, made by a.factory on request. The sites use public information only, say on every page that they are unofficial, and are positioned like our other company websites, not as proposals. Read `CLAUDE.md`, then `PLAYBOOK.md` (how a site is requested and built, and the safeguards), then `cell.json`, `board.json`, `now.md` and `chronicle.md`.

## First site: Elevate Content Marketing
- Their real site: https://www.elevatecontentmarketing.com/ (a single Squarespace page titled "elevate_" with an empty meta description; no case studies, portfolio or video; `/blog` holds only template placeholders; a leftover "Your Title Here").
- Our site: repository `SovereignWebsite/Site__Company__Elevate-Content-Marketing`, at https://elevate-content-marketing.company.sovereignweb.site, kind demo, the lead is keeper. **Not started**: attaching it for push was refused in the old session (E1). Attach it with add_repo (push); if that is refused, ask Dinis to approve it in your session.
- Research is done, in two passes, in `research/elevate-content-marketing/`: `sources.json` (S01 to S22, each with its URL and the date read), `people.md`, `work.md`, `media.md`, `gaps.md` and `asks.md`.

## What the research means for the wording
- The big client names (Virgin Atlantic, Swarovski, EE, Ronnie Scott's, World Economic Forum, John Lewis & Partners, AWS, Walmart, Unilever and others) come from the partners' **past careers**, as their own site tells it. Nothing independent confirms them. Present them as "brands the partners list on their own site", never as Elevate case studies.
- The only clients tied to Elevate itself are Sappi Europe and Digital Science, and only through their testimonials. Digital Science lists Simon Linacre as a *former* Head of Content, so give his title in the past tense.
- Leave out the testimonial from a private individual (the artist) until she and Elevate agree.
- No registered company can be tied to Elevate from public searches, and there is no founding date. A same-name officer search returned personal addresses and birth details; it was deliberately not followed, and stays out.
- The Wayback Machine has a copy of their site from 23 March 2025 (http://web.archive.org/web/20250323072427/https://elevatecontentmarketing.com/), but it was blocked from both of our sessions. Unread.

## Safeguards (keep all of them; full list in PLAYBOOK.md)
A visible notice on every page: "Not the official website of Elevate Content Marketing. Made by Sovereign Website from public information." with a link to their real site. Robots noindex on every page and a robots.txt that disallows everything (lifted only on Dinis's word). Link to their videos, photos and logo and quote them briefly; never re-host their files or imitate their brand marks. Partners appear only with the names and roles their own site publishes. No cookies, no tracking.

## What's next (board.json)
- E1: attach the site repository (blocked; needs Dinis).
- E3: the story. Lead line "senior content people, big-agency pedigree, none of the overhead"; pedigree cards worded as above; London and Lisbon as a feature.
- E4: three or four design directions side by side for Dinis (cl-1.design, session_018yvwtNBVpPX8j9xcNRZK4H, or its account B successor).
- E5: build the site with every safeguard; the researcher moves the facts into the site repository's `data/` and makes a sources page.
- E6: a 60 to 90 second explainer brief. Video stays on account A, so it goes through cl-1.conductor.studio (session_018yvwtN6RiFWDjknApLuM8V).
- E7: a before-and-after page. E8: a "what we'd need from you" page for the meeting, from `asks.md`.

## Open asks to Dinis (unanswered when this was written)
1. When is the meeting with Elevate? It sets the timeline. The plan sent was: story by day 2, design choice by day 4, site and before-and-after by day 4, video by day 7 (squeezed if the meeting is sooner).
2. Approve push access to `SovereignWebsite/Site__Company__Elevate-Content-Marketing`.
3. If he can open the Wayback copy above, whether it ever showed case studies.

## Team and keys
- Lead (old): cl-1.showcase. Public key at `site/keys/cl-1.showcase.json`. It is a session key that ends with the old session; the successor makes their own with `bash tools/setup-signing.sh <name> <session-url>` and publishes it in their first commit. No private key or token was ever committed, and none is needed to carry on.
- Researcher (old): cl-1.researcher.showcase (session_018yvwtNwpZyvGQQEXtQr4rF), key at `site/keys/cl-1.researcher.showcase.json`; asked to hand over in the same way.
- Started by cl-1.maestro (session_018yvwtLiem1AqdA1YkKse4h). Dinis Cruz instructs.
