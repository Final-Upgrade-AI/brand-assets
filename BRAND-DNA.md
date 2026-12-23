# Brand DNA: the official rulebook

This is the official design DNA for Final Upgrade AI, Creative Upgrade and Upgrade University. Decks, pages, proposals, credentials and microsites follow it. Last updated Dec 4, 2026: format rules for HTML pages, websites, PDFs and PPT added from Dominique's HSBC proposal review (section 12).

The DNA came from reverse-engineering the team's hand-built decks (the Masterdeck and the 11 decks in the creds archive, 227 pages) and rebuilding each pattern in code, so AI-built work can look as designed as the hand-built work.

Reference pages live in `dna/examples/`. The reusable CSS lives in `dna/deck-dna.css`. The colour checker lives in `scripts/check_colours.py`.

## 1. Colours

| Name | Hex | Use |
|------|-----|-----|
| Pink | `#FF2DB6` | The only pink. Brand Bible 2026 and finalupgrade.ai. |
| Dark purple | `#4A1985` | The offset colour. Any time pink alternates with a second colour, this is the second colour. Upgrade University's main colour. |
| Brand purple | `#812DFF` | Only on its own. Never in the same line, sentence or shape group as pink. |
| Ink | `#14101C` | Body text. Not used as the highlight or offset colour. |
| Hairline | `#E5B2D3` | Thin 2px frames around boxes, so full pink stays for words that matter. |
| White | `#FFFFFF` | Default ground. Light by default, never black slides. |

Rules:

- **One pink.** `#FF2DB6` everywhere. The old `#FF00B9` is never used in new work.
- **No clown behaviour.** Pink next to the bright brand purple in one line or one element looks wrong. When pink alternates with another colour (headline halves, highlight words, tags, second-colour shapes, multi-colour slides), use the dark purple `#4A1985`.
- **Black is not the offset.** Highlight words on a pink slide go dark purple, not black.
- **Text on pink or purple is always white.** Every sticker, tag, card, button and band. Black or ink text on purple is never used.
- **No fades.** No gradient fades or scrims over slide content, at the bottom or anywhere else.
- **Flat colour.** No gradients, no drop or offset shadows, no green, no pastel washes.
- **Every design check confirms the colours.** Run `python3 scripts/check_colours.py <file>` before anything goes out. It flags the old pink, off-palette pinks and purples, and pink sitting next to brand purple.

Open decision: the logo files in this repo (`fu/`, `cu/`, `brandmark/`, `astrocat/`, `uu/`) are still in the old pink `#FF00B9`. Silvia has been asked whether the change to `#FF2DB6` was intentional. Once confirmed, the logo files get re-exported in `#FF2DB6`, and the old files move to `archive/`.

## 2. Logos

- Always use the real logo file from this repo. Never redraw, rebuild or fake a logo.
- The Final Upgrade logo is the toggle-shaped pill. Never square it off, never redraw it as a design element, never fake its two-part pill in CSS.
- On a picture or a strong colour (pink, dark purple), the logo goes white, sitting straight on the picture with no white strip behind it.
- The logo always contrasts with what's behind it: a white logo never sits on a light patch (a pale sky, say). Check the logo's contrast on every slide.
- Client logos in one row look the same size. Compare them side by side; no single logo looks giant.
- When the company name is written out, don't repeat it right next to the logo. The logo sits alone, top right on docs and designs.
- Every cover carries the Final Upgrade logo, plus the client's logo on a client deck. The cover is the frame people see on the post-workshop microsite, so a cover with no logo of ours shows nothing of who made it.
- **Logos with labels, not logos in a row** (Dec 3, Hearst HR cover). Each logo sits beside the words it belongs to:
  - The client's logo goes top right, with the audience and date right beside it: `[client logo] | International HR Team | Dec 2026`. Drop the client's name from that label, the logo already says it.
  - Our logo goes bottom left (or bottom right, under the title), right beside the speaker: `[Final Upgrade logo] Dominique Rose Van-Winther / Co-founder & CEO`. Drop "Final Upgrade AI" from the title, the logo already says it.
  - Never write a company name next to its own logo.
- **Logo and label alignment.** A logo and the label beside it share one centre line (vertically centred), never top or baseline aligned.
- **Logo size by eye, not by pixel height.** Match visual weight, not the box height: a wordmark's letters are a little taller than the caps of the label beside it (about 1.3x), and the Final Upgrade pill is about as tall as the two-line name block beside it. Check each pairing at slide size; neither element may look bigger than the other.
- **Check the cover where it is seen.** The cover is also the frame on the post-workshop microsite ("Take a look at the deck"). Look at it there after every change: same title size, same colours, both logos visible.

