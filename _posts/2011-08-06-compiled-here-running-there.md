---
title: "Compiled Here, Running There"
excerpt: "Small devices usually cannot compile their own programs. A cross compiler does it for them on your desk, and Buildroot prepares the rest of the system."
date: 2011-08-06
permalink: /posts/2011/08/compiled-here-running-there/
tags:
  - embedded-systems
  - programming
  - open-source
  - software
---

Sooner or later everybody who works with small boards forgets where he is and tries to run the program on his own computer:

```
$ arm-linux-gcc hello.c -o hello
$ ./hello
bash: ./hello: cannot execute binary file
```

Nothing is wrong. The program is fine. It is just not for this machine.

## Two computers

Normally we compile a program on the kind of computer where it will run. With an embedded system that is often impossible. The device may have 32 MB of memory, no keyboard and no room for a compiler. So we compile on a PC, which is called the *host*, and copy the result to the device, which is called the *target*. The compiler that makes this possible is a *cross compiler*. It runs on one kind of processor and produces code for another.

The difference between the two does not have to be the processor. If you build a Windows program on a Linux machine with the same Intel chip, that is cross compiling as well.

If you ever compile a compiler, you will meet three words in place of two. In the GNU world, *build* is the machine where the compiler is being made, *host* is the machine where it will run, and *target* is the machine it will produce code for. For an ordinary program only the first two matter, and there the word *host* means the device. This has confused everyone at least once.

## The compiler is the easy part

A program needs more than a compiler. It needs header files and a C library, and these must belong to the target. This is where most of the trouble comes from. The build finds a header or a library from your PC, takes it because the name is right, and one of two things happens. If you are lucky, the linker complains. If you are not, everything compiles and the device behaves strangely.

The `file` command is a good friend in these moments, because it tells you who a program was made for:

```
$ file hello
hello: ELF 32-bit LSB executable, ARM, version 1 (SYSV) ...
```

Tests are a problem too. Many build scripts like to compile a small program and run it, to find out what the system can do. When you cross compile, they cannot run it, and somebody has to give them the answer by hand.

## Buildroot

You can collect all the pieces yourself: a kernel, a cross compiler, a C library, the basic commands and the start-up scripts. It is an excellent education, and I recommend doing it once.

After that there are tools like *Buildroot*. You open a menu with `make menuconfig`, choose the processor and the packages you want, and type `make`. It downloads the sources of the Linux kernel, binutils, GCC, the small C library uClibc and BusyBox, which puts dozens of ordinary commands into one small program. Then it builds the cross compiler and uses it to build everything else. The first time, this takes long enough for lunch. At the end you have a kernel and a complete file system that you can put on the device.

What I like most is that the whole recipe is a small configuration file. A year later, or on a colleague's computer, the same version of Buildroot with the same file should give you the same system. If you have ever inherited a device whose compiler existed only on the laptop of somebody who left the company, you know what this is worth.

## Afterwards

uClibc stopped being developed, and Buildroot moved to its successor, uClibc-ng. You can also choose glibc or musl. The boards on our desks have become strong enough to compile their own programs, and people do it. For anything large, though, the PC is still much faster, and the message "cannot execute binary file" is still waiting for the first impatient `./hello`.
