---
layout: archive
permalink: /
title: "About Me"
og_title: "Sercan Külcü — Teaching, Research and Tools"
description: "Sercan Külcü, computer engineer at Giresun University: bilingual course slides and notes, research publications, and free browser-based tools and games."
seo_title: "Sercan Külcü · Computer Engineering, Teaching & Research"
og_description: "Courses, research and free browser tools by Sercan Külcü, computer engineer at Giresun University."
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
            const { outcome } = await deferredPrompt.userChoice;
            deferredPrompt = null;
        }
    });

    window.addEventListener("appinstalled", () => {
        installButton.style.display = "none";
    });
});
</script>

I am Sercan Külcü, an Assistant Professor of Computer Engineering at Giresun University.

I studied Computer Engineering at Hacettepe University and spent much of my professional career developing software for real-world engineering systems, including ten years at SDT Space & Defence Technologies. After that, I moved into academia and have spent more than ten years in research and teaching.

My interests span software engineering, embedded systems, machine learning, computer vision, algorithms, and intelligent systems.

I built this website mainly to encourage students: the course materials, videos, tools and games here are free for anyone who wants to learn at their own pace. It also brings together my academic work, software projects, technical notes, personal writing, and other things I find worth exploring.

<p id="install" style="display: none;">For easier mobile access, <button id="installPWA" style="margin: 0.25rem 0.12rem;">🚀 Install App</button> directly on your device.</p>

**Explore the site**

[📚 Teaching](/teaching/) · [📄 CV](/cv/) · [🛠️ Apps](/apps/) · [🎮 Games](/games/) · [🎨 Art](/art/) · [💻 Posts](/posts/) · [💭 Thoughts](/thoughts/) · [🎬 Fun](/fun/) · [📜 Poems](/poems/) · [🕰️ Memory](/memory/) · [🌍 Humanity](/humanity/) · [🌿 Nature](/nature/) · [✏️ Pencils](/pencils/) · [🔖 Bookmarks](/bookmarks/)

**Note:** If you believe any content on this website infringes a license or copyright, please contact me. I will review and remove the material promptly if necessary.

<!--  <script data-name="BMC-Widget" data-cfasync="false" src="https://cdnjs.buymeacoffee.com/1.0.0/widget.prod.min.js" data-id="sercankulc" data-description="Support me on Buy me a coffee!" data-message="Thank you for visiting!" data-color="#5F7FFF" data-position="Right" data-x_margin="18" data-y_margin="18"></script> -->