# one-file-office

[简体中文](README.md) · English

**One HTML file that opens Word, PDF and PowerPoint. Your files never leave your machine.**

Double-click it and it works. No Office install, no Python, no internet, no sign-up, nothing uploaded anywhere.

**[Download one-file-office.html](https://github.com/qianchuan-ai/one-file-office/releases/latest/download/one-file-office.html)** (3.4 MB)

![Light theme](screenshots/light-en.png)

---

## What problem this solves

Someone sends you a `.docx` over chat and your machine has no Word. Or you just want to read one contract, and you are not going to install several hundred megabytes of office software for a single file.

Open a web-based "online preview" instead? That means the file goes to somebody else's server. Contracts, bids, payroll sheets — out the door just like that.

The approach here: keep a 3.4 MB HTML file on your desktop, double-click it when you need it, drop the file in. All parsing runs inside the browser. Your file lives in your own memory from start to finish and disappears when you close the tab.

## How to use

1. Download [`one-file-office.html`](https://github.com/qianchuan-ai/one-file-office/releases/latest/download/one-file-office.html) (or grab it straight from the repo root)
2. Double-click it — it opens in Chrome / Edge / Firefox
3. Drop a file in, or click to pick one

That's it. Want to pass it on? Send that single file; it works the same way over there.

## What it can do

| Format | What you get |
| --- | --- |
| `.docx` | Read it, **edit the body text in place by clicking**, export to PDF when done |
| `.pdf` | Read it, pages load lazily, text is selectable and copyable |
| `.pptx` | Read it, 4:3 / 16:9 detected automatically, fullscreen slideshow with page turns, export to PDF |

Also: Chinese / English UI (Chinese by default) and light / dark theme (light by default). Both choices are remembered in the browser.

![Dark theme](screenshots/dark-en.png)

## Why one file

Because "how do I hand this to someone" is harder than "how many features does it have".

- As an online service: needs a server, a domain, an ICP filing in China, and the user has to trust that you won't take their file
- As an installer: needs code signing, has to survive antivirus, and you ship one build for Windows and another for Mac
- As an npm package: only developers can use it, and ordinary people have no idea how to start it

One HTML file sidesteps all of that. It physically cannot upload your files — there is no networking code in it at all, so it works with the network unplugged.

## What it cannot do

This section matters more than the one above.

- **It is not an Office replacement.** Layout fidelity is judged by "readable", not pixel-perfect. Complex layouts (text boxes, columns, headers and footers, WordArt) will be lost or distorted.
- **PPT renders static slides only.** Animations, transitions and embedded video do not play.
- **Exporting PPT to PDF substitutes fonts your machine does not have.** Change the glyph widths and text may shift. That is a browser limitation: it can only use locally installed fonts.
- **Legacy `.doc` / `.xls` / `.ppt` are not supported.** Only docx / pdf / pptx.
- **Scanned PDFs have no text layer.** They are images; nothing is selectable. Not a frontend bug.
- **Hundreds of pages will eat memory.** Weak machines will stutter, PDFs especially.
- **No Excel support.** Not built, not forgotten.

## Building from source

`src/` holds the template and the dependencies; `src/build_standalone.py` packs them into one HTML file.

```bash
# Python 3.8+ (stdlib only)
python src/build_standalone.py
```

The script reads `src/template.html`, inlines the three libraries under `src/vendor/`, and writes the finished `one-file-office.html`.

To change the UI, edit `src/template.html` and rerun the script. One minute.

## What's inside

| Component | Role | License |
| --- | --- | --- |
| [mammoth.js](https://github.com/mwilliamson/mammoth.js) 1.13.0 | docx → HTML | BSD-2 |
| [PDF.js](https://github.com/mozilla/pdf.js) 3.11.174 | PDF rendering and text layer | Apache-2.0 |
| [pptx-preview](https://github.com/501351981/pptx-preview) 1.0.7 | PPTX slide rendering | ISC |

Plus three small pieces written here: a minimal zip reader (only to read the canvas size out of `presentation.xml` and decide 4:3 vs 16:9), `contentEditable` editing, and `window.print()` for export.

Full third-party notices are in [THIRD-PARTY.md](THIRD-PARTY.md).

**On pptx-preview**: its author states in the README that personal and commercial use are both fine. This project uses the dist artifact published to npm, unmodified, not decompiled, with no claim of copyright. The PPTX rendering capability belongs to the original author.

## Privacy

No network requests. No analytics. No cookies. No accounts.

From the moment a file is picked it exists only in this page's memory, and it is gone when the tab closes.

## License

MIT © 2026 qianchuan
