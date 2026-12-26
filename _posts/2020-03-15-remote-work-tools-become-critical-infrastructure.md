---
title: Remote Work Tools Become Critical Infrastructure
excerpt: "How COVID-19 moved millions online in March 2020, straining Zoom and enterprise VPNs and speeding up multi-factor authentication and zero-trust security."
date: 2020-03-15
permalink: /posts/2020/03/remote-work-tools-become-critical-infrastructure/
tags:
  - technology
  - computing-history
  - history
---

The World Health Organization declared COVID-19 a pandemic on March 11, 2020. The days since then have moved faster than any week I remember. Italy had already placed the whole country under lockdown on March 9. Large technology companies such as Twitter, Google and Microsoft have told their staff to work from home. Schools and universities in many countries are closing. Here in Turkey, the government announced on March 12 that from Monday, March 16, schools would close for a week and then switch to remote teaching, while universities would pause for three weeks. Nobody knows yet how long this will last, but next week millions of people who have always gone to an office or a classroom will try to do the same work from a kitchen table.

## Tools built for some people, used by everyone

The software exists. Zoom, Microsoft Teams, Slack, Google Hangouts Meet and Cisco Webex have been used for years. What has never happened is everyone using them at once. A company that holds a few video calls a day will now hold almost all of its meetings that way, and a school that has never taught online will try to run full timetables.

The vendors have noticed. In early March, Google made the advanced features of Hangouts Meet free for G Suite customers until July, and Microsoft began offering a free six-month trial of the premium version of Teams. On March 13, Zoom lifted the 40-minute limit on free meetings for schools in several European countries, after doing the same in Japan and Italy and, on request, in the United States. These offers are generous, but they also mean that services sized for last year's customers must suddenly carry many more of them.

Reliability now means something different. A dropped video call used to be an annoyance. When it is a lesson, a court hearing or a doctor's consultation, it has real costs.

## The VPN bottleneck

The less visible problem is inside companies. Most corporate networks let remote staff in through a VPN: an encrypted tunnel ending at a concentrator, a box or virtual machine in the company's data centre. These were sized for a normal day, when perhaps 10 to 20 percent of staff work remotely. Next week the number may be close to 100 percent. Adding capacity is not instant. It needs hardware, licences and engineers, and all three will be in short supply because every company needs them at the same time.

Some companies will route around the problem. Cloud services such as Zscaler and Cloudflare Access check each user and device and connect them directly to specific applications, instead of putting the whole laptop on the corporate network. Cloudflare announced on March 9 that it would make its Cloudflare for Teams product free for small businesses for six months, and on March 13 it extended the free offer to all organizations until September.

## The perimeter is gone

Traditional security assumed a clear border: a device inside the office network was trusted, a device outside was not. That model was already weak, but with an empty office it stops making sense. Every laptop is now outside.

The alternative has existed on paper for years. Google described its BeyondCorp model in 2014: no device or user is trusted because of where it is on the network, and every request to every application must be authenticated and authorized. Until now most companies treated this as a long-term goal. I suspect that this spring will turn it into an urgent purchase, together with much wider use of multi-factor authentication.

At the same time the attack surface is growing. Home routers often run old firmware with default passwords. Personal laptops lack the company's security software. People will share files through whatever service works, whether IT approves it or not. Phishing emails pretending to come from health authorities have already been circulating for weeks, and a stressed workforce using unfamiliar tools is an easy target.

My guess is that much of this will not be temporary. Once a company has learned to work without an office, even badly, some of that knowledge and some of the new infrastructure will stay.

## Afterwards

The numbers released in the following weeks showed the scale of the change. Zoom said it had grown from about 10 million daily meeting participants in December 2019 to 300 million in April 2020. Microsoft Teams went from 32 million daily active users in early March to 75 million in April, and Slack reported 12.5 million concurrent users in late March. Google Classroom passed 100 million students and teachers by April. Shelter-in-place orders began in the San Francisco Bay Area on March 17 and in New York City on March 22, and cloud providers reported record demand as organizations moved workloads faster than planned.

**Sources:** [WHO: Director-General's opening remarks on COVID-19, 11 March 2020](https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-media-briefing-on-covid-19---11-march-2020), [Cloudflare for Teams free for small businesses during coronavirus emergency (Cloudflare Blog)](https://blog.cloudflare.com/cloudflare-for-teams-free-for-small-businesses-during-coronavirus-emergency), [Supporting government agencies during the COVID-19 outbreak (Cloudflare Blog)](https://blog.cloudflare.com/covid-19-government-assistance), [Schools closed for one week, universities for three (Memurlar.net, in Turkish)](https://www.memurlar.net/haber/891774), [Zoom gives K-12 schools in COVID-19 affected countries video-conferencing tools free of charge (Business & Human Rights Resource Centre)](https://www.business-humanrights.org/en/zoom-gives-k-12-schools-in-covid-19-affected-countries-video-conferencing-tools-free-of-charge), [New Meet features to improve distance learning (Google)](https://blog.google/outreach-initiatives/education/meet-for-edu/), [Microsoft Teams, Google Hangouts Meet offer free features (Tom's Hardware)](https://www.tomshardware.com/news/coronavirus-microsoft-teams-google-hangouts-meet-free), [Engadget: Zoom usage peaked at 300 million daily participants in April](https://www.engadget.com/zoom-earnings-214253721.html), [Windows Central: Microsoft Teams hits 75 million daily active users](https://www.windowscentral.com/microsoft-teams-hits-75-million-daily-active-users)
