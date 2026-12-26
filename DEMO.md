# Deadline Lens — planned live demo (75 seconds)
This is the recording script, not a completed video. Record the actual app opened at the local development URL. No narration necessary; use these captions if wanted. Do not represent unexecuted browser checks as passed.

- 0–12s: Show the default scholarship example. "A deadline crosses midnight: New York Jan 15 at 17:00 → Seoul Jan 16 at 07:00." UTC Jan15 22:00.
- 12–25s: Click "The hour that vanished". A nonexistent civil clock time has no legitimate conversion; export stays disabled.
- 25–43s: Click "The hour that happened twice". Show both possibilities; select the later instant only after a synthetic organizer confirmation. Export becomes enabled.
- 43–58s: Click "Just a date". The date-only result doesn't invent midnight. Click calendar download; inspect its DUE;VALUE=DATE line.
- 58–75s: Show mobile layout and test output. State 16/16 actual core tests and the browser execution limitation if it persists.

Project story: official notices often mix exact dates, local time zones and date-only deadlines. Deadline Lens intentionally refuses to turn ambiguity into false precision. It runs privately, offline once served locally, with no account or external API. AI coding assistance was used; all fixtures and design are original.
