---
title: HTML5 Becomes a W3C Recommendation
excerpt: "HTML5 became a W3C Recommendation in 2014, ten years after drafting began: what it standardized and how it ended Flash's dominance."
date: 2014-10-28
permalink: /posts/2014/10/html5-becomes-a-w3c-recommendation/
tags:
  - software
  - programming
  - computing-history
---

HTML5 became an official W3C Recommendation on October 28, 2014, ten years after the WHATWG began drafting it in 2004 with Apple, Mozilla, and Opera as founding members after the W3C had chosen to pursue XHTML 2.0 instead. By 2014, Chrome, Firefox, Safari, and Internet Explorer 11 had all shipped most of the specification, so the Recommendation ratified practice already in production rather than introducing new features.

HTML5 standardized semantic elements such as `<article>`, `<section>`, `<nav>`, and `<figure>`; native `<audio>` and `<video>`, where the browser picks a format it can play; and the `<canvas>` element for drawing from scripts. Several features often called HTML5 are in fact separate specifications: the canvas 2D drawing API, Web Storage (localStorage and sessionStorage), WebSockets for full-duplex browser-server communication, and Web Workers for off-main-thread JavaScript. The Recommendation also specified a precise error-recovery algorithm for malformed markup, replacing the undefined behavior that had caused Internet Explorer, Firefox, and WebKit to silently produce different DOM trees from the same broken HTML.

Adobe Flash, which had dominated browser animation and games since the late 1990s and later web video, lost its main justification with native `<video>` and `<canvas>`. Apple had refused to support Flash on iOS since the original iPhone in 2007, pushing mobile developers to build in HTML and JavaScript. YouTube began offering an HTML5 video player in 2010.

## What the Recommendation adds

If browsers already implemented most of HTML5, it is fair to ask what the stamp of October 28 changes. I see three concrete things, and none of them is new syntax.

The first is legal. Under the W3C Patent Policy, a Recommendation comes with royalty-free licensing commitments from the companies that took part in the work. W3C says more than sixty companies have made such commitments for HTML5. Browsers, authoring tools, and e-readers can implement the standard without fear that a participant will later demand patent fees for the parts of it they helped write. For an open platform, this protection matters as much as the technical text.

The second is testing. W3C declared the HTML5 definition complete in December 2012 and moved it to the Candidate Recommendation stage, which focused on interoperability rather than new features. For almost two years the working group and the community wrote tests and checked them against real browsers. The HTML5 test suite now contains over 100,000 tests and is still growing. These tests are probably the most useful product of the whole process, because they turn the parsing rules and API descriptions into something a browser engineer can run and fix against.

The third is stability. A living standard is good for browser makers, but organisations that write procurement rules, government accessibility guidelines, textbooks, or long-term archives need a fixed reference with a date on it. The Recommendation gives them one document they can cite.

The stamp also marks the limits of the process. The WHATWG continues to edit HTML as a living standard, and the W3C published a first draft of HTML 5.1 on the same day it called HTML5 complete in 2012. W3C's CEO Jeff Jaffe is already pointing beyond HTML to a list of "Application Foundations", such as security, device access, and performance, that web applications still need. So the Recommendation is less an ending than a snapshot of a language that will keep changing.

## Afterwards

YouTube made its HTML5 player the default in January 2015. Adobe announced in 2017 that it would end Flash distribution by December 31, 2020, and browsers blocked it by default well before that deadline.

**Sources:** [HTML5: A vocabulary and associated APIs for HTML and XHTML (W3C Recommendation)](https://www.w3.org/TR/2014/REC-html5-20141028/), [WHATWG FAQ](https://whatwg.org/faq), [Open Web Platform Milestone Achieved with HTML5 Recommendation (W3C)](https://www.w3.org/press-releases/2014/html5-rec), [HTML5 Definition Complete, W3C Moves to Interoperability Testing and Performance (W3C)](https://www.w3.org/press-releases/2012/html5-cr/), [HTML Canvas 2D Context, Candidate Recommendation 2013 (W3C)](https://www.w3.org/TR/2013/CR-2dcontext-20130806/)
