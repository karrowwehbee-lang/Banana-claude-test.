# KAÏRA — Instagram strategy (daily publishing)

Account: @kaira.interior.design (Instagram id 17841415605783311, via Windsor.ai). Time zone: Abidjan (GMT).
Standing instruction from Karen (12 Nov 2026): one new professional feed publication **every day**, without
per-post approval. Each item is shown to Karen at least 24 h before it goes out; any item she asks to hold or change is
not published until fixed. Nothing is ever reported as published unless Instagram returned a media id.

## Daily rhythm (one feed publication per day, 17:37 GMT = 18:37 Paris, 12:37 New York, 21:37 Dubai)
| Day | Pillar | Format |
|---|---|---|
| Mon | Project spotlight | Carousel: cover + whole renders + design notes |
| Tue | Detail / single render | Single image, cover layout |
| Wed | Reel | 15–25 s slideshow of whole renders, title and end cards |
| Thu | Design notes | Carousel: principle slides + renders (lighting, layout, storage, colour…) |
| Fri | Project spotlight | Carousel (another project or space) |
| Sat | Materials & palette | Carousel: palette sampled from renders + renders |
| Sun | Studio & process | Carousel: process, technical drawings, services, studio philosophy |

Projects rotate: Villa · Residential Interiors · Workspaces · Rooftop Bar & Lounge · Retail Showroom · Children's Rooms.
Never two consecutive posts on the same project. Retail at most once every two weeks (brand logos visible).

## Coverage — nothing left out (Karen, 16 Nov 2026)
Every image Karen sends is published in at least one post. `COVERAGE.md` (built by `tools/coverage.py`) lists each render
and the post that carries it. When writing new specs, take renders first from the ones not yet planned; run
`python3 tools/coverage.py` after each change (it fails while a render has no post). Renders with a screen on and
retail renders follow the rules above (inner slides; retail every two weeks). New images: see README, "New images".
`CALENDAR.md` (built by `tools/calendar.py`) shows the date of every ready post; rebuild it after each publication or new post.

## Visual rules (identical to feed v3)
- 1080 × 1350 (4:5) JPEG for the feed; 1080 × 1920 MP4 for Reels.
- Palette: luminous white, olive, burgundy, chocolate, beige touches. Cormorant + Jost. KAÏRA mark on covers.
- Renders: only Karen's renders (library.json), **whole and unmodified** — pasted at 100 % on the HD slide and verified
  pixel by pixel; never cropped, retouched, recoloured, upscaled or generated. Images 02/03 of the children's folder
  were confirmed as KAÏRA renders by Karen on 16 Nov 2026.
