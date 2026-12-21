---

layout: without-sidebar
title: "Search"
sitemap: false
noindex: true
permalink: /search/
author_profile: false
---


<div class="site-search">

<h1 class="screen-reader-text">Search</h1>

<p id="site-search-missing" class="site-search-status" hidden></p>

<input
 id="site-search-input"
 class="site-search-input"
 type="search"
 placeholder="Search posts, courses, slides, notes, PDFs, apps, games and art"
 autocomplete="off"
 aria-label="Search this site">

  <div id="site-search-status" class="site-search-status" aria-live="polite"></div>

  <ul id="site-search-results" class="site-search-results"></ul>

</div>

<script>
(function () {

  /* The index (search.json) is built by Jekyll: one record per page, post and
     collection document, plus the course PDFs and videos (_data/search_links.json).
     Record keys: t title, u url, k kind, d description, x extra title words, g tags.
     It is fetched on the first focus, click or keystroke, or at once for ?q=.
     Note: no line comments in this script (compress_html joins the lines). */

  var INDEX_URL = "{{ '/search.json' | relative_url }}";
  var MAX = 50;

  var KINDS = {
    "post": "Blog post", "course": "Course", "slides": "Slides", "notes": "Lecture notes",
    "questions": "Study questions", "sim": "Simulator", "pdf": "PDF", "video": "Video",
    "app": "App", "game": "Game", "art": "Art", "book": "Book", "pub": "Publication",
    "ref": "Reference", "page": "Page", "thoughts": "Thoughts", "fun": "Fun", "poems": "Poems",
    "memory": "Memory", "humanity": "Humanity", "nature": "Nature", "pencils": "Pencils",
    "teoman": "Teoman", "nejat": "Nejat İşler"
  };

  /* extra words a kind answers to, in both languages (matched weakly) */
  var KIND_WORDS = {
    "post": "blog post yazı", "course": "course ders", "slides": "slides sunum",
    "notes": "lecture notes ders notu notlar", "questions": "study questions çalışma soruları",
    "sim": "simulator simulation simülatör simülasyon", "pdf": "pdf", "video": "video youtube",
    "app": "app apps tool araç araçlar", "game": "game games oyun oyunlar", "art": "art",
    "book": "book kitap", "pub": "publication paper yayın makale", "ref": "reference"
  };

  var BOOST = { "course": 2, "app": 2, "game": 2 };

  var input = document.getElementById("site-search-input");
  var resultsElement = document.getElementById("site-search-results");
  var statusElement = document.getElementById("site-search-status");

  var records = null;
  var loading = null;

  /* Turkish-aware folding: İ and I become i, then ı ş ğ ü ö ç and other
     accented letters lose their marks. */
  function fold(value) {
    return String(value || "")
      .replace(/İ/g, "i")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/ı/g, "i");
  }

  function words(value) {
    return fold(value).split(/[^\p{L}\p{N}]+/u).filter(Boolean);
  }

  function prepare(data) {
    return data.map(function (r) {
      var tw = words(r.t);
      var xw = words(r.x);
      return {
        r: r,
        tw: tw,
        xw: xw,
        dw: words(r.d),
        gw: words(r.g),
        kw: words((KINDS[r.k] || "") + " " + (KIND_WORDS[r.k] || "")),
        tj: " " + tw.join(" ") + " ",
        xj: " " + xw.join(" ") + " "
      };
    });
  }

  function load() {
    if (!loading) {
      statusElement.textContent = "Loading…";
      loading = fetch(INDEX_URL)
        .then(function (response) {
          if (!response.ok) {
            throw new Error("Search index could not be loaded.");
          }
          return response.json();
        })
        .then(function (data) {
          records = prepare(data);
        });
      loading.catch(function (error) {
        console.error("Search error:", error);
        statusElement.textContent = "Search is temporarily unavailable.";
      });
    }
    return loading;
  }

  /* best weight of a query term in a word list: exact word, else word prefix;
     one-character terms must match a whole word */
  function hit(list, term, exact, prefix) {
    var best = 0;
    for (var i = 0; i < list.length; i++) {
      var w = list[i];
      if (w === term) {
        return exact;
      }
      if (prefix > best && term.length > 1 && w.lastIndexOf(term, 0) === 0) {
        best = prefix;
      }
    }
    return best;
  }

  /* All query words must match (each as the start of a word in the title,
     tags or description). Title matches weigh far more than description matches; the
     whole query as a phrase in the title adds a bonus. If no page has every
     word (old addresses sent here by 404.md), pages with some of the words are
     ranked instead, rare words counting more. */
  function rank(terms) {
    var phrase = " " + terms.join(" ");
    var whole = phrase + " ";
    var rows = [];
    var df = terms.map(function () { return 0; });

    for (var i = 0; i < records.length; i++) {
      var e = records[i];
      var parts = [];
      var matched = 0;

      for (var j = 0; j < terms.length; j++) {
        var term = terms[j];
        var s = Math.max(
          hit(e.tw, term, 10, 6),
          hit(e.xw, term, 8, 5)
        ) + Math.max(
          hit(e.gw, term, 3, 1.5),
          hit(e.dw, term, 2, 1.2),
          hit(e.kw, term, 1.5, 1)
        );
        parts.push(s);
        if (s > 0) {
          matched++;
          df[j]++;
        }
      }

      if (matched === 0) {
        continue;
      }

      var bonus = BOOST[e.r.k] || 0;
      if (e.tj === whole || e.xj === whole) {
        bonus += 12;
      }
      if (terms.length > 1 && (e.tj.indexOf(phrase) !== -1 || e.xj.indexOf(phrase) !== -1)) {
        bonus += 6;
      }
      if (e.tj.lastIndexOf(phrase, 0) === 0 || e.xj.lastIndexOf(phrase, 0) === 0) {
        bonus += 3;
      }
      rows.push({ e: e, parts: parts, bonus: bonus, matched: matched });
    }

    var exact = rows.filter(function (row) { return row.matched === terms.length; });
    var idf = df.map(function (n) { return Math.log(1 + records.length / (1 + n)); });

    var list = exact.length ? exact : rows;
    list.forEach(function (row) {
      var score = row.bonus;
      for (var j = 0; j < row.parts.length; j++) {
        score += exact.length ? row.parts[j] : row.parts[j] * idf[j];
      }
      row.score = score;
    });
    list.sort(function (a, b) {
      return (b.score - a.score) || (a.e.tw.length - b.e.tw.length);
    });
    return { rows: list, exact: exact.length > 0 };
  }

  function render(rows) {
    resultsElement.textContent = "";
    rows.forEach(function (row) {
      var r = row.e.r;
      var li = document.createElement("li");
      li.className = "site-search-result";

      var type = document.createElement("span");
      type.className = "site-search-result-type";
      type.textContent = KINDS[r.k] || "Page";
      li.appendChild(type);

      var h2 = document.createElement("h2");
      var a = document.createElement("a");
      a.href = r.u;
      a.textContent = r.t;
      h2.appendChild(a);
      li.appendChild(h2);

      if (r.d) {
        var p = document.createElement("p");
        p.textContent = r.d;
        li.appendChild(p);
      }
      resultsElement.appendChild(li);
    });
  }

  function search(query) {
    if (!records) {
      return;
    }
    var terms = words(query);
    if (fold(query).trim().length < 2 || !terms.length) {
      resultsElement.textContent = "";
      statusElement.textContent = query.trim() ? "Type at least 2 characters." : "Search " + records.length + " items.";
      return;
    }

    var result = rank(terms);
    var rows = result.rows;

    if (!rows.length) {
      resultsElement.textContent = "";
      statusElement.textContent = "No results found.";
      if (missingFrom) {
        statusElement.appendChild(document.createTextNode(" Try other words, or browse the "));
        var home = document.createElement("a");
        home.href = "/";
        home.textContent = "home page";
        statusElement.appendChild(home);
        statusElement.appendChild(document.createTextNode(" or the "));
        var map = document.createElement("a");
        map.href = "/sitemap/";
        map.textContent = "sitemap";
        statusElement.appendChild(map);
        statusElement.appendChild(document.createTextNode("."));
      }
      return;
    }

    var n = rows.length;
    var text;
    if (!result.exact) {
      text = "No page contains every word. Closest matches:";
    } else if (n > MAX) {
      text = "Showing the best " + MAX + " of " + n + " results.";
    } else {
      text = n + (n === 1 ? " result" : " results");
    }
    statusElement.textContent = text;
    render(rows.slice(0, MAX));
  }

  /* keep the query in the address, so Back from a result and a shared link
     bring the same search back */
  function remember(query) {
    var url = new URL(window.location.href);
    if (query.trim()) {
      url.searchParams.set("q", query);
    } else {
      url.searchParams.delete("q");
    }
    url.searchParams.delete("from");
    history.replaceState(null, "", url.pathname + url.search + url.hash);
  }

  function run() {
    load().then(function () {
      search(input.value);
    });
  }

  var params = new URLSearchParams(window.location.search);
  var initialQuery = params.get("q");
  var missingFrom = params.get("from");
  var missingElement = document.getElementById("site-search-missing");

  if (missingFrom && missingElement) {
    var code = document.createElement("code");
    code.textContent = missingFrom;
    missingElement.textContent = "The page ";
    missingElement.appendChild(code);
    missingElement.appendChild(document.createTextNode(" no longer exists. These are the closest matches on the site:"));
    missingElement.hidden = false;
  }

  input.focus();

  if (initialQuery) {
    input.value = initialQuery;
    run();
  }

  input.addEventListener("input", function () {
    remember(input.value);
    run();
  });
  input.addEventListener("focus", run);
  input.addEventListener("pointerdown", run);

})();
</script>