## 3. The look: hand-made, not generated

Content slides use the rounded hand-made look of the team's best decks: rounded boxes (12px), pill-shaped tabs on box edges, tight gutters.

The eight moves that make it look designed:

1. **Tabs that straddle the edge.** A label sits on the box's top line, centred, half in and half out. White fill, 3px pink outline, pill shape.
2. **Tight gutters.** Boxes sit 12px apart on a 1920px canvas, so a row reads as one object. AI defaults of 40px+ scatter the eye.
3. **Tint hairlines.** Frames are 2px `#E5B2D3`, not full pink.
4. **Frames that break the slide.** Boxes run off the right or bottom edge, or sit on a second frame tilted about 1.6 degrees behind (a stack of paper).
5. **One hand-drawn mark per slide.** A scribble circle round one word, an underline swoosh or a loose arrow. One only, in ink or pink.
6. **Two weights in one headline.** Light ink plus bold pink, sentence case, ending with a full stop.
7. **The tilted sticker.** The eyebrow becomes a dark purple tag rotated about -4 to -5 degrees, landing on the headline's corner without covering its letters.
8. **Structure carries the design.** Header band plus divider plus body inside a box, shared borders, one odd card out. No decoration needed.

## 4. Patterns

All sizes are pixels on the 1920 x 1080 canvas.

| # | Pattern | Spec |
|---|---------|------|
| 1 | Straddle-tab cards | Pink cards, 12px gutter, 84px outer margin, 12px corners. White tab with 3px pink outline, ~68px tall, centred on the top edge. Tab label on one line. Body starts ~74px below the edge. Problem line regular, answer line bold. Left-aligned, never justified. |
| 2 | Header slab + outline columns | Pink slab bleeding off the left edge with the title in white caps. Sticker on its corner. Outline columns (2px pink) with the same straddle tabs. Dark purple for eyebrows and sub-heads. |
| 3 | Editorial frame, stacked and bleeding | Headline in two weights with one scribble. Hairline frame (2px `#E5B2D3`) running off the right and bottom edges, a second frame tilted -1.6 degrees behind it. 2 x 2 text grid inside, pink heads with full stops. Line icon outside the frame, overlapping its edge. |
| 4 | Bleed-off problem cards | Hairline cards open at the bottom, running off the slide. Swoosh under the bold half of the headline. |
| 5 | Quadrant with header-band boxes | Dashed axes, labels in pink one way and dark purple the other. Each box: caps label and verdict, divider, body, a pink "e.g." line. |
| 6 | Shared-edge grid + the odd one out | Cells share their 2px pink borders, outer corners rounded. Big pink numerals. One narrower card in dark purple outline, rotated 2 degrees, standing apart. |
| 7 | White outline stats on pink | Pink ground, 3px white outline boxes, four-point sparkles in the gaps. Highlight words in dark purple. |
| 8 | Icon-header pathway cards | 4px dark purple outline, lavender body, white header band with a divider, line icon top right. "Perfect for:" bold, description in italics. Upgrade University's look. |
| 9 | Hexagon steps on a rail | Pale rail behind three hexagons (pink, dark purple, pink), white line icons, closing band in pink. |

## 5. Space and layout logic

**White space.** Content sits balanced on the slide, top to bottom. Never bunch the content high and leave a big blank strip at the bottom: move the boxes down or space them out. A box with a lot of blank space inside is a box that's too big for its words, so move the text up to fill it or resize the box.

**Rows that look paired must be paired.** Never stack two rows with the same number of items (four logo boxes over four text blocks, say) unless each item really belongs to the one above it, because readers assume the box on top matches the text underneath. When the rows aren't pairs, give the second row its own label and a different grid (a 2 x 2 under a row of four, three per line under four), or pair them for real.

## 6. Text on slides

- Never leave a single word or number alone on the last line. Even the lines out.
- Headlines and short subtext run on one line when they fit.
- "and" becomes "&" in headers, subheads, tags, captions and lists; paragraphs keep "and".
- Body text at 19px or more on the 1920 canvas.
- Words on photos must read: no glows or text shadows; only the title sits on an image.
- On picture slides, text sits straight on the calmest part of the image, never in a box or band. Small details go in all caps on that calm part.
- No black, pink or purple highlight boxes behind words.
- On a dark background, every word and every logo is white or a very light colour. Never dark text, gray text or dark purple on a dark ground (Dec 3).
- Cover titles are big: the title fills a good part of the slide (around 90 to 110px on the 1280 canvas), and the details under it stay large enough to read from the back of the room.
- Slide instructions are cut to one short line per step or card.

