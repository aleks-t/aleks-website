# Aleks Tsatskin — Personal Website

Aleks Tsatskin's personal site: a short intro, a bio, a bookshelf, and a portrait that changes hairstyle when you click it.

## Where it is

- **Folder:** `Desktop/aleks-website`
- **The site:** `index.html`. Text, styles, drawings and code are all in this one file. Double-click it to open it.
- **`public/experience/index.html`:** indexable professional experience and selected programs.
- **Deployment:** GitHub Pages builds the site on pushes to `main`, using the existing custom domain.

Run `npm run build` to prepare the site for GitHub Pages. The output is in `dist/`.

## What's on the page

| Part | What it does |
|---|---|
| Menu | Switches between intro, bio, philosophy, current role, bookshelf and hair theory |
| Portrait | Click it for a new hairstyle and caption |
| Bio | Ends with "Find me on LinkedIn or email me" |
| Bookshelf | Shows one book. "[click for another book I've read ↻]" shows the next |

## How the random parts work

Each visitor gets their own shuffle, remembered in their browser.

- **Books:** 512 books at the initial import. All of them show once before any repeats.
- **Captions:** 120 captions. All of them show once before any repeats.
- **Hair:** seven regular cuts are shuffled. An eighth, the fresh haircut, only appears with captions about shipping or landing a project.

To start fresh while testing, open the page in a private window.

## The email link

- The address is stored scrambled, so simple spam bots can't read it in the code. A determined bot could still get it.
- Clicking opens the visitor's email app and copies the address. The bio fades to a copy confirmation for four seconds.

### Change the email address

1. Open the site in Chrome, then open the console (`Option + Command + J`).
2. Paste this with your new address in it, and press Enter:

   ```js
   btoa([...'you@example.com'].reverse().map((c, i) => String.fromCharCode(c.charCodeAt(0) ^ (i * 7 + 83) % 128)).join(''))
   ```

3. In `index.html`, search for `scrambledEmail =` and replace the text between the quotes with the result, without its own quotes.
4. Click "email me" to check it.

## Updating the bookshelf

The current website bookshelf is the curated list in `index.html`. The original Apple Books export had 850 entries, including duplicates. `books-seen.json` records the 842 distinct title/author pairs from that export, so future imports preserve the earlier decisions and cleaned-up titles. `books-ignore.json` records the excluded title/author pairs, including *Small Bets Sales Safari*.

For a future Apple Books export with the same JSON format (an array of objects with `title` and `author`), run from this folder:

```sh
python3 update_books.py "/path/to/new-export.json" --dry-run
python3 update_books.py "/path/to/new-export.json"
```

Without an export path, the script uses `../Apple Books - All Titles with Authors.json`. Save a fresh export at that path and rerun the script to append newly encountered books. Existing titles are kept as curated, even if absent from a new export. Add a title and author to `books-ignore.json` to exclude it from future imports and remove an exact matching book from the site on the next run. Keep the seen list and ignore list with the project when moving it or committing changes.

The export contains title and author only, so it cannot distinguish finished books from unread books. Use an export of completed books or update the ignore list as needed.

## Other edits

Make a copy of `index.html` first, then open it in a text editor and search for:

| To change | Search for |
|---|---|
| Page text | `data-page="intro"`, `data-page="bio"` and so on |
| LinkedIn link | `linkedin.com` |
| Books | `const books` |
| Captions | `const programs` and `const teams` |

Each book looks like this:

```json
{"title": "The Light Ages", "author": "Seb Falk", "subject": "..."}
```

Keep titles plain: no ISBNs, editions, "e-book" or "boxed set". The page hides ISBNs by itself, but not the other labels.

## Browser check

Checked in December 2026 in Chrome, Firefox and Safari, at 10 screen sizes from small phones to large desktops.

- Nothing overflows sideways, and normal phones and laptops don't need scrolling.
- Very small phones and sideways phones scroll a little.
- A few very long book titles push the menu down slightly.
- Opera wasn't tested. It uses the same engine as Chrome.
- Clicking the email link was only tested in Chrome.

## Still to check

- [ ] The six books split out of box sets: *Steve Jobs*, *Benjamin Franklin*, *Einstein*, *Fooled by Randomness*, *The Black Swan*, *Antifragile*. Remove any you haven't read.
- [ ] *The Harvard Classics* is a huge collection. Keep it only if you've read it.
- [ ] *The Tale of Peter Rabbit* replaced "The Peter Rabbit Collection".
- [ ] Click LinkedIn and check that it opens the right profile.
