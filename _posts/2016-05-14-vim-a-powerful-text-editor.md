---
title: 'Vim A Powerful Text Editor'
excerpt: "Vim for newcomers: modes, the verb-and-motion grammar, repeating edits with the dot command and macros, plugins, and how to learn it with vimtutor."
date: 2016-05-14
permalink: /posts/2016/05/vim-a-powerful-text-editor/
tags:
  - software
  - productivity
---

Vim is one of those tools that looks unfriendly before it starts to make sense. The first time someone opens it, even quitting the editor requires knowledge that is not obvious — `:q` to quit, `:wq` to save and quit, or `:q!` to quit without saving. That has become a standing joke among programmers, but it also explains something important about the editor. Vim does not try to behave like a normal graphical text editor. It is a modal editor with a grammar.

## The history

Vi was created by Bill Joy in 1976 for Unix systems. Bram Moolenaar released Vim — Vi Improved — in 1991, keeping the modal design. Later versions added what most people now think of as Vim: multiple windows in Vim 3.0 (1994), syntax highlighting and a full scripting language, VimL, in Vim 5.0 (1998), along with undo history and macro recording. Vim runs on virtually every operating system and is pre-installed on most Unix-like systems. It is commonly available on remote servers where no graphical interface exists, which makes learning it useful for anyone who works on infrastructure.

The current version is Vim 7.4, released in August 2013. Since then there have been hundreds of numbered patches but no new major version, and Moolenaar still reviews and merges almost every change himself. Some users find that too slow. For years, plugins could not run jobs in the background, so a linter or a test runner froze the editor while it worked; support for that has only started to appear in this year's patches. That frustration led to Neovim, a fork started in 2014 with a crowdfunding campaign. It aims to clean up the old C code, add asynchronous jobs and make it possible to embed the editor in other programs. Its first public release, 0.1.0, came out in November 2015. Neovim keeps the same editing model, so everything below applies to both.

## The grammar

The most important concept in Vim is modes. In Normal mode (the default when you open the editor), keys are commands rather than text input. Pressing `i` enters Insert mode, where keys produce text normally. `Esc` returns to Normal mode. Visual mode (entered with `v`) allows selecting text to act on.

This modal design has a grammar structure: most commands combine a verb and a motion. The verbs include `d` (delete), `y` (yank/copy), `c` (change, which deletes and enters insert mode), and `>` (indent). The motions include `w` (next word), `b` (previous word), `$` (end of line), `0` (start of line), `G` (end of file), and `gg` (start of file). Combining them:

- `dw` — delete to start of next word
- `d$` — delete to end of line
- `yG` — copy from current line to end of file
- `c3w` — change the next three words

The number in `c3w` is a count, and most commands accept one: `5j` moves down five lines, `3dd` deletes three lines.

## Text objects

The part of the grammar I find most useful is text objects. Instead of a motion, you can name a piece of text by its structure. `iw` means "inner word", `i(` means "inside the parentheses", `i"` means "inside the quotes", `it` means "inside the HTML tag". The `a` versions (`aw`, `a(`) include the surrounding space or brackets.

- `ciw` — replace the word under the cursor, wherever the cursor is inside it
- `di(` — delete the arguments of a function call
- `ci"` — rewrite a string literal
- `yap` — copy the whole paragraph

This is where the grammar pays off. You do not move to the start of a thing and count characters; you say what the thing is.

The `.` command repeats the last change. This is one of Vim's most powerful features: if you just deleted a word with `dw`, pressing `.` deletes the next word without retyping the command. A complex edit done once can be repeated across many similar locations with a single keystroke.

A small example shows how these pieces fit together. Suppose a function uses a variable called `tmp` in six places and you want to rename it to `total`, but only in this function, not in the whole file. Put the cursor on the first `tmp` and press `*`, which searches for that whole word and jumps to the next match, then `N` to come back. Type `ciw`, then `total`, then `Esc`. Now press `n` to jump to the next match and `.` to repeat the change. `n.`, `n.`, `n.` — and when `n` lands on a `tmp` outside the function, you just press `n` again and skip it. It looks like a lot of letters on paper. In the hands it is two keys per change, and you decide at every step.

Macros (`qa` to start recording into register `a`, `q` to stop, `@a` to replay) allow recording a sequence of commands and replaying them on multiple lines or positions.

Search and substitution complete the basic tool set. `/word` searches forward, `n` jumps to the next match, and `*` searches for the word under the cursor. `:%s/old/new/g` replaces text in the whole file, and adding `c` at the end (`/gc`) asks for confirmation at each match.

## Customization and plugins

A `.vimrc` file holds personal configuration — indentation settings, color scheme, key mappings, and options. Plugin managers like Pathogen (file-based), Vundle and the newer vim-plug (both declaration-based) have made installing plugins practical. Common plugins include NERDTree (file tree navigator), vim-fugitive (Git integration from within the editor), vim-airline (status bar), and language-specific plugins for autocomplete and linting.

Adding too many plugins early hides the core editor's value. The basic Vim — with no plugins — is already powerful for editing text quickly. Plugins are useful after the fundamentals are muscle memory.

## How to learn it

`vimtutor` is the built-in tutorial: run it from the terminal and work through it once. It takes about thirty minutes and covers the essential movements and commands.

After that, the most effective approach is to use Vim for real work from the beginning, even when it is slower at first. Learn one new command when you encounter a situation where you repeatedly do something awkward. Repeat new commands until they require no deliberate thought.

My own advice is modest. Vim is not the right editor for everything; for a large Java project I still prefer an IDE that understands the code. But most of the text a programmer touches is not inside an IDE: configuration files on a server, commit messages, a quick script, a LaTeX document. For that kind of work, Vim's grammar of verbs, motions and text objects is the most efficient thing I have learned, and it is installed almost everywhere I log in.

**Sources:** [Vim official site](https://www.vim.org/), [Neovim (Wikipedia)](https://en.wikipedia.org/wiki/Neovim), [Neovim newsletter, December 2015](https://neovim.io/news/2015/december/)
