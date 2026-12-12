# Brief: fix known errors in the Programming with C notes and code repo

While writing the weekly slide decks, agents found errors in the course notes and example code. The owner asked to fix the notes and the code repository accordingly. Each issue below is assigned to one agent.

## Where things are
- Notes: English `C:\Users\Sercan\Documents\GitHub\sercankulcu.github.io\files\c\Week_NN_<Name>.html`, Turkish `files\c\Hafta_NN_<Ad>.html`. Both must be fixed; they must stay consistent (same code, same claims), each in its own language and style (Turkish: plain textbook Turkish, use the note's existing terms and `tools/c_tr/terimler.json`; no translationese).
- Code repo (freshly cloned): `C:\Users\Sercan\Documents\GitHub\programming-with-c\weekNN_...\` (C files, Makefile, README.md). Code shown in the notes must stay byte-identical to the repo files it quotes; the Turkish note uses the same English code as the English note.
- Slide decks (already published): `files\c\sunumlar\Hafta_NN_*.html` and `files\c\slides\Week_NN_*.html`. Several decks contain a foot line or remark of the form "the notes say X, but…" or work around the note's error. After fixing the note, update those deck remarks so they no longer contradict the fixed note (keep the deck otherwise as is). If a deck was built by a generator in `C:\Users\Sercan\AppData\Local\Temp\claude\7124c11a2bd23ac0\c11f1130-2317-4334-bfff-5d20b38079f6\scratchpad\cdeck_*`, you may edit the HTML directly; the generator need not be rerun.
- The repo has a CI script `ci/build.sh` (Linux/macOS, gcc and clang, -Werror). Keep code warning-free under `-std=c17 -Wall -Wextra -pedantic` where the week's Makefile uses those flags.

## How to fix
- Fix the actual error with the smallest change that makes the notes, code and explanation correct. Prefer fixing code + text together over adding caveats. Where the issue is a platform difference (Windows LLP64 vs Linux LP64) or a compiler difference (GCC vs Clang), make the code portable if that is natural (e.g. `long long` / `int64_t`), otherwise add one short, plain sentence in the note that names the condition.
- Keep line numbers consistent: if a code change shifts lines and the note quotes line numbers (diagnostics, sanitizer reports), update those numbers.
- Verify every changed C file: `python -m ziglang cc -std=c17 -Wall -Wextra -pedantic <files> -o x.exe` and run it when it runs on Windows; for POSIX/Linux-only code use `python -m ziglang cc -target x86_64-linux-gnu -std=gnu17 -fsyntax-only` (or the week's Makefile flags). If output shown in the note changes, update it from a real run (Linux-only output: reason it out carefully and say in your report it was not run).
- Hard site rules: never write `{{` or `{%` in the HTML; never write a word between colons like `:word:`; no `//` comments inside inline `<script>`; keep the `ds-guard` block untouched.
- Do NOT commit or push in either repo. Do not run `tools/make_book.py`. Use your own scratch folder `...\scratchpad\cfix_<group>\`. Do not use the shared Browser pane.
- After editing a pair of notes, check that every `<pre>` code block of the Turkish note equals the English note's (if `tools/c_tr/duzenle.py` has a check mode, use it; otherwise compare with a small script).

## Report
Per issue: what you changed (notes TR/EN, repo files, decks), how you verified it, and anything left open.
