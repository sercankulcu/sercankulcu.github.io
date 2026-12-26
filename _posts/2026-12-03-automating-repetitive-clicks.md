---
title: "Automating Repetitive Clicks with a Small Browser Script: A Worked Example"
excerpt: "How to turn a boring, repeated task in a web page into a few lines of JavaScript: observe, inspect, act, wait, repeat. A worked example with its code, how to run it, and its limits."
date: 2026-12-03
permalink: /posts/2026/12/automating-repetitive-clicks/
redirect_from:
  - /posts/2026/12/closing-documents-in-bulk/
tags:
  - programming
  - javascript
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

Many web applications make you repeat the same small action again and again. A typical case is a document inbox: every item has to be opened and then closed with a button before it leaves the list. One item takes five seconds. Three hundred items take twenty-five minutes of nothing but clicking.

When a task is exactly the same every time, it is a good candidate for a small script. This post walks through one such script as a worked example. The goal is not the script itself but the way of thinking behind it, so that you can write your own for a different page.

## The method in five steps

Every browser automation, from a ten-line console script to a large testing framework, follows the same pattern.

1. **Observe the manual task.** Do it by hand a few times and write the steps down: click the first item, wait for it to open, press the close button, confirm, wait, repeat.
2. **Inspect the page.** Open the developer tools (**F12**), choose the element picker and click the things you click by hand. Note how each one can be found: its tag, its text, its `id` or its class name.
3. **Act on the elements.** In JavaScript, `document.querySelector` finds an element and `element.click()` presses it, much as a mouse would.
4. **Wait.** A page needs time to react to a click. The script must pause (`setTimeout`) before it looks for the next element, or it will look too early and find nothing.
5. **Repeat and report.** Wrap the steps in a function that calls itself again, and write each step to the console so you can see what is happening.

## The example

In the example page, each item in the list has a heading that starts with the word for "subject". Clicking it opens a preview with a close button. The close button sometimes asks for a confirmation, and after closing, a small "operation successful" pop-up appears. When an item is closed, it leaves the list, so the next item moves to the top.

The script below follows the five steps above. The labels it searches for are written in the language of that page (`Konu:`, `Evrak Kapat`), so they are the first thing you would change for another application.

<div class="cb-wrap" markdown="1">

```javascript
(function() {
  var DELAY = 1000;          // pause between two items (ms)
  var PREVIEW_WAIT = 1000;   // time given to the preview to load (ms)
  var currentIndex = 0;

  // Step 2 in code: every heading that starts with "Konu:" (subject) is one item in the list
  function getMessages() {
    return Array.from(document.querySelectorAll('h3')).filter(function(h) {
      return h.innerText.trim().startsWith('Konu:');
    });
  }

  // Remove the "operation successful" pop-up so it does not cover the list
  function dismissNotification() {
    var notify = document.querySelector('.lobibox-notify-msg');
    if (notify) {
      // Find the element that wraps the pop-up and remove it
      var parent = notify.closest('.lobibox-notify, .lobibox, [class*="lobibox"]');
      if (parent) parent.remove();
      else notify.closest('div[style*="display"]') && notify.parentElement.remove();
      console.log('🔔 Notification closed.');
    }
  }

  // Find the close button: a modalButton whose text is "Evrak Kapat" (close document)
  function clickEvrakKapat(callback) {
    var buttons = Array.from(document.querySelectorAll('button.modalButton'));
    var kapatBtn = buttons.find(function(btn) {
      return btn.innerText.trim() === 'Evrak Kapat';
    });
    if (kapatBtn) {
      console.log('📂 Clicking the close button: ' + kapatBtn.id);
      kapatBtn.click();
      setTimeout(function() {
        // If a confirmation button appears, click it too
        var onayBtn = document.getElementById('mainPreviewForm:onaysizKapatId');
        if (onayBtn) {
          console.log('✅ Clicking the confirmation button.');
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
      console.log('⚠️ Close button not found, moving on...');
      callback();
    }
  }

  // Go to the next page of the list (the link labelled "N")
  function goToNextPage() {
    var nextBtn = Array.from(document.querySelectorAll('a')).find(function(a) {
      return a.innerText.trim() === 'N';
    });
    if (nextBtn) {
      console.log('📄 Going to the next page...');
      nextBtn.click();
      setTimeout(function() {
        currentIndex = 0;
        processNext();
      }, 3000);
    } else {
      console.log('🏁 All pages are done!');
    }
  }

  // Step 5: open the first item, close it, wait, repeat
  function processNext() {
    // Close a leftover pop-up first, if there is one
    dismissNotification();

    var messages = getMessages();

    // The list is empty (or still loading): check again in 3 seconds
    if (messages.length === 0) {
      setTimeout(processNext, 3000);
      return;
    }

    if (currentIndex === 0) {
      console.log('📬 Found ' + messages.length + ' items on this page.');
    }

    if (currentIndex >= messages.length) {
      console.log('✅ Page finished! Going to the next page...');
      goToNextPage();
      return;
    }

    console.log('📧 ' + (currentIndex + 1) + '/' + messages.length + ': ' +
      messages[currentIndex].innerText.trim().substring(0, 55));
    messages[currentIndex].click();
    // The index is not increased on purpose: a closed item leaves the list,
    // so the next item moves to the top
    // currentIndex++;

    setTimeout(function() {
      dismissNotification(); // close a pop-up shown when the preview opens
      clickEvrakKapat(function() {
        setTimeout(processNext, DELAY);
      });
    }, PREVIEW_WAIT);
  }

  processNext();
})();
```

