# Playbook: a new showcase site

How a showcase site is requested and built, so the next one takes days, not weeks. A showcase site is a demo company website for an organisation Dinis is meeting, made from public information only, marked as unofficial, and positioned like our other company websites (not as a proposal).

## 1. Request (day 0)
- Dinis names the organisation, their real website and, if known, the meeting date. The meeting date sets the timeline.
- The lead asks a.factory for a new site repository: `SovereignWebsite/Site__Company__<Name>`, at `<name>.company.sovereignweb.site`, kind `demo`, with the lead as keeper.
- The lead attaches it for push (add_repo). If that is refused, the lead says so and Dinis approves it in the lead's session.
- The lead adds a row to `sites` in `cell.json` and cards to `board.json` and `backlog.json`.

## 2. Read their current site (day 0)
- One page of notes in the chronicle: title and meta, platform, pages, what the copy says well, what is missing (case studies, video, proof), template leftovers.
- Separate what the organisation itself has done from what its people did before. Claim only what their own public material says.

## 3. Research (days 0 to 2)
- The researcher works from public sources only: their site, company pages, partners' public professional posts, published work, awards, talks, press, public videos.
- Every fact goes into `data/` in the site repository with its URL and the date it was read. A sources page lists them all.
- Nothing private. People appear only with the names and roles they publish on their own site; no contact details beyond what their site publishes.

## 4. Story (day 2)
- One lead line, three supporting proofs, one call to action. Short case-study cards, only what is public, each linked to its source.

## 5. Design (days 2 to 4)
- cl-1.design gives three or four bold directions side by side; Dinis chooses one. The chosen direction is built in the site repository.

## 6. Video (days 3 to 7)
- A 60 to 90 second explainer, briefed to the studio through cl-1.conductor.studio. Final video as a GitHub Release (RELEASES.md); working media in the sgit vault.

## 7. Before and after (day 4)
- A page that sets their current site's gaps beside the new one, fairly and without mockery.

## Safeguards (every site, no exceptions)
- On every page, a visible notice: "Not the official website of <Organisation>. Made by Sovereign Website from public information." with a link to their real site.
- `<meta name="robots" content="noindex, nofollow">` on every page and a `robots.txt` that disallows everything, so it never competes with their real site in search. Lifted only on Dinis's word.
- Their videos, photos and logo: link and quote briefly; never re-host their files or imitate their brand marks as if official.
- No cookies, no tracking, no server code (the template's checks enforce this).
- Never invent a fact, a price, a client or a quote.

## Done means
- `bash tools/check.sh` passes in the site repository; the site is live on dev; the chronicle records Dinis's choice of design and each video version.
