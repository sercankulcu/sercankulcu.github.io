# Brief: weekly slide decks for Programming with C (Turkish and English)

Repo: `C:\Users\Sercan\Documents\GitHub\sercankulcu.github.io` (Jekyll / GitHub Pages). The C course (`_teaching/programming-with-c.md`) has 56 weekly lecture notes in two languages but no slide decks. Every other course has a deck per chapter. Your job: write the decks for the weeks you are given, in BOTH languages.

## Sources (read these first)
- The week's notes: English `files/c/Week_NN_<Name>.html`, Turkish `files/c/Hafta_NN_<Ad>.html`. They are the content source: same topics, same worked example, same code, same order. Do not invent new material that contradicts them; you may simplify and choose what fits on slides.
- Style models (read several slides of each side by side before writing):
  - `files/data_structures/sunumlar/Bolum_03_Diziler.html` and its English twin `files/data_structures/slides/Chapter_03_Arrays.html` (approved style, both languages).
  - `files/java/sunumlar/Bolum_02_01_Programlama.html` (a programming-language deck with code traces).
- Deck machinery: `files/c/slides/deck/deck.css` and `deck.js` (copies of the shared deck files; do NOT edit them). Read `deck.js` to see the components: slides (`section.ds-deck__slide`, title slides `ds-deck__slide--title`), `data-title`/`data-section`, kicker, cards, two-column, steps (`ds-deck__steps` with `ds-deck__step` + `ds-deck__stepnote`), code traces (`ds-trace`, `pre.ds-trace__code`, step `data-line`, `data-vars`, `data-out`, `data-stack`), tables, figures, `<details>` answers.

## Files and names
- Turkish deck: `files/c/sunumlar/Hafta_NN_<Ad>.html`, where `Hafta_NN_<Ad>` is exactly the Turkish note's file name (e.g. `Hafta_01_Bilgisayarlar_ve_Arac_Zinciri.html`).
- English deck: `files/c/slides/Week_NN_<Name>.html`, exactly the English note's file name (e.g. `Week_01_Computers_and_Toolchain.html`).
- Asset paths: Turkish deck uses `../slides/deck/deck.css` and `../slides/deck/deck.js`; English deck uses `deck/deck.css` and `deck/deck.js`.
- `<div class="ds-deck" id="ds-deck" lang="tr">` in Turkish, `lang="en"` in English (deck.js shows its UI in that language).
- Copy the page skeleton (ds-guard block, deck wrapper, bar with buttons, script tag) from the Java or Data Structures deck. Keep the `ds-guard` block EXACTLY as in the source deck; never rename anything inside it (an agent once turned `window.top` into `window.total` and locked the live page).
- Front matter, Turkish:
  ```
  ---
  layout: without-sidebar
  title: "Hafta N: <Türkçe başlık>"
  permalink: /files/c/sunumlar/Hafta_NN_<Ad>.html
  excerpt: "C ile Programlama dersi Hafta N sunumu: <doğal Türkçe özet, ≤ 200 karakter>"
  lang: tr
  hreflang:
    tr: /files/c/sunumlar/Hafta_NN_<Ad>.html
    en: /files/c/slides/Week_NN_<Name>.html
  seo_title: "Hafta N: <Türkçe başlık> · C ile Programlama Sunumu"
  og_image: https://sercankulcu.github.io/courses-pdfs/covers/programming-with-c.jpg
  resource: "Presentation"
  course:
    name: "C ile Programlama"
    url: "/teaching/programming-with-c/?lang=tr"
  ---
  ```
  English: same shape with `title: "Week N: <English title>"`, `permalink: /files/c/slides/Week_NN_<Name>.html`, excerpt "Programming with C, Week N slides: …", `lang: en`, `seo_title: "Week N: <English title> · Programming with C Slides"`, course name "Programming with C", url `/teaching/programming-with-c/?lang=en`. Titles: take them from the notes' `<h1>` (Turkish note for Turkish, English note for English).
- Create only your decks. Do not edit the notes, the course page, deck.js/deck.css or other courses.

## Shape of a deck (about 22–32 slides)
1. Title slide: `<h1>Hafta N: …</h1>`, subtitle "C ile Programlama" / "Programming with C", agenda chips (4–7 topics), `<small>Sercan KÜLCÜ · Giresun Üniversitesi</small>` (English: "Giresun University").
2. Learning outcomes (Öğrenme çıktıları / Learning outcomes), 4–6 items, from the note.
3. The note's main sections in order, each as 2–6 slides with a `data-section` name. Prefer one idea per slide; short bullets; a figure or a card grid where the note has one.
4. The week's worked example: build it up over several slides; use at least one step-by-step code trace (`ds-trace`) where the program's state changes (variables, output, call stack). Traces must match the code exactly (line numbers, values, printed output).
5. Common mistakes (Sık yapılan hatalar / Common mistakes): 1–2 slides with the wrong code and the fix, or the compiler diagnostic and what it means.
6. 2–4 "Try it" exercise slides (Kendin dene / Try it) with the answer inside `<details>` (as in the model decks). Answers must be correct; if an exercise asks for program output, compile and run it (see Verification).
7. Summary (Özet / Summary): 5–7 key points.
8. Sources (Kaynaklar / Sources): the references the note uses (C standard, K&R, King, cppreference …) as a short list.
9. Closing title slide "Son" / "The End" with: next week's deck name and link (same folder), the week's notes (Turkish deck → `../Hafta_NN_<Ad>.html`, English deck → `../Week_NN_<Name>.html`), the glossary (Turkish `../Sozluk.html`, English `../Dictionary.html`) and the code folder in the repo `https://github.com/sercankulcu/programming-with-c/tree/main/weekNN_…` (folder name: the note links to it; copy that link).

