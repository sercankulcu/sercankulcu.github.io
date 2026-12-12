# Brief: weekly study questions for Programming with C (EN + TR)

Every other course has a study-question deck per chapter. The C course has only four level decks (82 questions, 1–2 per week). Your job: write a full question set for each week you are given, in both languages.

## Files
- Write `tools/c_study/weekly/wNN.py` (English) and `tools/c_study/weekly/wNN_tr.py` (Turkish), NN two digits. Each defines `QUESTIONS = [ ... ]`, a list of dicts in exactly the format of `tools/c_study/part1.py` / `part1_tr.py` (read them first):
  - `dict(kind='mc', title=..., q=..., code=r'''...''' (optional), options=[4 strings], ok=<index 0-3>, why='<letter>: explanation')`
  - `dict(kind='output', title=..., q=..., code=r'''<complete C program>''', answer='<p>...</p><pre>EXACT OUTPUT</pre><p>explanation</p>')`
  - `dict(kind='classic', title=..., q=..., code=... (optional), answer='<p>…</p>' (may include <pre>))`
  - `week` is filled in by the generator; you may include it.
- Start each week's list with that week's existing questions from `part1.py`…`part4.py` (English) and `part1_tr.py`…`part4_tr.py` (Turkish), copied unchanged, then add new ones.
- Build and verify with `python tools/c_study/make_decks.py --weekly NN [NN ...] --check` (run from the repo root `C:\Users\Sercan\Documents\GitHub\sercankulcu.github.io`). It writes the decks `files/c/slides/Week_NN_*_Study_Questions.html` and `files/c/sunumlar/Hafta_NN_*_Calisma_Sorulari.html` and compiles every output question with `python -m ziglang cc -std=c17 -Wall -Wextra`, comparing the real output with the `<pre>` in the answer. It must report `sorunlu: 0`. Output questions must also compile without warnings.

## Content
- About 10 questions per week: roughly 4 multiple choice, 3 output, 3 classic. All on that week's topics, drawn from the week's notes (`files/c/Week_NN_*.html`, `files/c/Hafta_NN_*.html`) and their worked example; vary difficulty from recall to reasoning.
- Multiple choice: four plausible options of similar length (the site checker warns when the correct option is clearly the longest: balance lengths); `why` starts with the letter of the right answer and explains it, and why tempting wrong options are wrong.
- Output questions: short complete programs (≤ 25 lines, ≤ 70 columns) whose output is deterministic and portable (no addresses, no undefined behaviour, no `sizeof(long)`-dependent output, no timing, no uninitialized reads, no reliance on Windows vs Linux differences). If a week's topic is POSIX-only (processes, sockets, threads, epoll) or hardware-only, write output questions on the portable C parts of the week, or use fewer output and more classic questions.
- Classic questions: explain, compare, find the bug, or write a short function; the answer gives a model answer.
- The Turkish file is written in plain textbook Turkish from the Turkish note (use its terms and `tools/c_tr/terimler.json`); it has the same questions in the same order as the English file (same code, same outputs), not a word-for-word translation. Code, identifiers, comments and program output are English in both.
- HTML in strings: escape `<`, `>`, `&` in prose (`&lt;` etc.); use `<code>` for code words. Never write `{{` or `{%` anywhere (write `{ {` in C initializers); never write a word between colons like `:word:`.

## Rules
- Touch only your own `tools/c_study/weekly/wNN*.py` files and the decks the generator writes for your weeks. Do not edit make_decks.py, partN files, notes, the course page or other weeks. Do not commit. Do not use the shared Browser pane.
- Report: per week, number of questions by kind, and the `--check` result.
