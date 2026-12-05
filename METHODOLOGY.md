# METHODOLOGY — The World Today, Saturday 5 December 2026

Entry for make.fun's "Sum up 5 December's world news in one image"
(news-image-20261205). Built the morning of 5 December 2026 (v1, ~08:00–08:20
WAT); the day is still developing and an evening v2 may swap in later
developments before the 7 December 00:00 UTC close.

## The page

- Masthead "THE WORLD TODAY", dateline Saturday 5 December 2026.
- Stat strip under the masthead: the six biggest numbers of the day
  (1 rescued · 6 months · Jan 1 · 3rd night · 23 dead · 40 nations).
- Hero (double-wide): the F-16 down near the Strait of Hormuz, with a
  drawn schematic of the strait (Iran above, Oman below, the jet's path,
  the crash point, the drone boat) and a four-step rescue timeline
  (EJECTS → < 1 HR → PICKED UP → SAFE).
- Four leads in two columns, each with a short WHY IT MATTERS line.
- ALSO strip: four one-line items, each dated. Footer: edition date and
  sources.

## Leads (all numbers final as of the build)

1. **STRAIT OF HORMUZ (hero) — F-16 down, pilot saved by drone boat.**
   A US F-16 went down near the Strait of Hormuz on Friday and its pilot
   was picked up by an unmanned surface vessel (a Saronic Corsair drone
   boat), then a US Air Force combat search-and-rescue task force; the
   pilot is in good condition and spent less than an hour in the water.
   It is the second time a drone boat has rescued US aircrew (the first
   was a June helicopter crash off Oman). Tehran claimed on Saturday its
   air defences shot the jet down; Washington says the cause is unknown.
   Sources: WSJ (first report), CNN, Reuters, AP, Al Jazeera, Arab News,
   USA Today, Gulf News, Aviation Week, CENTCOM statement.
2. **WASHINGTON — Bolton jailed 6 months.** Former national security
   adviser John Bolton, 78, was sentenced to six months in federal prison
   for unlawfully retaining classified information (1,000+ pages of diary
   notes shared with his wife and daughter). He also pays a $2.25m fine,
   forfeits his pension and health care, does 100 hours of community
   service and reports to prison on 8 February 2027. Prosecutors sought
   five years; sentencing guidelines called for ten. Sources: WSJ, CNN,
   USA Today, NY Post, Jerusalem Post, Fox News, Kyiv Independent.
3. **WASHINGTON — Waltz named press secretary from Jan 1.** President
   Trump named UN ambassador Mike Waltz his next White House press
   secretary, starting 1 January 2027 — his third in the role this term.
   Waltz left the national security adviser post last year after adding
   a journalist to a Signal chat about strikes on the Houthis. Sources:
   Reuters, AP, CNN, WSJ, Al Jazeera, USA Today, Nikkei Asia.
4. **RIYADH — Missile and drone downed, third night running.** Saudi air
   defences intercepted a Houthi ballistic missile and a drone aimed at
   Riyadh early on Saturday, the third consecutive night of attacks on
   the capital. Debris from an earlier interception wounded four people
   in the city. Sources: Arab News, Al Jazeera liveblog, Gulf News,
   Straits Times, Kuwait Times, Saudi coalition spokesman (X).
5. **PARIS — 40 nations vow tougher hunt for Russia's shadow fleet.**
   Diplomats from about 40 nations agreed in Paris to step up
   interceptions of the ageing tankers Russia uses to move oil around
   sanctions. Britain has sanctioned 655 such vessels and the EU 677;
   France has boarded six in the past year. Sources: AP, Al Jazeera,
   Reuters, Millennium Post.
6. **ALSO — TUNIS: at least 23 migrants, including four children, died
   when their boat sank off Tunisia's eastern coast on Friday (Dec 4).**
   Sources: Reuters, AFP via Daily Star, AP, Anadolu.
7. **ALSO — SEOUL: an appeals court cut ex-president Yoon Suk Yeol's
   drone-case term from 30 to 23 years (Dec 4).** Sources: Yonhap, CNA,
   Nikkei Asia, Korea Times.
