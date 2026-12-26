---
title: 'RSS And The Quiet Pleasure Of Following The Web'
excerpt: "RSS feeds and a feed reader gather new posts in one place and give you control of your reading list; the post also weighs excerpt-only feeds and unread counts."
date: 2006-07-16
permalink: /posts/2006/07/rss-and-the-quiet-pleasure-of-following-the-web/
tags:
  - web
  - internet
---

Imagine that you like twenty websites, and that each of them publishes something about once a week. Every morning you open them one after another. On an average day three have something new, and the other seventeen show you what they showed you yesterday. Tomorrow you will do it again, because you cannot know in advance which three it will be.

Twenty is a modest number, too. Technorati, which counts blogs, says that a new one is born every second and that their number doubles roughly every six months. RSS turns the matter round: the sites tell you when they have something.

## A small file that nobody looks at

A site that supports RSS keeps, next to its ordinary pages, one more file called a feed. It is written in XML and contains the latest posts:

```xml
<item>
  <title>Notes on a noisy fan</title>
  <link>http://example.com/noisy-fan</link>
  <pubDate>Sun, 16 Jul 2006 08:30 GMT</pubDate>
  <description>Two screws and a drop of oil.</description>
</item>
```

You give the address of the feed to a feed reader. The reader fetches the file again at regular intervals, compares it with what it has already seen and shows you only the difference. It still makes the seventeen useless visits, but a program does not mind.

Dave Winer completed the RSS 2.0 specification in 2002. A rival format, Atom, was proposed as an IETF standard last year. The most popular reader on the web is Bloglines, which Ask Jeeves bought in 2005. Google has had a free one since October, and Mac users speak well of NetNewsWire. Firefox can already show feeds as Live Bookmarks, and Firefox 2, whose first beta came out this week, makes it easier to look at a feed and subscribe to it.

## Nobody arranges the list

The saved time is welcome, but it is not what I like best. In the reader, a programmer who writes for fifty people stands in the same list as a site with millions of visitors, in the same type size. No editor or algorithm has decided for me which of them is more important.

The list also waits. The front page of a news site changes all day, and it suggests that you should come back soon. In the reader, a post from three days ago is still there, unread. This makes the web feel less like a street and more like a pile of letters on the table.

## Two sentences and a click

A page read in a feed reader is usually a page without the site's advertisements, so some sites put only the first two sentences into the feed, and you have to click for the rest. It is less pleasant than a feed with the full text, a little like a letter which says that the real letter can be collected at the post office.

## Four hundred unread

The bigger problem is one that the reader makes itself. Subscribing takes a single click, so the twenty sites soon become forty, five of them news sites with ten items a day. Then you go away for a week, and when you come back a bold number tells you that almost 400 items are waiting. You missed things before as well, but nobody counted them for you.

At this point the tool has brought back the worry it was supposed to remove. My answer is to treat subscriptions as I treat my bookshelves and to take out, from time to time, whatever no longer gives me anything. A short list that I really read is worth more than a long one that shows the person I would like to be.

I do not know how we will read the web in five years. On del.icio.us you can see what other people have saved, on Digg what they have voted for, and both show you things that you would never have subscribed to. For now, RSS gives me the most control and the least noise. It also has nothing to say about the seventeen sites that have nothing to say.
