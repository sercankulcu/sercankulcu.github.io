/* Small pictures of the pages of a PDF, for the PDF tools (page organizer, splitter, fill & sign).

   const pages = await PdfPages.open(bytes);     bytes: Uint8Array or ArrayBuffer (copied, stays usable)
   pages.count                                   number of pages
   pages.show(box, n, { width: 120 })            draws page n (from 1) into the element when it comes
                                                 near the screen; the box gets the page's aspect ratio
   pages.forget(box)                             call for a box that is taken out of the page
   const canvas = await pages.draw(n, { width, height, dpr })   one page at any size, fitted into
                                                 width x height CSS pixels
   pages.close()                                 frees everything; late drawings are dropped

   PdfPages.from(doc)   the same for a pdf.js document that is already open (close() leaves it open).
   PdfPages.lib()       pdf.js itself, loaded once.
   PdfPages.open rejects when pdf.js cannot be loaded or read the file: the tool should then go on
   with numbered boxes.

   A box holds only the canvas (class "pdf-page-canvas"); everything else belongs to the tool.
   At most MAX_KEPT pictures are kept: the ones off the screen are dropped first and drawn again
   when they come back, so a PDF with hundreds of pages does not fill a phone's memory. */
(function () {
  "use strict";
  var BASE = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/6.1.200/";
  var MAX_KEPT = 120, AT_ONCE = 2;
  var libPromise = null;

  function lib() {
    if (!libPromise) {
      libPromise = import(BASE + "pdf.min.mjs").then(function (l) {
        l.GlobalWorkerOptions.workerSrc = BASE + "pdf.worker.min.mjs";
        return l;
      });
      libPromise.catch(function () { libPromise = null; });
    }
    return libPromise;
  }

  function Pages(doc, own) {
    var closed = false, waiting = [], running = 0, kept = 0, boxes = new Map(), observer = null;

    function draw(n, set) {
      set = set || {};
      return doc.getPage(n).then(function (page) {
        if (closed) return null;
        var base = page.getViewport({ scale: 1 });
        var dpr = set.dpr || Math.min(window.devicePixelRatio || 1, 2);
        var fit = Math.min((set.width || 120) / base.width, (set.height || Infinity) / base.height);
        var view = page.getViewport({ scale: fit * dpr });
        var canvas = document.createElement("canvas");
        canvas.className = "pdf-page-canvas";
        canvas.width = Math.max(1, Math.round(view.width));
        canvas.height = Math.max(1, Math.round(view.height));
        return page.render({ canvasContext: canvas.getContext("2d"), viewport: view }).promise.then(function () {
          page.cleanup();
          return closed ? null : canvas;
        });
      });
    }

    function drop(box, state) {
      if (!state.canvas) return;
      state.canvas.remove();
      state.canvas.width = state.canvas.height = 0;   /* gives the memory back at once */
      state.canvas = null;
      kept--;
    }

    function next() {
      while (running < AT_ONCE && waiting.length && !closed) {
        var box = waiting.shift(), state = boxes.get(box);
        if (!state || state.canvas || !state.near) { if (state) state.queued = false; continue; }
        running++;
        start(box, state);
      }
    }
    function start(box, state) {
      draw(state.n, state.set).then(function (canvas) {
        if (!canvas || boxes.get(box) !== state) return;
        box.style.aspectRatio = canvas.width + " / " + canvas.height;
        box.appendChild(canvas);
        state.canvas = canvas;
        kept++;
        if (kept > MAX_KEPT) boxes.forEach(function (s, b) { if (kept > MAX_KEPT && s.canvas && !s.near) drop(b, s); });
      }).catch(function () { /* a page that cannot be drawn keeps its empty box */ }).then(function () {
        state.queued = false;
        running--;
        next();
      });
    }
    function want(box, state) {
      if (state.canvas || state.queued) return;
      state.queued = true;
      waiting.push(box);
      next();
    }

    observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var state = boxes.get(entry.target);
        if (!state) return;
        state.near = entry.isIntersecting;
        if (state.near) want(entry.target, state);
      });
    }, { rootMargin: "300px" });

    this.count = doc.numPages;
    this.doc = doc;
    this.draw = draw;
    this.show = function (box, n, set) {
      this.forget(box);
      boxes.set(box, { n: n, set: set, near: false, queued: false, canvas: null });
      observer.observe(box);
    };
    this.forget = function (box) {
      var state = boxes.get(box);
      if (!state) return;
      observer.unobserve(box);
      boxes.delete(box);
      drop(box, state);
    };
    this.close = function () {
      if (closed) return;
      closed = true;
      observer.disconnect();
      boxes.forEach(function (state, box) { drop(box, state); });
      boxes.clear();
      waiting = [];
      if (own) doc.loadingTask.destroy().catch(function () {});
    };
  }

  window.PdfPages = {
    lib: lib,
    from: function (doc) { return new Pages(doc, false); },
    open: function (bytes) {
      return lib().then(function (l) {
        /* pdf.js takes the bytes over for its worker, so it gets a copy */
        return l.getDocument({
          data: new Uint8Array(bytes).slice(),
          /* decoders of scanned black-and-white and JPEG 2000 pictures; without them such pictures vanish silently */
          wasmUrl: "https://cdn.jsdelivr.net/npm/pdfjs-dist@6.1.200/wasm/"
        }).promise;
      }).then(function (doc) { return new Pages(doc, true); });
    }
  };
})();
