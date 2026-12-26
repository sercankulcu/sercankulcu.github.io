---
title: 'Why Progressive Web Apps Are Interesting'
excerpt: "How service workers, the web app manifest and HTTPS make Progressive Web Apps possible in 2016, with early Flipkart results and honest limits."
date: 2016-01-24
permalink: /posts/2016/01/why-progressive-web-apps-are-interesting/
tags:
  - web
  - javascript
  - mobile
---

If you open the Guardian's developer blog in a train and the connection disappears, you may not get the usual error page. The newspaper is trying something there: the offline reader gets a crossword to pass the time until the network returns.

But who is setting the crossword, if the server cannot be reached?

## A clerk between the page and the network

The answer is a service worker. It is a JavaScript file that a site leaves with your browser at the first visit. From then on it sits between the site and the network, like a clerk at a counter. It may pass a request on, change it, or answer from its own cache. The simplest useful clerk looks like this:

```javascript
self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request)
      .then(cached => cached || fetch(event.request))
  );
});
```

If there is a copy in the cache, use it, and otherwise ask the network. (A few more lines, not shown here, fill the cache in the first place.) A better clerk gives you the old copy at once and fetches a new one for next time. And because the browser can wake it up after the tab has been closed, it can also receive push notifications.

A program that sits between you and a site and can change every answer would be a wonderful present for an attacker, so browsers accept a service worker only over HTTPS. For many small sites the price of a certificate was a barrier. Let's Encrypt, in public beta since December, gives certificates out for nothing.

## An icon without a store

The other new piece is much simpler, a JSON file called the web app manifest:

```json
{
  "name": "My Application",
  "short_name": "App",
  "start_url": "/",
  "display": "standalone",
  "theme_color": "#2196F3",
  "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}]
}
```

It tells the phone what the site is called, which icon it has and, in the `display` line, that it wants to open without the browser's address bar. When Chrome on Android finds a manifest, a service worker and HTTPS together, it can offer to put the site on the home screen, where it opens like any other app.

Designer Frances Berriman and Google engineer Alex Russell have a name for sites of this kind, which Russell introduced in a blog post last June: Progressive Web Apps. The site works for everybody as an ordinary site, and it gains these abilities where the browser allows them.

## The shop that came back to the web

The best evidence so far comes from India. In 2015 Flipkart, the country's largest online shop, closed its mobile website and sent its customers to the native app. Later in the same year it returned to the mobile web with Flipkart Lite, built in this new way.

The numbers it reports are strong. Re-engagement is 40 percent higher than before, and the site uses a third of the data that the native app needs. Among visitors who come through the icon on the home screen, the conversion rate is 70 percent higher. That last figure needs a little care, since people who put a shop on their home screen are probably fond of it already. The data figure is easier to believe. Where connections are slow and phones are nearly full, a shop that asks for less has an advantage.

## The iPhone in the room

Service workers run in Chrome and Opera, and Firefox gets them with version 44, due in two days. Apple has not promised them for Safari, and on an iPhone there is no way round this, because no other browser engine is allowed there. The iPhone user gets the ordinary site, with no crossword in the tunnel and no offer to install anything.

Native apps also keep real advantages. They can use Bluetooth and NFC, work more freely in the background and draw heavy graphics faster, and they are in the store, where people look for them.

What makes this interesting all the same is the way in. To try a native app, you trust it with 50 MB before you have seen what it does. To try a web application, you follow a link, but until now it died with the connection. If it can stay on the phone after a first visit and answer in a tunnel, then for many applications the link may be enough, and that would change how software reaches people.

**Sources:** [Flipkart triples time-on-site with Progressive Web App (web.dev)](https://web.dev/case-studies/flipkart)
