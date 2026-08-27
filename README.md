# Kadapa Dussehra 2026 — Ammavari Sala (mobile site)

A single-page, mobile-only microsite for **Sharannavaratri / Dussehra 2026** at
Ammavari Sala (Sri Vasavi Kanyaka Parameswari), Kadapa.

## Files

| File | Purpose |
|---|---|
| `index.html` | The site. Plain HTML/CSS/JS, no build step. References `assets/`. |
| `assets/hero.webp` | Opening full-screen image. |
| `assets/g_*.webp` | Gallery images (crops of the hero photo). |
| `assets/story-en-1..8.webp` / `assets/story-te-1..8.webp` | The 8 Story cards, English and Telugu. |
| `story-src/` | Original card files as supplied (kept for reference; not used by the site). |
| `kadapa-dussehra-2026.artifact.html` | Self-contained copy with every image inlined — this is the shared Artifact preview. Regenerate after editing `index.html` (see bottom). |
| `.claude/launch.json` | Dev-server config. |

## Run locally

```bash
cd "ammavarisala webapp"
python3 -m http.server 4187
```

Open `http://localhost:4187/` on a phone (or a narrow browser window).

## Deploy

Upload `index.html` + the `assets/` folder to any static host (Netlify, Hostinger,
GitHub Pages, Firebase Hosting, an S3 bucket…). No server code.

## How it behaves

- **Opening screen is only the image** — header + date ribbon on top, a scroll hint at the bottom.
- **On scroll, the title pops in *over the photo*** (still the home screen, not a separate
  page) — "Kadapa Dussehra 2026" springs in word-by-word on a soft dark vignette,
  with a gold underline that draws itself ("popline"). The white content slides up after.
- **White background** for everything below the home screen; warm brass + kumkum accents.
- **Telugu / English toggle** in the header (Telugu default, remembered on the device).
- **Background music** — a floating ♪ button in the header. It tries to autoplay and
  also starts on the first tap anywhere; tap again to pause.
  Track: `https://youtu.be/QnFxRWtxUJA` (played via the YouTube player).
  *Note: browsers block autoplay-with-sound until the visitor interacts — the ♪ button
  pulses until then. Music does NOT play inside the Claude Artifact preview (sandbox
  blocks YouTube); it works on the deployed site.*
- **WhatsApp button** (green, right side) → opens a chat with **+91 93916 36767**
  with a prefilled message.
- **Chat helper** (right side, below WhatsApp) — a built-in FAQ bot that answers
  dates, timings, location, contact, sevas and "about" questions in Telugu or English,
  with quick-reply chips. No backend; edit the `KB` array in the script to change answers.
- **Logo** — a gopuram drawn in SVG (scales crisply at any size). To use a photo
  instead, drop a square image at `assets/gopuram.webp` and replace the `<svg class="brand-logo">`
  block with `<img class="brand-logo" src="assets/gopuram.webp" alt="">`.
- Tabs: **Home**, **Story**, **Temple**, **Gallery**, **Contact**.
- **Story** tab — opens a **full-screen page of its own** (slides in, with a back
  arrow, its own title bar and a తె/EN toggle). Inside is a swipeable 8-card
  carousel telling the story of Vasavamba (Sri Vasavi Kanyaka Parameswari), from
  her divine birth to the Vishwaroopam. Shows the English card images in EN, the
  Telugu ones in TE. Dots + "1 / 8" counter + arrows. Back arrow, Esc, tapping the
  dimmed edge (desktop), or any other tab closes it.
- The 16 card images were **normalised to one aspect ratio** (`assets/_orig` of the
  supplied files is not kept; originals remain in `story-src/`) so the carousel
  doesn't jump between cards.
- Live countdown to Ghatasthapana; switches to "Day N of Navaratri" during the festival.
- Respects "reduce motion".

## Replace before going live (currently placeholder)

Search `index.html` — each string has both `data-en` and `data-te`:

1. **Daily timings** — the "Daily Timings" wording in the chatbot `KB` and the Contact
   "Darshan hours" line. Confirm against the temple's official 2026 programme.
2. **Address** and the **Google Maps** link (`.map-btn` href) — set the real pin.
3. **Temple history** paragraph in the About section (marked placeholder).
4. **Gallery** — swap in the temple's own photographs (`assets/g_*.webp`).
5. **Phone / WhatsApp** — currently **93916 36767** (in the contact list, the
   `#waFab` link, the chatbot `KB`, and `tel:` link). Change everywhere if it differs.
6. **Music track** — change `MUSIC_ID` in the script if you want a different YouTube video.
7. **Story cards** — replace any of `assets/story-en-N.webp` / `assets/story-te-N.webp`
   with revised artwork, keeping the same filenames.

## Regenerate the inlined single-file build

`kadapa-dussehra-2026.artifact.html` is `index.html` with every image inlined as a
data URI and the `<head>` stripped — one self-contained file you can open or host
anywhere. After editing `index.html`, rebuild it:

```bash
python3 build-artifact.py
```