Do not put any slide that links from the English deck to a Turkish page or vice versa.

## Language
- Turkish deck: plain, clear textbook Turkish as in the Turkish notes (they already settled the terms: use the note's terminology and `tools/c_tr/terimler.json`). No translationese, no rhetorical slogans, no "X değil, Y'dir" punchlines, headings as noun phrases, not commands. Address the student with "siz" only where the note does; prefer impersonal phrasing.
- English deck: direct, plain textbook English like the English notes (K&R / King tone). Not a translation of the Turkish deck: each deck is written from its own note; the two must match in content, slide count and order, not word for word.
- Slide text is short. If a slide overflows (more than ~9 bullet lines, code longer than ~22 lines or wider than ~70 characters), split it.

## Code
- All code, identifiers, comments and printed output are English in both decks, identical to the notes and the repo. Do not translate code into Turkish.
- Use `<pre class="ds-deck__code">` (or the trace `pre`) with HTML-escaped `<`, `>`, `&`.
- Every program or fragment whose output you show must be real: compile with `python -m ziglang cc -std=c17 -Wall -Wextra file.c -o file.exe` and run it; the shown output must match. Fragments taken verbatim from the notes are already verified.

## Hard rules (the live site breaks otherwise)
- Inline `<script>`/`<style>`: never write `//` line comments in scripts (the HTML is compressed to one line); use `/* */`. Prefer no inline script at all (deck.js does the work).
- Never write `{{` or `{%` anywhere (Jekyll Liquid). In C code this matters: `int a[2][2] = {{1, 2}, {3, 4}};` must be written with a space, `{ {1, 2}, {3, 4} }`, or as `&#123;&#123;`.
- Never write a word between two colons like `:word:` (jemoji). Watch C labels and `::`.
- No inline styles that hard-code colours: use the deck's CSS variables (`var(--ds-accent)`, `--ds-hot`, `--ds-good`, `--ds-bad`, `--ds-muted`, `--ds-surface`). If you need a few extra rules, put them in a `<style>` block with classes prefixed `cNN-` (NN = week).
- Do not commit, push, stash or reset. Use your own subfolder under the scratchpad for scripts and C test files: `C:\Users\Sercan\AppData\Local\Temp\claude\7124c11a2bd23ac0\c11f1130-2317-4334-bfff-5d20b38079f6\scratchpad\cdeck_<weeks>\`.

## Decisions settled by the Week 1 pilot
- Reference the approved pilot decks for look and density: `files/c/sunumlar/Hafta_01_Bilgisayarlar_ve_Arac_Zinciri.html` and `files/c/slides/Week_01_Computers_and_Toolchain.html`. The pilot built them with a small generator (shared SVG templates, a `c01-at-N` class for the highlighted box per step) kept at `scratchpad\cdeck_01\build.py` with `tr.src.html` / `en.src.html`; reuse that approach if it helps, with your own `cNN-` prefix.
- Sources: if the note cites nothing, give a short standard list: the C standard (C17), K&R 2nd ed., K. N. King *C Programming: A Modern Approach* 2nd ed., cppreference, plus one source specific to the week if obvious (e.g. CS:APP for machine-level topics, GCC manual for options).
- Compiler messages: show the real Clang output from the verification compiler on the slide; where the note quotes GCC wording, put the GCC wording in a small foot line. Messages you cannot reproduce on Windows (e.g. linker `-lm` errors) may be taken from the note.
- Traces: a program without variables may trace the call stack and output only.
- New short exercise programs are allowed if they stay inside the week's topic and their output is verified by running them.
- Turkish exercise heading: "Kendin Dene" (title case like the other headings).
- The `:word:` rule also catches text like `file:line:column`; write such things in prose or with spaces.
- Write the Turkish deck's prose from the Turkish note (its sentences and terms), not by machine-replacing the English deck's prose; sharing code, figures and structure between the two through a generator is fine. A script-translated Turkish deck reads like a translation.
- Do NOT use the shared Browser pane tools (mcp__Claude_Browser__*): several agents run at once and navigate each other's tabs away. For layout checks use headless Edge via Playwright (as the week 6–7 agent did) or skip visual checks and keep slides within the size limits above.
- Local preview: deck.js runs only on allowed hosts; preview with a localhost server. If a deck shows fewer slides than expected, reload (a truncated response was seen once).

## Verification (each deck)
1. Slide count and section order equal in the Turkish and English deck of the same week.
2. Extract inline scripts (if any) and `node --check` them; confirm no `{{`, `{%`, `:word:`.
3. In the English deck, no Turkish characters `[çğıİöşüÇĞÖŞÜ]` except in the ds-guard copyright comment and personal names.
4. Every `data-line` in a trace points to an existing line of its `pre`; every shown output was produced by running the code.
5. Report: files created, slide counts, which programs you compiled, anything you were unsure about.