- Renders with a TV screen switched on (flag `tv_on`): never as a cover; at most as an inner slide when useful.
- **No inscriptions (Karen, 11 Dec 2026):** « ne jamais laisser apparaître les mentions, inscriptions ou codes techniques
  visibles sur les visuels (notamment les mentions CapCut ou les codes) ; il faut les supprimer ou les masquer proprement
  avant toute publication. » Watermarks (CapCut AI…), file paths, object names and ids, section numbers and stray AI
  lettering are masked before publication through `content/masks.json` (`tools/clean.py`): the masks are applied in
  memory when the slide is rendered, the original file never changes, and `post.json` lists each mask in its checks.
  Every new image is checked by OCR (`tesseract`) and by eye before its post is written. Signs with a business name are
  masked too (Karen chose to mask the beauty salon's illuminated name on 028, 11 Dec), and so are TV screens showing
  logos or titles. Plan dimensions are part of the drawing and stay. Posts already published are left as they are:
  Karen decided on 11 Dec to keep 012, 014 and 016 online unchanged (TV screens, "AFFICHE PUBLICITAIRE" labels).

## No repetition
- A render is not used as a cover again within 60 days, nor in any slot within 21 days (history.json + queue).
- Renders already used by the launch feed (05, 07, 09, 13, 20, 21 and chambre-principale-02 / etage1-sejour-02 /
  rdc-salon-11 / rdc-salon-05) wait at least 30 days.
- Titles, opening lines and hashtag sets vary from post to post.

## Captions
English, 3 short paragraphs: a title line, a factual description of what the renders show, a soft call to action
(save, share, DM for enquiries). Credit line "Interior design & 3D visualization by KAÏRA Interior Design" at most
every other post. Never name a client, a location, a date or a price that Karen has not given.
Hashtags: 5 core (#kairainteriordesign #interiorarchitecture #interiordesign #luxuryinteriors #interiordesigner)
+ 8–11 topical from the banks in content/posts.py; 16 maximum. Every hashtag must match what the visuals
show (no #walnut on an oak post, no #marble without marble).

## Buffer
The queue always holds at least 5 ready items. The Sunday run reviews the week's performance (reach, saves, shares,
follows) and adjusts the mix: more of what is saved and shared, less of what is skipped.

## Privacy
The project repository (client plans, dossiers, PDFs, sources) is private. Only finished Instagram media go to the public
repository kaira-instagram-media — never plans, technical drawings of client projects as files, PDFs, captions files,
metadata, or personal information. On Instagram, technical drawings are only shown for
concepts (e.g. the children's rooms collection), never for client projects. If that repository is not reachable, nothing is published (no fallback).

## Review log
**15 Nov 2026 (first weekly review — 4 posts since the daily routine started, plus the 12-post launch feed of 11 Nov).**
Reach per post: Reel 003 *Quiet bedrooms* 94 accounts (134 views); carousels 001 / 004 37 and 26 (004 after < 1 day);
single image 002 34; launch-feed posts 14–60. Engagement is very low everywhere (0–2 likes, 1 save in total, no shares,
no follows attributed to a post) although the profile has 3,831 followers: reach, not content, is the bottleneck.
**Change (test, two weeks):** a second Reel each week — the Friday project spotlight is made as a Reel (first: 010,
20 Nov). Keep it if Reels keep reaching at least twice as many accounts as carousels; otherwise return to one Reel a
week. Hashtags unchanged (no per-hashtag data available through the API).

**16 Nov 2026 — Karen:** integrate all the images she sent into the schedule and publish them along the calendar. Posts 006–029 (16 Nov → 9 Dec) carry every publishable render (118/118), including inner slides that show screens switched on, flags and shop names. Still held until she answers: children's images 02/03 and the three white kitchens (authorship), the villa plans and the two salon top views (client plans).
**16 Nov 2026 — Karen's answers:** the children's images 02/03 and the three white kitchens are KAÏRA designs; the three villa plans and the two salon top views may be published (her decision, an exception to the client-plan rule). Renders wider than the slide are shown whole, scaled down for display only.
**16 Nov 2026 — full check of every file Karen sent (152):** 146 were already in posts; the hand-annotated villa plan
joins 030, and the two photos of her screens (Revit, Blender) make 034 — the Blender photo shown whole, title bar included
(Karen, 16 Nov: never crop her images). Not published: the three Cloudflare dashboard
screenshots (website set-up, not design content; they show the account e-mail).
**16 Nov 2026 — Karen:** every original stays unchanged, at full resolution, never cropped or retouched. `ORIGINALS.json` fingerprints each file (bytes and pixel size) and `tools/coverage.py` fails if one ever changes. On a slide, a render is pasted whole and verified pixel by pixel; it is only scaled when it is larger than the slide, and Instagram itself shows every feed image at most 1080 px wide. Files in Display P3 (iPhone/Mac) are colour-managed into sRGB for the slide so their colours look the same. Design studies made by Claude stay out unless she approves them. The website launch kit waits for her separate approval.
**16 Nov 2026 — Karen:** the three Cloudflare dashboard screenshots stay off Instagram; everything else she sent is in the calendar.

**22 Nov 2026 (weekly review — posts 005–011, 15–21 Nov).** Reach: Reel 008 *Upstairs, softly lit* 98 accounts (best),
Reel 010 *Little worlds* 42 after < 2 days (1 comment); carousels 17–36 (weakest: 007 *From render to drawing*, 17).
Views 63–116 per post; 0–2 likes, no saves, no shares on any post; 35 new followers over the week (profile: 3,042
followers today — the 15 Nov log noted 3,831, to be checked in the app). Reels reach about three times more accounts
than carousels (≈ 70 vs ≈ 26). **Decision:** the two-Reels-a-week test meets its rule (Reels ≥ 2× carousels) — keep it.
Lesson: reach, not content, still limits results; Reels are the lever. No hashtag change (no per-hashtag data).
Next 7 days ready in the queue (012–018, one Reel on Wed 25 Nov).

**24 Nov 2026 — Karen:** captions stay in English (no switch to French, no change to the caption rules). KAÏRA and SKR are
separate companies: never mention, tag, collaborate with or show SKR on the KAÏRA account or in KAÏRA client material.

**29 Nov 2026 (weekly review — posts 012–018, 22–28 Nov).** Reach per post 19–47: Reel 015 *Before the furniture* best
(47 accounts, 78 views); carousels 19–35 (weakest: 018 *Forest green & brass*, 19 after < 1 day; 014 *The media wall*, 21).
0–1 like per post, no saves, no shares, 1 comment (013). +27 new followers over the week, but the profile shows 2,531
followers today (3,042 on 22 Nov): the follower base keeps shrinking, most likely inactive accounts leaving, so the
real audience is small and new reach must come from non-followers. Daily account reach peaked on 24 Nov (64, the day the
20 Highlight stories went out) and 25 Nov (79, Reel day). **Decision:** keep two Reels a week (Reels again ≈ 1.8× carousels);
the next Reels are 022 (2 Dec) and 024 (4 Dec). Captions stay in English (Karen, 24 Nov). No hashtag change (no per-hashtag
data). Next 7 days (019–025) already rendered and previewed; queue holds 16 ready items, to 14 Dec.

**6 Dec 2026 (weekly review — posts 019–024, 29 Nov–5 Dec; no post on 4 Dec, the daily run did not start that day).**
Reach per post: Reel 024 *Light oak, black lines* best (66 accounts after < 1 day, 85 views), Reel 022 *Behind the doors*
50; single image 020 *A bar for six* 36; carousels 21–24 (weakest: 021 *The private office*, 21; 2 profile visits).
0–1 like per post, no saves, no shares, no comments. +13 new followers over the week, but the profile shows 2,185 followers
today (2,531 on 29 Nov): the base keeps shrinking. Daily account reach: 70 on 5 Dec (Reel day), 11 on 4 Dec (no post).
**Decision:** Reels reach ≈ 2.6× carousels (58 vs 23 on average): keep two Reels a week, and new specs from 035 on carry
two Reels a week (Wed and Fri), without reordering the items Karen has already previewed (the week of 6–12 Dec has one
Reel, 029). Lesson: a day without a post drops reach to almost nothing — the daily run must not be skipped. No hashtag
change (no per-hashtag data). Next 7 days (025–031) rendered and previewed; queue holds 10 ready items, to 15 Dec.

**13 Dec 2026 (weekly review — posts 025–028, 6–12 Dec; no post on 8, 9 and 10 Dec: the publishing action was blocked
by a missing permission, added on 11 Dec).** Reach per post: Reel 024 *Light oak, black lines* (5 Dec) best, 74 accounts
and 94 views after a week; single image 027 *The executive floor* 33; carousels 025 *Olive, walnut & cognac* 25 and
026 *The appliance hall* 22 (1 comment, a repost request); 028 *Soft arches* 11 after < 1 day. One like per post, no saves,
no shares, no follows or profile visits attributed to a post. +17 new followers over the week, but the profile shows 2,093
followers today (2,185 on 6 Dec). Daily account reach: 20 and 17 on 6–7 Dec, 8, 10 and 5 on the three days without a
post, back to 24 on 11 and 12 Dec. **Decision:** Reels still reach ≈ 3× carousels (74 vs 23): from 036 on, the new specs
carry two Reels a week (Wed and Fri, first on 23 and 25 Dec), as decided on 6 Dec; the week of 13–19 Dec keeps its
single Reel (029, today) because Karen has already previewed it in this order. Lesson: the three blocked days cut reach
to a third — a working daily run matters more than any format change. No hashtag change (no per-hashtag data). Next
7 days (029–035, 13–19 Dec) rendered and previewed; queue holds 7 ready items.

**20 Dec 2026 (weekly review — posts 029–034, 13–18 Dec; no post on 19 Dec: the daily run fired while another task was
being finished and was not carried out, so 035 moves to 20 Dec and the queue shifts by one day).** Reel 029 *The
barbershop, walk-through* 127 accounts and 159 views (4 likes), the best result since the launch; carousels 031 *Clouds &
a bear* 25 and 032 *Cream & white marble* 24 (weakest). Windsor returns no statistics for 030 *The villa, on plan*, 033 *Two
salons, from above* and 034 *At the desk* (to check in the app). No saves, shares or comments; 1–4 likes per post. +16 new
followers over the week, but the profile shows 2,013 followers today (2,093 on 13 Dec). Daily account reach: 110 on 14 Dec,
the day after the Reel, 14–33 on the other days, 7 on 19 Dec without a post. **Decision:** Reels reach ≈ 5× carousels (127
vs ≈ 25): keep two Reels a week; the week of 20–26 Dec carries two (039 Thu 24, 041 Sat 26, one day later than planned
because of the missed post), in the order Karen previewed. Lesson: one Reel lifts the whole account for a day, one missed
day drops it to almost nothing. No hashtag change (no per-hashtag data). Next 7 days (035–041, 20–26 Dec) rendered and
previewed; queue holds 7 ready items.

**27 Dec 2026 (weekly review — posts 035–038, 20–26 Dec; no post on 23, 24 and 26 Dec: the publishing call waited for an
approval that was not answered in time, so 038 went out on 25 Dec at 15:08 and 039 is still waiting).** Single image 038
*Facing the skyline* best, 41 accounts and 70 views after two days; carousels 035 *Stone, walnut & light* 26, 037 *Soft
grey, bold art* 26 and 036 *Designing for rest* 25 (weakest, no like). 0–1 like per post, no saves, shares, comments,
follows or profile visits. No Reel went out this week (039 and 041 were planned). +20 new followers over the week, but the
profile shows 1,930 followers today (2,013 on 20 Dec). Daily account reach: 16–23 on 20–22 Dec, 7 and 3 on the two days
without a post, 39 on 25 Dec, 10 on 26 Dec. **Decision:** no format change — Reels remain the lever (029: 130 accounts
vs ≈ 26 for a carousel); the week of 27 Dec–2 Jan carries three Reels (039, 041, 043, in the order Karen previewed), so
Fri 1 Jan is a project carousel (044) instead of a fourth Reel. Lesson: the lowest weekly reach since the launch comes
from three missed days and no Reel, not from the content — the publishing approval must be answered at 17:37 GMT. No
hashtag change (no per-hashtag data). Next 7 days (039–045, 27 Dec–2 Jan) rendered and previewed; queue holds 7 ready items.
