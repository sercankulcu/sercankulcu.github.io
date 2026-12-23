---
title: "A Tree Made of Hashes"
excerpt: "How can you check one small piece of a very large file without having the rest of it? Ralph Merkle's hash tree does it with about twenty numbers."
date: 2010-07-26
permalink: /posts/2010/07/a-tree-made-of-hashes/
tags:
  - software
  - programming
  - security
  - technology
---

You download a file of one gigabyte, and the website shows a short line of letters and digits next to it. That line is the *hash* of the file. You compute the hash of your own copy, and if the two are the same, the file is good.

If they are different, you know only that something is wrong. It may be a single bit. You do not know where it is, so you download the whole gigabyte again.

## Smaller pieces

The obvious improvement is to cut the file into pieces and publish one hash for each piece. Now you can check every piece as it arrives and ask again only for the bad ones. An ordinary torrent file works like this. It carries a list with a 20-byte SHA-1 hash for each piece.

The list has its own problem, which is that it grows. If you use small pieces, there are a great many hashes, and you need the whole list, from a source you trust, before you can check anything.

## Hashing the hashes

A *hash tree* solves this by doing the same thing again. Ralph Merkle described it at the end of the 1970s, in work on digital signatures, and it is often called a Merkle tree.

Cut the file into blocks and compute the hash of each one. These are the leaves. Then take them two at a time, put the two hashes side by side, and compute the hash of the pair. You now have half as many. Repeat until only one is left:

```
              root
            /      \
        H(0,1)    H(2,3)
        /   \     /   \
      H0    H1   H2    H3
      |     |    |     |
    block block block block
      0     1    2     3
```

It looks like the trees we draw in a data structures course, but it is not used for searching. The leaves do not hold the data. They hold short summaries of data that lives somewhere else.

The single hash at the top, the root, depends on every bit of the file. If one bit changes in block 2, then H2 changes, so H(2,3) changes, so the root changes.

## Checking one block

Suppose that you trust only the root, and a stranger sends you block 2. To check it you need just two more numbers from him: H3 and H(0,1).

1. Compute H2 from the block you received.
2. Join it with H3 and compute H(2,3).
3. Join H(0,1) with that and compute the root.
4. Compare it with the root you trust.

If they match, the block is right. It does not matter that the stranger also sent you the two extra hashes. If he had lied about them, the result would not match, and with a good hash function he cannot find a lie that does.

You need one extra hash for each level of the tree. A one-gigabyte file cut into blocks of 1 KB has about a million leaves, and a tree with a million leaves has only twenty levels. So twenty hashes are enough to check any block, while the full list would have a million entries. If the file grows to a terabyte, twenty becomes thirty.

## Where it is used

*Tiger tree hash* is the version that some file sharing programs use. It has blocks of 1024 bytes and a hash function called Tiger. There is a proposal for BitTorrent that puts only the root into the torrent file. Git does something related, although its tree follows your folders and is not binary: each folder is stored under a hash that is computed from what is in it, so two versions of a project with the same top hash have the same files.

The same idea helps when two computers want to find out what is different between their copies. They compare the roots. If the roots are equal, they are finished. If not, they compare the two children, and go down only on the side that differs. A million blocks can be compared without sending a million hashes.

One detail is easy to miss when you write it yourself. The program should treat a leaf and an inner node differently, for example by adding a different byte before hashing each kind. Otherwise somebody can present an inner node as if it were a piece of data, and the numbers will still agree.

## Afterwards

Bitcoin, which was a year and a half old when I first wrote about this, had put a Merkle tree into every block, so that a small device can check that a payment is in a block without storing all the others. That made the name much better known than file sharing ever did. BitTorrent has a second version of its protocol now, and in it every file has its own hash tree.
