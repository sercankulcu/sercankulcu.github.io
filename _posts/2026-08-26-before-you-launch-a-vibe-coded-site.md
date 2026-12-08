---
title: 'Before You Launch a Vibe-Coded Site: Twenty Things to Check'
excerpt: "An AI assistant can build a working website in an afternoon. It rarely builds the boring parts: secrets, HTTPS, privacy pages, metadata, accessibility, spam protection. A launch checklist."
date: 2026-08-26
permalink: /posts/2026/08/before-you-launch-a-vibe-coded-site/
tags:
  - web
  - security
  - software
  - programming
---

"Vibe coding" means describing what you want to an AI assistant, accepting the code it writes, and adjusting by conversation until the result looks right. It is a fast way to get a working prototype. People who have never written HTML can now put together complete sites with login screens, dashboards and payment buttons.

The problem is the phrase "looks right". An assistant optimises for what you can see in the browser. Many things that make a site safe, legal and easy to find are invisible on the screen, so nobody asks for them and nobody notices when they are missing. A list of these items has been circulating among developers, with the claim that almost every vibe-coded site launches with several of them broken. I have no numbers to confirm the percentage, but the list itself is a good one. Here it is, grouped and explained.

## 1. Security: the things that hurt the most

- **Remove secrets from the frontend.** Anything in JavaScript that runs in the browser can be read by anyone who opens the developer tools. An API key for a paid AI service, a database password or a payment secret placed there is public. Assistants often write the quickest working code, and the quickest code calls the service directly from the browser. Move these calls to a server or a serverless function, keep keys in environment variables, and rotate any key that was ever committed to a repository, even if you deleted it later. Git history remembers.
- **Enforce HTTPS.** Most hosting platforms offer free certificates. Turn on the redirect from HTTP to HTTPS, and check that images and scripts are not loaded over plain HTTP, which browsers block or warn about.
- **Validate forms on the server.** Checks in the browser help the user, but they do not protect you, because a request can be sent without the browser at all. Every value must be checked again where it is stored.
- **Add spam protection.** A public contact or sign-up form will receive automated junk within days. A hidden honeypot field, rate limiting or a CAPTCHA service is usually enough for a small site.

The last line of the circulating list says it best: launch day is not the day to find out your API key was public. A leaked key for a paid service can produce a large bill overnight.

## 2. Legal and trust

- **Privacy policy.** If the site collects any personal data, even only an email address, visitors need to know what is collected, why, and for how long. In Turkey this falls under KVKK, and in Europe under the GDPR.
- **Terms and conditions.** For a simple information site this can be short. For a site that sells something or hosts user content it matters more.
- **Cookie consent.** A banner is needed when the site uses cookies that are not strictly necessary, such as analytics or advertising cookies. If the site sets no such cookies, the honest answer may be no banner at all, which is better than a banner that asks for nothing.

An assistant can draft these pages, but it does not know what your site really does with data. Read them and make them true.

## 3. Being found and shared

- **Meta titles and descriptions.** Every page needs its own title and a one-sentence description. These are what people see in search results.
- **Social preview image.** When someone shares a link, platforms show an image from the Open Graph tags. Without one, the share looks empty.
- **Favicon.** The small icon in the browser tab. It is tiny, but its absence makes a site look unfinished.
- **Sitemap and robots.txt.** A sitemap tells search engines which pages exist. A robots.txt file tells them what not to crawl. A common mistake is to launch with a robots.txt left over from development that blocks the whole site.

## 4. Speed and accessibility

- **Image compression.** Generated sites often use full-size photos straight from a camera or an image generator. Resize them to the size they are shown at and use a modern format such as WebP.
- **Page load speed.** Run a tool such as Lighthouse before launch. Large images, many fonts and third-party scripts are the usual causes of a slow first load.
- **Image alt text.** Screen reader users hear the alt text instead of seeing the picture. Describe the image in a short sentence. Decorative images should have an empty alt attribute so they are skipped.
- **Color contrast.** Light grey text on a white background may look elegant, but many people cannot read it. Contrast checkers built into browser tools show the ratio and suggest a fix.
- **Mobile responsiveness.** Most visitors will arrive on a phone. Test on a real phone, not only by shrinking the desktop window. Check buttons, menus and tables in particular.

## 5. When things go wrong

- **A custom 404 page.** A friendly "not found" page with a search box or a link home keeps visitors who followed an old link.
- **Broken links.** Run a link checker over the whole site. Generated pages often contain placeholder links such as `#` or example URLs that were never replaced.

## 6. Knowing whether it works

- **Analytics.** Decide what you want to learn before you add a tracking script, and choose the lightest tool that answers that question. Remember that analytics cookies are one of the reasons you might need a consent banner.
- **One clear call to action.** Each page should ask the visitor to do one main thing: sign up, contact you, read the next chapter. When everything is highlighted, nothing is.

## The real lesson

None of these items is difficult. They are missed because they are not part of what you see when you look at the page, and vibe coding is guided by what you see. The fix is not to stop using assistants. It is to add a step to the process: before launch, go through a checklist like this one, or ask the assistant to audit the site against it item by item and show you the evidence for each answer.

Experienced developers do not remember everything either. They use checklists. The difference is that they know the invisible parts exist.

**Sources:** [MDN: Content Security Policy and HTTPS](https://developer.mozilla.org/en-US/docs/Web/Security), [Google Search Central: Sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview), [Google Search Central: robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro), [W3C WAI: Images tutorial](https://www.w3.org/WAI/tutorials/images/), [W3C: WCAG 2.2 contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [Chrome Developers: Lighthouse](https://developer.chrome.com/docs/lighthouse/overview), [Open Graph protocol](https://ogp.me/), [OWASP: Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), [KVKK (Personal Data Protection Authority)](https://www.kvkk.gov.tr/)
