# Deadline Lens
A local, privacy-first deadline converter for school and public notices. It distinguishes exact deadlines, date-only records, unclear times, and DST gaps/overlaps rather than treating an omitted time as midnight.

## Run
From this folder, use `python3 -m http.server 8765 --bind 127.0.0.1` and open http://127.0.0.1:8765/ in a modern browser. No external dependencies, network API, account, advertising or tracking. The static app uses built-in ECMAScript Intl time-zone rules only.

## Verify
`node --test core.test.mjs`. Browser smoke test is in browser_test.py (requires Python Playwright and Chromium; set CHROMIUM_PATH if using a system executable). Example inputs are synthetic.

## Design decisions and limitations
- Exact deadlines require an organizer date, time, and IANA zone. Date-only outputs retain the calendar date; unknown time never generates a calendar task. DST gaps require correction; overlaps present both UTC instants and only an explicitly selected organizer-confirmed instant can export.
- Calendar files contain VTODO DUE fields (UTC or VALUE=DATE) and a generated local identifier. Some calendar apps do not import tasks; this app makes no compatibility guarantee for those clients.
- Date range 1900–2100; Intl version supplies historical/future time-zone rules, which may change. Match adjacent hourly offsets across ±48 hours; designed for civil-time transitions, not arbitrary hypothetical multiple sub-hour offset changes. Check organizer notices for changes and review any DST ambiguity directly.
- Original concept, interface and source created using AI coding assistance for this event; no prior user project, third-party code, music, personal data, or external assets. System fonts only.

## Verification status (2026-12-26)
All 16 core tests passed. Browser E2E suite is provided but could not execute here: the cloud Chromium executable and Playwright bundled browser were missing, and the independent remote browser could not access the private loopback URL. Screenshot/video are not claimed. No external publication.

### Follow-up browser verification
On December 26, 2026, a clean existing Chrome test runner rendered the exact static source through a local, offline Playwright fixture (no external requests). All 12 browser assertions passed, including three real ICS downloads, DST gap and overlap selection, date-only and unclear states, strict IANA zone input, mobile overflow, and no JavaScript errors. A continuous 85.6-second screen recording was captured and playback-verified. The previous Cloud browser limitation above reflects the earlier attempt; direct localhost navigation remains environment-dependent.
