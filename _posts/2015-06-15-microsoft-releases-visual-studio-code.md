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

Microsoft announced Visual Studio Code at Build 2015 on April 29, 2015 and released it as a free public preview the same day. The project was led by Erich Gamma — one of the Gang of Four (co-author of Design Patterns: Elements of Reusable Object-Oriented Software, 1994) and the original creator of JUnit — who had joined Microsoft in 2011 specifically to build a new developer tool for the web era. VS Code was built on GitHub's Electron framework (then called "Atom Shell," renamed Electron in 2015), which wrapped Chromium's rendering engine and Node.js in a single bundle, enabling a cross-platform desktop application built in TypeScript, HTML, and CSS — running on Windows, macOS, and Linux from the same codebase. The Monaco editor component was VS Code's text editing core.

VS Code's extension marketplace (extensions.visualstudio.com) was the distribution mechanism for debuggers, linters, formatters, and Git tools.

## Afterwards

VS Code itself was published as open source under the MIT License on GitHub (github.com/microsoft/vscode) in November 2015. The Monaco editor component was separately open-sourced and became the basis for browser-based code editing in Azure DevOps, GitHub's web editor (., now github.dev), CodeSandbox, StackBlitz, and many other web IDEs. VS Code 1.0, the first stable release, shipped on April 14, 2016.

The Language Server Protocol (LSP, June 2016, designed by the VS Code team) was the engineering decision that most broadly influenced the editor ecosystem beyond VS Code itself. Before LSP, every code editor (Vim, Emacs, Sublime Text, Atom, Eclipse) implemented its own language intelligence tooling for each supported language. LSP defined a JSON-RPC protocol by which a "language server" could communicate with any LSP-compatible editor, providing diagnostics, code completion (IntelliSense), go-to-definition, find-references, rename-symbol, and format-document as standardized JSON messages. The TypeScript Language Server was the first production LSP implementation; subsequently Pylance/pyright (Python), clangd (C/C++), rust-analyzer (Rust), and language servers for Go, Java, Ruby, and dozens more were built to the LSP standard. The extension marketplace became the distribution mechanism for SSH integrations and AI assistants as well. The Remote Development extensions (May 2019 preview) allowed VS Code to open a folder on a remote machine via SSH, inside a Docker container, or in WSL, running all language server processing and debugging on the remote side while the VS Code UI ran locally. The Stack Overflow Developer Survey 2019 ranked VS Code as the most popular IDE (50.7% of respondents), a position it has maintained in every subsequent annual survey. GitHub Copilot (June 2022 GA) integrated AI code completion as a VS Code extension with over 1 million users by early 2023. VS Code became the dominant code editor within 4 years of its 2015 preview release.

**Sources:** [Visual Studio Code Now Extensible and Open Sourced (InfoQ)](https://www.infoq.com/news/2015/11/vscode-beta/), [Remote Development with Visual Studio Code (VS Code blog)](https://code.visualstudio.com/blogs/2019/05/02/remote-development)
