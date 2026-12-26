---
title: GitHub Announces Actions for General Availability
excerpt: "GitHub Actions reaching general availability in 2019: YAML workflows, hosted runners, the Marketplace, and how built-in CI/CD displaced Travis CI."
date: 2019-11-15
permalink: /posts/2019/11/github-announces-actions-for-general-availability/
tags:
  - programming
  - software
  - computing-history
---

GitHub announced the general availability of GitHub Actions at its Universe conference on November 13, 2019. The name was already familiar. Actions had first appeared in a limited beta in October 2018 as a general automation tool, and in August 2019 GitHub added CI/CD to it and opened a wider beta. What changed this week is that the feature is now a supported product, with prices, limits and a promise that it is here to stay.

## What it is

In plain words, Actions is a build server that lives inside the repository. A workflow is a YAML file stored under `.github/workflows/`. It says when to run (a push to a branch, a new pull request, a release, a cron schedule or an event sent from outside through the API), which jobs to run, and which steps each job contains. Each job runs on a fresh virtual machine. A step is either a shell command or a reusable "action" written by someone else.

GitHub provides hosted runners on Ubuntu, Windows and macOS. A Linux runner is a 2-core virtual machine with 7 GB of RAM. A matrix build can run the same tests on several operating systems and language versions in parallel, which used to need a lot of configuration work on other services.

The price model is simple. Public repositories run for free. Private repositories get an included number of minutes on every plan (2,000 a month on the free plan) and then pay per minute, starting at $0.008 for Linux; Windows and macOS minutes cost more. Teams that need their own hardware, for compliance or for speed, can register self-hosted runners, which also became generally available at Universe and cost nothing to use.

## The Marketplace is the real idea

Every action is a Docker container or a JavaScript module, so anyone can publish one. The GitHub Marketplace already lists actions for the common steps: `actions/checkout` clones the repository, `actions/setup-node` and `actions/setup-python` install a runtime, and vendors publish their own actions for deploying to AWS, Azure or Google Cloud and for security scanning. A workflow becomes a list of small building blocks instead of a long shell script copied from project to project.

This is also the main risk. A third-party action runs with access to the job, and sometimes to its secrets. Pinning an action to a specific version or commit, rather than to a moving branch, is going to matter.

## Why this matters now

For years the default CI service for open-source projects on GitHub was Travis CI, which gave free builds to public repositories. CircleCI was the other common choice. Both work well, but both sit outside GitHub: you authorize an outside app, the service receives webhooks, and the build status comes back to the pull request. With Actions, setting up a pipeline is reduced to adding one file.

The timing is also interesting. Travis CI was bought by Idera in January 2019, and reports of layoffs among its engineering staff followed a few weeks later. Many maintainers have been wondering how long the generous free tier will last. GitHub, owned by Microsoft since 2018, is now offering the same thing built in, with Microsoft's Azure capacity behind it.

My view is that convenience will win here more than features. Jenkins is more flexible and GitLab CI has been integrated with its own platform for years, but most open-source projects already live on GitHub, and a CI system that needs no extra account is hard to argue with. The cost is more dependence on one platform: the workflow files, the Marketplace actions and the runners are all GitHub-specific, and moving a project away will now mean rewriting its pipeline too.

## Afterwards

In November 2020, Travis CI ended its unlimited free builds for open-source projects, which pushed many projects to move to GitHub Actions. In the following years Actions became one of the most common CI choices for new open-source projects on GitHub, while Jenkins, GitLab CI and CircleCI remained common in company settings.

**Sources:** [GitHub Actions now supports CI/CD (GitHub Blog)](https://github.blog/news-insights/product-news/github-actions-now-supports-ci-cd/), [New from Universe 2019 (GitHub Blog)](https://github.blog/news-insights/product-news/universe-day-one/), [Idera acquires Travis CI (TechCrunch)](https://techcrunch.com/2019/01/23/idera-acquires-travis-ci/)
