---
layout: archive
permalink: /
redirect_from:
  - /about/
title: "About Me"
og_title: "Sercan Külcü — Teaching, Research and Tools"
description: "Sercan Külcü, Assistant Professor at Giresun University: course slides, notes and books in Turkish and English, research papers, free browser tools and games."
seo_title: "Sercan Külcü · Computer Engineering, Teaching & Research"
og_description: "Courses, research, free browser tools, games and pixel art by Sercan Külcü, Assistant Professor of Computer Engineering at Giresun University."
og_image: https://sercankulcu.github.io/images/og/home.jpg
author_profile: true
---

<!--  <img align="right" width="150" alt="owl coffee beans" src="/images/owl-coffee-beans.webp"> -->

<script>
let deferredPrompt;

function showInstallPrompt() {
    const wrapper = document.getElementById("install");
    if (deferredPrompt && wrapper) {
        wrapper.style.display = "block";
    }
}

window.addEventListener("beforeinstallprompt", (event) => {
    event.preventDefault();
    deferredPrompt = event;
    showInstallPrompt();
});

document.addEventListener("DOMContentLoaded", () => {
    const installButton = document.getElementById("installPWA");
    if (!installButton) {
        return;
    }

    showInstallPrompt();

    installButton.addEventListener("click", async () => {
        if (deferredPrompt) {
            deferredPrompt.prompt();
            await deferredPrompt.userChoice;
            deferredPrompt = null;
            document.getElementById("install").style.display = "none";
        }
    });

    window.addEventListener("appinstalled", () => {
        document.getElementById("install").style.display = "none";
    });
});
</script>

I am Sercan Külcü, an Assistant Professor of Computer Engineering at Giresun University.

I studied Computer Engineering at Hacettepe University and spent much of my professional career developing software for real-world engineering systems, including ten years at SDT Space & Defence Technologies. After that, I moved into academia and have spent more than ten years in research and teaching.

My interests span software engineering, embedded systems, machine learning, computer vision, algorithms, and intelligent systems.

I built this website to encourage students to create similar materials of their own. It also brings together my teaching materials (slides, notes and PDF books for each course, video lectures for some, in Turkish and English), my publications and blog, free tools and games that run in the browser, pixel-art scenes, and my personal writing.

<p id="install" style="display: none;">To open the site like an app on your phone or computer, <button id="installPWA" style="margin: 0.25rem 0.12rem;">🚀 Install App</button></p>

**Start here**

<p class="home-links"><a href="/teaching/"><span aria-hidden="true">📚</span> Teaching</a> · <a href="/publications/"><span aria-hidden="true">📄</span> Publications</a> · <a href="/posts/"><span aria-hidden="true">📝</span> Blog</a> · <a href="/apps/"><span aria-hidden="true">🛠️</span> Apps</a> · <a href="/games/"><span aria-hidden="true">🎮</span> Games</a> · <a href="/art/"><span aria-hidden="true">🎨</span> Art</a></p>

**Writing and archives**

<p class="home-links"><a href="/thoughts/"><span aria-hidden="true">💭</span> Thoughts</a> · <a href="/fun/"><span aria-hidden="true">🎬</span> Fun</a> · <a href="/poems/"><span aria-hidden="true">📜</span> Poems</a> · <a href="/memory/"><span aria-hidden="true">🕰️</span> Memory</a> · <a href="/humanity/"><span aria-hidden="true">🌍</span> Humanity</a> · <a href="/nature/"><span aria-hidden="true">🌿</span> Nature</a> · <a href="/pencils/"><span aria-hidden="true">✏️</span> Pencils</a> · <a href="/teoman/"><span aria-hidden="true">🎸</span> Teoman</a> · <a href="/nejat-isler/"><span aria-hidden="true">🎭</span> Nejat İşler</a> · <a href="/ataturk/"><span aria-hidden="true">🇹🇷</span> Atatürk</a></p>

<!--  <script data-name="BMC-Widget" data-cfasync="false" src="https://cdnjs.buymeacoffee.com/1.0.0/widget.prod.min.js" data-id="sercankulc" data-description="Support me on Buy me a coffee!" data-message="Thank you for visiting!" data-color="#5F7FFF" data-position="Right" data-x_margin="18" data-y_margin="18"></script> -->