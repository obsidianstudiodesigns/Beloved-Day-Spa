# Beloved Spa website

One-page site for Beloved Day Spa (Beloved Spa), 8 Rivier Street, Middelburg, Mpumalanga.

Live: https://obsidianstudiodesigns.github.io/Beloved-Day-Spa/

Designed by [Obsidian Studio Designs](https://obsidianstudiodesigns.co.za/).

## How the site is built

The HTML pages are generated. Do not edit `index.html`, `privacy.html`, `terms.html` or `404.html` by hand.

- `tools/build.py` holds all the words, phone numbers, the treatment menu, the team and the gallery list. Edit it, then run:

  ```
  python tools/build.py
  ```

- `tools/make_assets.py` makes every image (photo crops, emblem, favicons, the WhatsApp/Facebook share image) from the source files in `research/`, which stay out of git. Run it only when images change:

  ```
  python tools/make_assets.py
  ```

- `assets/style.css` is the design, `assets/site.js` the menu, tabs, lightbox and mobile booking button.

Fonts are self-hosted in `assets/fonts/` (Marcellus, Albert Sans, Pinyon Script, all SIL Open Font License). Icons are Phosphor (MIT), copied into `tools/icons/`.

### Common edits

- **Phone numbers or team:** `SALON`, `TEAM` near the top of `tools/build.py`.
- **Treatments:** the `MENU` list in `tools/build.py`. Each tab has a photo, a short intro and groups of treatments with optional notes.
- **Gallery:** add the photo to `research/fb/`, add a crop to `WORK` in `tools/make_assets.py`, add the same name and a description to `WORK` in `tools/build.py`, run both scripts.
- **Share preview (WhatsApp/Facebook):** `assets/img/og-image.jpg`, made by `make_assets.py`. WhatsApp caches previews, so a changed image can take a while to show.

## To confirm with the client

- Team portraits are cut from the spa's own team poster. If they send the original photos, swap them in `tools/make_assets.py`.
- Opening hours. Facebook only shows "Open now", so the site says "By appointment" and shows no hours.
- Prices. Only "lash extensions from R330" is shown, taken from their lash flyer. Everything else asks clients to WhatsApp for a quote.
- Whether Marietjie (064 682 2939), Nicolette (082 722 3514), Mirriam (071 277 4340) and Chantal (076 788 0230) all use WhatsApp on those numbers.
- Marietjie's number: most flyers say 064 682 2939, but the spa party flyer says 064 628 2939. The site uses 064 682 2939.
- Mirriam's name: the team poster spells it Mirriam, the holiday flyer spells it Miriam. The site uses Mirriam.
- The mobile service ("We can come to you"): the site says anywhere in Middelburg, books through Chantal's number as on the flyer, and shows no call-out fee.
- Whether the girly spa parties are for adults, children or both. The site does not say.
- The wax list was read from the flyer; "Half leg wax" is a best guess at one line.
- The NB Lashes Brow & Beauty Studio (Delmas) story in the "A salon that makes you feel at home" section.
- Whether nblashesmdb@gmail.com is still the right email.
- The Fresha booking link on Facebook is dead (410), and the WhatsApp group linked there is the old Delmas group, so neither is used.
- A custom domain, if they want one. Then update `SITE` in `tools/build.py`, rebuild, and add a CNAME.
