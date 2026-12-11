# KAÏRA — Instagram daily management

Strategy: `STRATEGY.md`. Render library: `library.json` (56 renders, built by `tools/studio.py --library`).

## How it works
1. **Content** — `content/posts.py` holds the queue of publications (one per day, in order). `tools/make_post.py <id>`
   renders an item into `queue/<id>_<slug>/`: slides `1.jpg…` (1080 × 1350) or `reel.mp4` + `cover.jpg`, `caption.txt`,
   `post.json` (status `ready` → `published`, media id, permalink), `preview.jpg`.
2. **Media hosting** — Instagram only downloads public files. The project repository stays **private**; only the final
   Instagram files of each item (JPEG slides, reel.mp4, cover.jpg — no plans, PDFs, sources or personal data, no EXIF)
   are pushed to the dedicated public repository `karrowwehbee-lang/kaira-instagram-media` by
   `tools/stage_media.py <id>`, which then checks each public URL.
3. **Publishing** — the daily scheduled task (17:37 GMT) publishes the next `ready` item through Windsor.ai
   (`create_carousel_post`, `create_image_post`, `create_video_post`), records the media id in `post.json` and
   `history.json`, renders new items so that 5 stay ready, and sends Karen the result and the next preview.
4. **Weekly review** — Sunday 09:37 GMT: performance, strategy adjustments, next week's items.

## Status
- 12 Nov 2026: Instagram connected through Windsor.ai; first real publication (001, carousel) — media id 18078936413560059.
- Windsor.ai is on a trial plan: data refresh is delayed and the connection may stop when the trial ends.

Done by hand in the app (no API): pinning, Highlights, music on Reels, location and people tags, collabs.

## Website launch kit
`launch/` holds the announcement of the new website (carousel, Reel, Story, caption, bio text). It is **not** in
`queue/` and is never published by the daily routine: it waits until the site is online and Karen approves.
See `launch/README.md`.

## Calendar
`CALENDAR.md` lists the date of every ready post (one a day, 17:37 GMT, queue order). Rebuild it with
`python3 tools/calendar.py` after each publication or new post.

## New images from Karen
1. Save byte-exact copies in `sources/<YYYY-MM-DD>/` (numbered in the order received) and describe each one in
   `sources/<YYYY-MM-DD>/INVENTAIRE.md` (project, space, screen on, brand logos, KAÏRA render or inspiration).
2. Write `sources/<YYYY-MM-DD>/meta.json`: `{"01.jpg": {"id": "x01", "project": "…", "space": "…", "tv_on": false}}`
   (`"inspiration": true` keeps an image out), then rebuild the library: `python3 tools/studio.py --library`.
3. Run `python3 tools/coverage.py`: the new renders appear as not yet planned until a post carries them.
   Check each image for watermarks, codes and stray lettering (OCR with `tesseract`, then by eye) and add the masks to
   `content/masks.json` (box in the original's pixels, `method` horizontal or vertical, `polarity` dark for dark text);
   see STRATEGY.md, "No inscriptions".
   Tools (install once per new container): `pip install opencv-python-headless` and `apt-get install -y tesseract-ocr`.
4. Write the specs, render, check, send Karen the previews; they go out at the earliest 24 h later, in rotation.
