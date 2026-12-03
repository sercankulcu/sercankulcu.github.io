---
title: "Closing Documents in Bulk with a Small Browser Script"
excerpt: "A short console script that opens and closes the documents in an electronic document management inbox one by one: what it does, how to use it, and why you should think twice before running it."
date: 2026-12-03
permalink: /posts/2026/12/closing-documents-in-bulk/
tags:
  - programming
  - javascript
  - automation
---

<style>
.cb-wrap { position: relative; }
.cb-copy { position: absolute; top: .5em; right: .5em; z-index: 1; font-size: .75rem; padding: .25em .7em;
  border: 1px solid rgba(127, 127, 127, .5); border-radius: 5px; background: rgba(255, 255, 255, .9);
  color: #222; cursor: pointer; }
.cb-copy:hover { background: #fff; }
.cb-copy.cb-done { background: #d9f2df; border-color: #4a9d5b; }
.cb-warn { border-left: 4px solid #d08b1f; background: rgba(208, 139, 31, .1); padding: .7em 1em; margin: 1.2em 0;
  border-radius: 0 6px 6px 0; }
.cb-warn p { margin: .3em 0; }
</style>

Anyone who works at a university or a public institution in Türkiye knows the electronic document management system, EBYS. Most of what lands in its inbox is not a task. It is a circular, an announcement or a copy sent "for information". Each one still has to be opened and closed by hand before it leaves the list. When a few hundred of them pile up after a busy week, clearing the inbox becomes an afternoon of clicking the same two buttons.

A colleague shared a small script that does those clicks for you. You paste it into the browser console while the inbox is open, and it opens each document, presses **Evrak Kapat** (close document), confirms, and moves on. I translated its comments into English and wrote down what it does, how to use it, and where it can go wrong. Please read the last part before you run it.

## What the script does

The script works only with what is on the page. It does not talk to any server directly; it clicks the same buttons you would click.

1. **Finds the documents.** Every heading on the page that starts with `Konu:` (subject) is treated as a document in the list.
2. **Opens the first one.** It clicks the heading and waits one second for the preview to load.
3. **Closes it.** It looks for the button labelled `Evrak Kapat` and clicks it. If the system then asks for confirmation (the button with the id `mainPreviewForm:onaysizKapatId`, "close without approval"), it clicks that too.
4. **Clears the pop-up.** The green "İşlem başarılıdır!" (operation successful) notification is removed from the page so it does not cover the list.
5. **Repeats.** After a one-second pause it starts again from step 1. A closed document leaves the list, so the "first" document is always a new one.
6. **Reports.** Every step is written to the console, so you can watch what it is doing.

## The script

<div class="cb-wrap" markdown="1">

```javascript
(function() {
  var DELAY = 1000;          // pause between two documents (ms)
  var PREVIEW_WAIT = 1000;   // time given to the preview to load (ms)
  var currentIndex = 0;

  // Every heading that starts with "Konu:" (subject) is one document in the list
  function getMessages() {
    return Array.from(document.querySelectorAll('h3')).filter(function(h) {
      return h.innerText.trim().startsWith('Konu:');
    });
  }

  // Close the "İşlem başarılıdır!" (operation successful) notification
  function dismissNotification() {
    var notify = document.querySelector('.lobibox-notify-msg');
    if (notify) {
      // Find the element that wraps the notification and remove it
      var parent = notify.closest('.lobibox-notify, .lobibox, [class*="lobibox"]');
      if (parent) parent.remove();
      else notify.closest('div[style*="display"]') && notify.parentElement.remove();
      console.log('🔔 Bildirim kapatıldı.');
    }
  }

  // Find the "Evrak Kapat" (close document) button: a modalButton whose text is "Evrak Kapat"
  function clickEvrakKapat(callback) {
    var buttons = Array.from(document.querySelectorAll('button.modalButton'));
    var kapatBtn = buttons.find(function(btn) {
      return btn.innerText.trim() === 'Evrak Kapat';
    });
    if (kapatBtn) {
      console.log('📂 Evrak Kapat tıklanıyor: ' + kapatBtn.id);
      kapatBtn.click();
      setTimeout(function() {
        // If a confirmation button appears (mainPreviewForm:onaysizKapatId), click it
        var onayBtn = document.getElementById('mainPreviewForm:onaysizKapatId');
        if (onayBtn) {
          console.log('✅ Onay butonu tıklanıyor.');
          onayBtn.click();
          setTimeout(function() {
            dismissNotification();
            setTimeout(callback, 800);
          }, 800);
        } else {
          dismissNotification();
          setTimeout(callback, 500);
        }
      }, 800);
    } else {
      console.log('⚠️ Evrak Kapat butonu bulunamadı, devam...');
      callback();
    }
  }

  // Go to the next page of the list (the link labelled "N")
  function goToNextPage() {
    var nextBtn = Array.from(document.querySelectorAll('a')).find(function(a) {
      return a.innerText.trim() === 'N';
    });
    if (nextBtn) {
      console.log('📄 Sonraki sayfaya geçiliyor...');
      nextBtn.click();
      setTimeout(function() {
        currentIndex = 0;
        processNext();
      }, 3000);
    } else {
      console.log('🏁 Tüm sayfalar tamamlandı!');
    }
  }

  // Main loop: open the first document, close it, wait, repeat
  function processNext() {
    // Close a leftover notification first, if there is one
    dismissNotification();

    var messages = getMessages();

    // The list is empty (or still loading): check again in 3 seconds
    if (messages.length === 0) {
      setTimeout(processNext, 3000);
      return;
    }

    if (currentIndex === 0) {
      console.log('📬 Sayfada ' + messages.length + ' evrak bulundu.');
    }

    if (currentIndex >= messages.length) {
      console.log('✅ Sayfa bitti! Sonraki sayfaya geçiliyor...');
      goToNextPage();
      return;
    }

    console.log('📧 ' + (currentIndex + 1) + '/' + messages.length + ': ' +
      messages[currentIndex].innerText.trim().substring(0, 55));
    messages[currentIndex].click();
    // The index is not increased on purpose: a closed document leaves the list,
    // so the next document moves to the top
    // currentIndex++;

    setTimeout(function() {
      dismissNotification(); // close a notification shown when the preview opens
      clickEvrakKapat(function() {
        setTimeout(processNext, DELAY);
      });
    }, PREVIEW_WAIT);
  }

  processNext();
})();
```

</div>

## How to use it

1. Log in to EBYS in a desktop browser (Chrome, Edge or Firefox) and open the inbox list you want to clear. If the system lets you filter the list, show only the documents that came to you for information.
2. Open the developer tools with **F12** (or **Ctrl+Shift+I**) and switch to the **Console** tab.
3. Copy the script with the button above, paste it into the console and press **Enter**. Chrome may ask you to type `allow pasting` first; this is a safety check for exactly this kind of code.
4. Watch the console. Each document is listed as `📧 1/20: Konu: ...` while it is being closed.
5. To stop, **refresh the page** (F5). The script lives only in that tab and disappears with it.

Start with a short list. Let it close two or three documents, refresh the page, and check in the "closed" folder that they look the way you expect. Only then let it run on the rest.

## The good side

- **It saves real time.** A list that takes an hour of clicking is cleared while you make tea.
- **Nothing to install.** No extension, no program, no password typed anywhere. It runs in your own logged-in session and does only what you could do by hand.
- **It is short and readable.** About a hundred lines. You can read every line before you run it, which is more than you can say for most tools.
- **It is easy to adapt.** The delays are two numbers at the top. The button labels are plain strings, so if your system words them differently you can change them.
- **It is a nice small lesson in automation.** Finding elements, clicking them, waiting and repeating is the core of every browser automation tool, and here it is in plain JavaScript.

## The other side

<div class="cb-warn" markdown="1">

**It closes documents without reading them.** That is the whole point, and also the whole risk. If a real task is hidden among the circulars, it is closed too, and in the record it is closed by you. Use it only on lists you know contain information-only documents.

</div>

- **"Close without approval" is recorded in your name.** Some institutions expect every document to be read before it is closed. Check your unit's rules, or ask your manager or IT office, before using it on official correspondence.
- **There is no stop button.** The only way to stop it is to refresh the page.
- **It does not finish on its own.** When the list is empty it keeps checking every three seconds. That is harmless, but you have to refresh the page to end it. Because the index is never increased, the "next page" step is reached only in unusual cases.
- **It hides notifications.** It removes the notification box after each close. If an error is shown in the same kind of box, it disappears too, and you will not see that something failed. Keep an eye on the console.
- **It depends on the page layout.** It finds things by their text (`Konu:`, `Evrak Kapat`, `N`) and by class names. When the system is updated, the script may stop working or, worse, click the wrong thing. Test it again after every update.
- **Never paste code you do not understand.** The console runs whatever you give it with your full access. The same trick that saves you clicks can be used to steal a session, which is why browsers warn you. This script is safe to read; the habit of pasting code from strangers is not.

## Closing

Small scripts like this are one of the most practical things programming gives you: you notice a boring, repeated task, you read how the page is built, and fifteen minutes later the computer does the boring part. That is the habit I would like students to take from it. The other habit matters just as much: understand what the code does before you let it act in your name, and keep the decisions that need a person with a person.

<script>
(function () {
  var post = document.querySelector('.page__content') || document.body;
  var blocks = post.querySelectorAll('.cb-wrap div.highlighter-rouge');
  Array.prototype.forEach.call(blocks, function (block) {
    var code = block.querySelector('code');
    if (!code) { return; }
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'cb-copy';
    btn.textContent = 'Copy';
    btn.setAttribute('aria-label', 'Copy the code');
    btn.addEventListener('click', function () {
      var text = code.innerText;
      function done(ok) {
        btn.textContent = ok ? 'Copied' : 'Copy failed';
        btn.classList.toggle('cb-done', ok);
        setTimeout(function () { btn.textContent = 'Copy'; btn.classList.remove('cb-done'); }, 2000);
      }
      function fallback() {
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
        document.body.removeChild(ta);
        done(ok);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { done(true); }, fallback);
      } else {
        fallback();
      }
    });
    block.style.position = 'relative';
    block.appendChild(btn);
  });
})();
</script>
