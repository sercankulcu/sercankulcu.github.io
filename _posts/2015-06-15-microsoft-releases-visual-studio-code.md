---
title: Microsoft Releases Visual Studio Code
excerpt: "Visual Studio Code's 2015 debut, Erich Gamma's role, and how the Language Server Protocol and extension marketplace reshaped the code editor ecosystem."
date: 2015-06-15
permalink: /posts/2015/06/microsoft-releases-visual-studio-code/
tags:
  - software
  - programming
  - computing-history
---

A Microsoft code editor that runs on a Mac and on Linux would have sounded like a joke a few years ago. Yet that is what Microsoft announced at its Build conference on April 29, 2015: Visual Studio Code, a free editor for Windows, OS X and Linux, available as a preview the same day. Six weeks later, it is worth a closer look.

### Who built it, and how

The project is led by Erich Gamma. Many programmers know his name from the cover of Design Patterns (1994), the "Gang of Four" book, and as one of the creators of JUnit. He also led the Java tools of the Eclipse IDE at IBM. Gamma joined Microsoft in 2011 and set up a team in Zurich to build developer tools for the web.

That team first built "Monaco", a code editor that runs inside the browser. Microsoft already uses it in several online services, including Visual Studio Online. VS Code takes Monaco and puts it in a desktop application using Electron, the framework from GitHub that was called Atom Shell until it was renamed a few weeks ago. Electron combines the Chromium browser engine and Node.js, so a desktop program can be written in TypeScript, HTML and CSS and run on all three operating systems from one code base. GitHub's own Atom editor uses the same approach.

### What it does today

VS Code sits between a plain text editor and a full IDE. There are no project or solution files; you open a folder and start working. Yet it offers things editors like Sublime Text usually need plugins for:

- IntelliSense code completion, strongest for JavaScript and TypeScript, with C# support through the OmniSharp project;
- Git built in, with a diff view and simple commit tools;
- a debugger, so far mainly for Node.js applications;
- fast search and navigation, such as "go to definition" and "find all references".

It also starts quickly, which cannot be said of the full Visual Studio.

There are clear gaps. The preview has no extension system, so you cannot add support for new languages or tools yourself. And unlike Atom, which GitHub open-sourced last year, VS Code is free to use but its source code is not public.

### Why Microsoft is doing this

The developers Microsoft wants to reach today often write JavaScript, use a Mac, deploy to Linux servers and never open Visual Studio. A free, cross-platform editor is a way to meet them where they are, and to give them a reason to try Azure and TypeScript. It fits the direction Microsoft has taken under Satya Nadella, such as open-sourcing parts of .NET last November.

### My view

I like it more than I expected. It is fast, simple and good at JavaScript and TypeScript. Without extensions, though, it cannot yet replace Sublime Text or Atom for most people, because every developer has a few languages and tools that an editor must support. If Microsoft opens it to extensions, and perhaps to the community, VS Code could become a serious competitor. For now it is a promising preview, and an interesting sign of how much Microsoft has changed.

## Afterwards

In November 2015, VS Code was published as open source under the MIT License on GitHub, and extension support arrived with a marketplace for debuggers, linters, formatters and Git tools. The Monaco editor was also open-sourced separately and became the basis of many browser-based editors, including Azure DevOps, CodeSandbox, StackBlitz and GitHub's web editor (github.dev). VS Code 1.0, the first stable release, shipped on April 14, 2016.

In June 2016 the VS Code team introduced the Language Server Protocol (LSP). Before LSP, every editor (Vim, Emacs, Sublime Text, Atom, Eclipse) built its own language support for every language. LSP defined a JSON-RPC protocol through which one "language server" could give any compatible editor diagnostics, code completion, go-to-definition, find-references, renaming and formatting. Language servers such as pyright (Python), clangd (C/C++) and rust-analyzer (Rust) were later built to this standard, and LSP became the change from VS Code with the widest effect on other editors.

The Remote Development extensions, previewed in May 2019, let VS Code open a folder on a remote machine over SSH, inside a Docker container or in WSL, with the language servers and debugger running on the remote side. In the Stack Overflow Developer Survey 2019, VS Code was the most popular development environment, used by 50.7% of respondents, and it stayed at the top in later surveys. The extension marketplace later also carried AI coding assistants such as GitHub Copilot.

**Sources:** [Visual Studio Code Now Extensible and Open Sourced (InfoQ)](https://www.infoq.com/news/2015/11/vscode-beta/), [Remote Development with Visual Studio Code (VS Code blog)](https://code.visualstudio.com/blogs/2019/05/02/remote-development)