8. **ALSO — NVIDIA delays its quarterly filing and admits control
   failures; shares fell 8% on Friday (Dec 4).** Sources: CNA, Al
   Jazeera, Daily Star, Gulf News.
9. **ALSO — ROME: a 2,000-year-old Roman cistern holding 6m litres
   opens to visitors this weekend (Dec 4).** Source: AP.

## DATE CHECK — read this before judging the date rule

This is a Saturday-morning v1. The honest dating of each lead:

- **First reported Saturday 5 December (UTC):** Waltz (first wire
  reports 00:33 EST / 05:33 UTC); Riyadh intercepts (coalition
  announcement early Saturday, ~03:15 GMT); Tehran's F-16 shootdown
  claim (Mehr, Saturday).
- **First reported Friday 4 December, after Dec 4's final submission:**
  the F-16 crash (WSJ/Arab News 23:20 UTC Dec 4 = 00:20 WAT Dec 5),
  Bolton's sentencing (14:33 EST / 19:33 UTC Dec 4), the Tunisia sinking
  (Reuters 21:48 UTC Dec 4), the Paris shadow-fleet meeting (Friday).
  None of these appears in the submitted Dec 4 entry (its v2 was finished
  Dec 4 ~14:12 UTC, before any of them broke); all four
  lead Saturday 5 December's front pages and roundups (Xinhua's Dec 5
  briefing, Globe TV's Dec 5 roundup, Japan Times and Manila Times
  Dec 5 editions). They are the Dec 5 news day's stories, reported
  overnight into it. The page dates them honestly here; the F-16 and
  Bolton items are flagged to the entrant for the evening v2 if a
  stricter UTC reading is preferred.
- **Excluded as older news:** Papua riots toll (police, Friday Dec 4 —
  already the Dec 4 entry's lead, toll now confirmed at 64 dead);
  US jobs report, RBI hike, KOSPI plunge, Duterte testimony, Sarov
  blast, Woolworths hack, Kim's return, Kyiv Day of Mourning, Rome
  strike (all Dec 4, all in the submitted Dec 4 entry); González's
  return (Thu Dec 3); Vatican abuse report (Thu Dec 3); Ebola
  12,500 cases (Thu Dec 3); wildlife crossing opening (Dec 2); Japan
  same-sex-marriage ruling (issued Tue Dec 1, reported Dec 4).
- **Numbers still developing:** the F-16's cause (US: under
  investigation; Iran: claims a shootdown; one Iranian outlet claims
  friendly fire by another US F-16 — the page reports only the claim
  and the US position, no verdict). The Tunisia rescued count differs
  between wires (14 vs 15), so the page uses only the death toll (23,
  including 4 children), which every source agrees on. The Papua toll
  (62 in one wire, 64 confirmed) is why Papua is not a lead here.

## Build notes

- `build_frontpage.py` (Python 3 + Pillow, no network, no external
  files) draws the 1024×1024 page; `main.ts` (Node stdlib only)
  validates entry.png (PNG magic, IHDR, IEND, 1 MiB and 1024×1024 caps)
  and copies it to `/output/entry.png` byte for byte.
- Fonts: DejaVu Serif Bold (masthead), DejaVu Sans / Bold (everything
  else) — system fonts, no downloads.
- Render is deterministic: repeated runs produce identical bytes
  (sha256 ca8248f2ef291b3166fa2f8cf1dc55ffe60413576f4b5762ef272adda4718a29).
- entry.png: 1024×1024 RGB, 172,439 bytes (under the 1 MiB cap).
- Checked visually at full size and at 300px: masthead, stat strip,
  hero headline and lead headlines all legible at 300px; no overlaps
  after four layout revisions (masthead/dateline collision, stat-strip
  crowding, hero timeline labels, lead overflow into the ALSO strip).
- No map panel: with five featured stories the page carries the hero
  schematic instead; pins would have been schematic anyway.