</div>

## Reading the code

- **The outer `(function() { ... })();`** keeps every variable inside the script, so nothing leaks into the page or clashes with its own code.
- **`getMessages`** is step 2 turned into code. It does not rely on an `id` or a class for the items, because those are often generated and change between visits. It relies on visible text instead, which is more stable.
- **`clickEvrakKapat`** shows how to handle a step that happens only sometimes. After clicking the close button it waits, then checks whether a confirmation button exists before clicking it. Always check that an element is there; never assume it.
- **Callbacks and `setTimeout`** are how the script waits. Each function finishes by scheduling the next one. This is the same idea as `await`, written in an older style that works everywhere.
- **`currentIndex` stays 0.** Because a closed item disappears, the first item in the list is always the next one to process. Watching what the page does after each action, and not only what you expect it to do, is what makes this choice possible.
- **`console.log`** lines are not decoration. Without them you could not tell a slow page from a stuck script.

## How to run it

1. Open the page in a desktop browser and go to the list you want to process.
2. Press **F12** and switch to the **Console** tab.
3. Copy the script with the button above, paste it into the console and press **Enter**. Chrome may first ask you to type `allow pasting`; this is a safety check for exactly this kind of code.
4. Watch the console. Each item is reported as `📧 1/20: ...` while it is processed.
5. To stop, **refresh the page** (F5). The script lives only in that tab and disappears with it.

Start small. Let it process two or three items, refresh the page, and check that the result is what you expected. Only then let it run on the rest.

## Why this approach is useful

- **It frees your time.** With these delays each item still takes three to four and a half seconds, but you can do something else while the list empties.
- **Nothing to install.** No extension and no program. It runs in your own logged-in session and does only what you could do by hand.
- **It is short and readable.** About a hundred lines, so you can read every line before you run it.
- **It is easy to adapt.** The delays are two numbers at the top, and the labels are plain strings.
- **It teaches the core of automation.** Find, act, wait and repeat is how every browser automation tool works, here without any library.

## Limits and risks

<div class="cb-warn" markdown="1">

**A script does not read.** It clicks what you told it to click. If an item in the list needed your attention, the script closes it anyway, and the record shows that you closed it. Run it only on lists whose items you know you do not need to read.

</div>

- **There is no stop button.** The only way to stop it is to refresh the page.
- **It does not finish on its own.** When the list is empty it keeps checking every three seconds. Because the index is never increased, the "next page" step is never reached.
- **It hides pop-ups.** It removes the notification box after each action. If an error appears in the same kind of box, it disappears too. Keep an eye on the console.
- **It depends on the page layout.** It finds things by their text and class names. When the application is updated, the script may stop working or, worse, click the wrong thing. Test it again after every update.
- **Rules may apply.** In some workplaces an action done in bulk is not acceptable even if it is technically possible. Check before you automate anything that is recorded in your name.
- **Never paste code you do not understand.** The console runs whatever you give it with your full access. The same trick that saves clicks can be used to steal a session, which is why browsers warn you.

## Exercises

If you want to practise, improve the script step by step:

1. Add a stop switch: check a global variable such as `window.stopAuto` at the start of `processNext` and return when it is `true`.
2. Stop cleanly when the list is empty instead of checking forever, and only then call `goToNextPage`.
3. Add a limit, for example "process at most 20 items", so a first run can never go too far.
4. Collect the subjects of the processed items in an array and print them as a table with `console.table` at the end.
5. Rewrite the waiting with `async`/`await` and a small `sleep` function, and compare how readable the two versions are.

## Closing

Small scripts like this are one of the most practical things programming gives you. You notice a boring, repeated task, you read how the page is built, and a short while later the computer does the boring part. The second habit matters just as much: understand what the code does before you let it act in your name, and keep the decisions that need a person with a person.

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
