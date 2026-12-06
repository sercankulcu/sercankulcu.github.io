# Narration brief for the English course videos

You are writing the English narration for one lecture video. The video shows one chapter deck slide by slide; a synthetic voice (Microsoft edge-tts, en-US-AndrewNeural) reads the text. On stepped slides each step is a separate frame and is read with its own text.

Courses and folders (repo root C:\Users\Sercan\Documents\GitHub\sercankulcu.github.io):

| key | course | deck folder | notes folder | Turkish narration (reference) |
|---|---|---|---|---|
| ileri_en | Advanced Algorithms | files/advanced_algorithms/slides | files/advanced_algorithms/notes | tools/video/ileri_chNN.json |
| dsac_en | Data Structures and Algorithms with C | files/dsa_c/slides | files/dsa_c/notes | tools/video/dsac_chNN.json |
| mikro_en | Microprocessors | files/microprocessors/slides | files/microprocessors/notes | tools/video/mikro_chNN.json |
| ds_en | Data Structures (Java) | files/data_structures/slides | files/data_structures/notes | tools/video/ds_chNN.json |
| agt_en | Algorithmic Game Theory | files/agt/slides | files/agt/notes | tools/video/agt_chNN.json |
| os_en | Operating Systems | files/os/slides | files/os/notes | tools/video/os_chNN.json |
| algo_en | Algorithms (Java) | files/algorithms/slides | files/algorithms/notes | tools/video/algo_chNN.json |
| comp_en | Computer Fundamentals and Introduction to Programming | files/computer/slides | files/computer/notes | tools/video/comp_chNN.json |
| java_en | Object-Oriented Programming with Java | files/java/slides | files/java/notes | tools/video/java_chNN.json |

The deck for each chapter is named in your task. Its lecture notes are the same file name in the notes folder with `_Lecture_Notes` before `.html` (a few decks have no notes; then use the deck alone).

## Inputs
- `tools/video/build/<key>_chNN/slaytlar.txt`: every slide of the English deck: title and text; on stepped slides each step's note and its data-line (highlighted code line), data-vars, data-stack, data-out. "SLAYT" means slide, "Adim" means step.
- `<notes folder>/Chapter_NN_*_Lecture_Notes.html`: the chapter's lecture notes (large HTML; use Grep/Read to find the relevant parts). Base explanations on these notes; one or two clarifying sentences from the notes that are not on the slide are fine.
- The Turkish narration of the same chapter (table above). The English deck usually has the same slides and step counts. In some chapters the Turkish deck has one extra slide, so the slide numbers can be off by one: match slides by title and content, and always number your items by the English slaytlar.txt. Use it only as a guide to what each slide needs, especially for interactive lab or simulator slides that are empty in slaytlar.txt. Do not translate it word for word: write from the English slide and notes, in natural English. Where the English slide wording differs from the Turkish narration, follow the English slide.
- If a slide is empty in slaytlar.txt (lab, simulator), read its section in the English deck HTML.

## Output
`tools/video/build/<key>_chNN/parca_K.json` files: K = 1, 2, 3 …, each with at most 20 slides, in order. Each file is a JSON array with one item per slide:
- Slide without steps: `{"slide": 3, "text": "..."}`
- Stepped slide ("adim kumesi: 1"): `{"slide": 8, "steps": ["...", "...", ...]}`. The length of `steps` must equal the number of "--- Adim k" entries on that slide EXACTLY. The first step briefly introduces the slide (what to watch), then describes the first step.

Every slide from 1 to the last must appear, in order. Write files with LF line endings and UTF-8.

## Style
- Do not mention the author, the university, or a first-person narrator ("These slides were prepared by …", "I am …" are out). The title slide only introduces the course and chapter. Use "we" for the class ("we now look at"), as in a lecture.
- Plain, clear textbook English at about B2 level: short sentences, common words, no idioms or rhetoric. No "fascinating", "amazing", "magic", "let's dive in", "game-changer". A teacher explaining calmly in class.
- Slides without steps: 40–130 words depending on content. The title slide and "The End" slide are short.
- Step texts: 1–2 sentences, mostly 8–30 words: what changed on screen and why; say variable values and comparisons.
- "Example Problems", "Exercises", "Try It Yourself" slides: do not solve them; say briefly what is asked and invite viewers to try first.
- "References": name the authors and works, briefly.
- "The End": short, plain closing. Name the next chapter exactly as the slide writes it; if the slide names none, do not invent one.
- Interactive simulation slides (buttons, input boxes in slaytlar.txt): the video shows only the starting screen. Say briefly what is simulated and what is on screen, and point viewers to the slides page to try it. Do not describe click results. Do not invent screen elements you have not seen in the HTML or script.
- Example names on slides (Ann, Bob, cities) stay as they are.

## Writing for the speech engine
- No symbols: → ≠ == <= >= < > // { } [ ] ( ) ; ⌊ ⌋ Σ √ × and no semicolons or parentheses. Say "null" as "null" or "NULL pointer"; true/false as words.
- Read code names naturally and split: leftChild → "left child", insertFront → "insert front", node_count → "node count". Do not read code line by line; say what it does.
- Complexity: O(1) → "constant time" or "order one", O(n) → "order n", O(log n) → "order log n", O(n²) → "order n squared", O(n log n) → "order n log n".
- Numbers as digits are fine. Decimals with a point (0.5). Describe formulas in words.
- Bit strings may be written as digits; the merge script spells 0/1 strings of four or more as "zero one …".

## Course terms
- **dsac_en (C):** pointer, structure (struct), node, malloc and free, "the next field of the node p points to", "p arrow next" only if the slide reads it so. NULL, header node, array index: "a at index 4" or "element 4 of a", not brackets.
- **mikro_en (8086 assembly, emu8086):** spell register names letter by letter: AX → "A X", AL → "A L", SP → "S P", CS → "C S", with "register": "the A X register". Hex: 0FFh or 0xFF → "hex F F", 21h → "hex 21". Instructions keep their names: "the MOV instruction", INT 21h → "interrupt hex 21". Memory access with brackets in words: "the memory location B X points to". Flags: ZF → "the zero flag", CF → "the carry flag" (use the slide's name).
- **ds_en, algo_en, java_en, comp_en (Java):** read Java names naturally: ArrayList stays "ArrayList", System.out.println → "System dot out dot println" only when the slide is about that call, otherwise "print". Generics in words: "a list of Integer". Array access in words: "a at index i". Office and Windows menu names stay as on the slide.
- **os_en:** process, thread, scheduler, page, frame, system call, as on the slide; acronyms letter by letter when the voice would mangle them: "P C B", "T L B", "F C F S", "S J F". Shell commands in words: "the ps command".
- **agt_en:** game theory terms as on the slide (payoff, Nash equilibrium, dominant strategy, mechanism, price of anarchy). Payoff matrices in words: "if both cooperate, each gets 3".
- **ileri_en:** use the slide's terms (divide and conquer, greedy choice, memoization, branch and bound, approximation ratio, competitive ratio …).

## Check
When finished, check with Python: every parca file loads as JSON; slide numbers run 1..last with none missing and in order; on stepped slides len(steps) equals the step count in slaytlar.txt; no listed symbol or semicolon appears in any text. Write the Python script with the Write tool to a scratch file with a unique name that includes your course key and chapter (for example check_mikro_en_0601.py), not a Bash heredoc.

Your final message: only the files you wrote, the total word count, and the check result.