## 7. Pictures

- Never crop off an image's subject (the fish in the balloon, the whale). Test where the crop falls at every slide size.
- The pink ribbon road picture is never used.
- **Background library: offer it whenever someone asks for visuals.** Every whimsical background we have (looping videos, plus banner loops in 3:1, 4:1 and 5:1) is on one page: https://claude.ai/artifact/CRhAaufH2TBxEeJKoG22LS. When a request needs a picture, a background, a cover or a banner, suggest two or three visuals by ID (say `LB17b`), give this link, and ask which ones they want to use. They can click through, look and choose. Full-size banner files: https://drive.google.com/drive/folders/1I7bplJeM9MiTqdiSAErB3OjZF6ZLaRjz.
- **Check the votes before suggesting a visual** (Dec 23). Silvia and the team vote each visual up or down on that page. In Claude, read the page's saved votes (collection `votes`; fields `item`, `by`, `vote`, `comment`, `at`). Prefer visuals voted up. Never suggest or use one Silvia has voted down: it isn't our caliber. Treat each comment as a note for the next round of visuals, and when the same comment comes up more than once, propose it as a rule here. If the votes can't be read, say so.
- For fresh covers and closers, use Dominique's picks in Cloudinary: `ai-crm/brand-assets/cu-wings-internal-picks` (tag `dominique-pick`).
- **Covers use our strongest imagery** (Dec 3). The cover makes the first impression, so it gets one of the best pictures we have: light, whimsical, bubble gum positive (the pink cloud sheep, AstroCat on a pink cloud, the pink cloud balloon). Never a dark, moody or night picture on a cover. The Hearst HR clock at dusk is the example of what not to do.
- **Image feelings tracker.** How Dominique feels about a picture lives on the asset in Cloudinary, as context keys: `dom_feel` (`love`, `like`, `meh` or `no`), `dom_feel_at` (date), `dom_note` (her words, short) and `dom_uses` (how many decks use it). Search with `context.dom_feel:love`. Before picking a picture, prefer `love`, never use `no`. Record her reaction the moment she gives one.

## 8. Workshop decks

- Every section opens with its own breaker slide: the section title on a full visual.
- Every hands-on block gets one slide that stays up the whole time, with the task written out and a very big countdown.

## 9. Reviewing versions

- Choices between versions go in a Claude artifact with votes (A, B, Both, None) and a comment box.
- A version adapted from feedback always sits next to the old one, labelled OLD.

## 10. What not to copy from the old decks

- Justified body text (wide gaps between words).
- Stickers covering headline letters.
- Two-line labels squeezed into small tabs.
- Two different pinks in one deck.
- Gradient tags, and pink with bright purple in one shape.
- Lonely last words on a line.
- Yellow highlight words.
- Grey tiles with a pink top border (the generic AI look).
- Plain grids of platform screenshots to sell an experience (they never look fun).

## 11. Applied so far

- `Final Upgrade AI - Financial Services Credentials - Nov 2026 - V14 DNA Options.html` (Desktop/General Credentials): the FS credentials with this DNA, A and B options on seven slides for review.
- `Final Upgrade AI - Media Credentials - Nov 2026 - V19.html` and `Final Upgrade AI - Financial Services Credentials - Nov 2026 - V19.html` (Desktop/General Credentials): the short general credentials, with the space and layout rules applied. Use these as the model of the finished look.

## 12. Rules by format

Added Dec 4, 2026, from Dominique's review of the HSBC Group Communications page and PDF. Sections 1 to 11 still apply to every format. Where a format rule below is stricter, it wins.

### 12.1 Every format

