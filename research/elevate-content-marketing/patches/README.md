# Unpushed Elevate site commits (saved, not applied)

Commits made in a local clone of SovereignWebsite/Site__Company__Elevate-Content-Marketing (dev) that could not be pushed: this session's permission check refused the push. Saved here on 10 Dec 2026 at Dinis's request (relayed by b.maestro) that every session's work be on GitHub or in a vault.

- `../elevate-site-dev.bundle` holds the first two commits (6b7adfd key, 307cf48 site) and 5ef6279.
- These patches follow on from 5ef6279, in order: d410fdb (publish-designs-live rule) and da615ff (guidance page back as an interim).

To apply, in a clone of the site repository on dev: `git fetch <bundle> dev && git am patches/*.patch`, then `bash tools/check.sh`, then push.