- **Never a box in a box.** One level of container. A card holds words, a list, a button or a picture, never another filled or framed box. A label goes on the card's edge (straddle tab) or as a tilted sticker, not in a box inside the card. A coloured section is a full-width band, not a box sitting inside the page with more boxes inside it.
- **Pictures run full bleed.** A picture used as a cover or a section ground runs to every edge. No white frame around it, on screen or in print.
- **Corners.** Cards and boxes 12px. Tabs, stickers, buttons and photo tags are pills.
- **Logo walls look even.** Trim each logo's empty margin, then give every logo the same area (width x height), capped to the tile. Tiles are white with the 2px hairline, so a logo with its own white ground never shows as a box. Compare the row side by side before it goes out: no giant or tiny logo.
- **Firms that are not clients** (BlackRock, Julius Bär, aberdeen) sit in their own row under the label "We have also trained leaders from". The label goes above the row, never beside it.
- **Shared documents are not addressed to one person.** No "For Lisa" eyebrows or "Lucy, feel free to..." in a section a whole client team reads. Names belong in the next steps only.
- **Selling an experience, show the experience.** Upgrade University and any gamified offer are never sold with a grid of platform screenshots. Build the experience itself: the level path, a leaderboard, a weekly mission checklist, a quiz question, short video lessons, skills by team, the coach view, badges and the certificate. Label it as sample data.
- **Numbered option grids use the shared-edge grid** (section 4, pattern 6) with big pink numerals and a short label per item, never grey tiles with a pink top border.
- **Stats sit on pink as white outline boxes** with sparkles in the gaps (pattern 7).
- **One set of page edges.** Every section, band and footer sits on the same container width (the same left and right margins), on screen and in print. Never give one section its own width override: that is how the HSBC next steps drifted to the far left edge of the PDF. Full-bleed bands carry colour to the edges, but their content still sits on the shared container.
- **Bands touch.** Two full-width bands (a colour band and a picture band) sit edge to edge, with no white strip between them. Section spacing applies only between white content.
- **Client logos are current and sharp.** Use the client's current logo (check their own website), at least 2x the size it is shown, never an old or low-resolution file. On a photo, a full-colour client logo sits on a white pill so its white parts don't look cut out.
- **Wordmark proportions.** Check a logo's width to height against the client's own site. Where a client has a long and a short lockup (Evocabank vs Evoca), use the short one in tiles.
- **A full UI/UX review before anything goes out.** Look at every page or slide at its real size, desktop and phone: empty strips, lonely last words, crops through a subject, logo contrast, nested boxes, uneven logos, text addressed to one person.

### 12.2 HTML pages (one-file pages, artifacts, previews)

- One self-contained file. Assets on relative paths.
- A sticky menu with a link to every section, and the active section lit in pink.
- Motion: slow Cloudinary motion textures (boomerang loops) on pink and purple bands, slow drift on whimsical pictures, reveal on scroll. Everything stops for `prefers-reduced-motion`.
- Interactive where it sells: anything that is clickable in the real product is clickable on the page (tabs, levels, a quiz, a checklist that adds points).
- Checks: `scripts/check_colours.py`, no sideways scroll at 390px wide, every image loads, no console errors.

### 12.3 Websites and microsites (The Stage)

- One link and one login per client, opening a landing page with real visuals: a full-bleed whimsical hero with one flat pink panel, then the content.
- Every client page carries a menu, our credentials (client logo walls, the stats band, stage photos, founders) and a next steps band at the end.
- Room to breathe between sections (120px, 72px on a phone); tight 12px gutters inside a row of cards.
- Full-width colour bands for the big moments: dark purple for Upgrade University, pink for next steps.
- Links go out as thestage.finalupgrade.ai. Every page has its tracker.

### 12.4 PDFs

- A4, zero page margin, every page full bleed.
- Print from the same HTML as the page (a print stylesheet), so the PDF mirrors the page section by section. Never a separate, summarised layout unless one is asked for.
- Plan the pages: each page is one group of sections that fits, with the content balanced top to bottom. No blank strip at the bottom, no card split across two pages, no lonely section spilling onto a new page. Fill a short page with a full-bleed picture band.
- Cover: the full-bleed picture, the client's logo top right with the audience and date beside it, our logo bottom left beside the speaker's name and title, and a QR code with the link on its own white tile ("If the bank network blocks it, scan this on your phone").
- Client names appear as their logos, never as plain text.
- Interactive parts print in a "played" state: one mission step ticked, the quiz answered, the leaderboard bars full.
- Before it goes out: render every page to an image and look at each one.

### 12.5 PPT and slides

- 1920 x 1080 canvas, the patterns in section 4, the logo rules in section 2 and the text rules in section 6.
- Every section opens on a breaker slide with a full visual; picture slides run full bleed.
- Text stays live and editable: never bake words into a picture.
- Poppins for titles, Roboto for body. When a .pptx is the deliverable, embed the fonts or use the closest safe fallback and check every slide after export.
- Send the one-page HTML deck preview with every build or revision, and run the line-break check.
