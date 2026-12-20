/* Dominion Web Design Pro: "Listen to this page" button.
   Reads the main page content aloud with the browser's own speech engine (no download, no cost,
   nothing loads until the button is pressed). Hidden on browsers without speech support. */
(function () {
  "use strict";
  var btn = document.querySelector("[data-listen]");
  var synth = window.speechSynthesis;
  if (!btn || !synth || typeof SpeechSynthesisUtterance === "undefined") return;
  btn.hidden = false;
  var label = btn.querySelector(".listen-btn__label");
  var playing = false;
  var queue = [];

  function setState(on) {
    playing = on;
    btn.setAttribute("aria-pressed", on ? "true" : "false");
    if (label) label.textContent = on ? "Stop reading" : "Listen to this page";
  }

  function pageText() {
    var main = document.getElementById("main");
    if (!main) return "";
    var clone = main.cloneNode(true);
    clone.querySelectorAll("script, style, noscript, nav, .crumbs, [hidden], [aria-hidden='true'], svg, iframe, button, form").forEach(function (el) {
      el.remove();
    });
    // open every FAQ answer so it is read too
    var parts = [];
    clone.querySelectorAll("h1, h2, h3, h4, p, li, td, th, summary, figcaption, dd, dt, blockquote").forEach(function (el) {
      if (el.querySelector("p, li, h2, h3, td")) return; // read the innermost block only
      var t = el.textContent.replace(/\s+/g, " ").trim();
      if (t) parts.push(t);
    });
    return parts.join(". ").replace(/\.\s*\./g, ".");
  }

  // Chrome stops long utterances after about 15 seconds, so speak sentence-sized pieces
  function chunks(text) {
    var out = [];
    var sentences = text.match(/[^.!?]+[.!?]*/g) || [text];
    var buf = "";
    sentences.forEach(function (s) {
      if ((buf + s).length > 220 && buf) { out.push(buf.trim()); buf = ""; }
      buf += s;
    });
    if (buf.trim()) out.push(buf.trim());
    return out;
  }

  function pickVoice(lang) {
    var voices = synth.getVoices() || [];
    var base = lang.slice(0, 2);
    return voices.filter(function (v) { return v.lang && v.lang.toLowerCase().indexOf(base) === 0; })[0] || null;
  }

  function speakNext() {
    if (!playing) return;
    if (!queue.length) { setState(false); return; }
    var lang = (document.documentElement.lang || "en-US");
    var u = new SpeechSynthesisUtterance(queue.shift());
    u.lang = lang.indexOf("es") === 0 ? "es-US" : "en-US";
    var v = pickVoice(u.lang);
    if (v) u.voice = v;
    u.rate = 1;
    u.onend = speakNext;
    u.onerror = function () { setState(false); };
    synth.speak(u);
  }

  btn.addEventListener("click", function () {
    if (playing) {
      setState(false);
      queue = [];
      synth.cancel();
      return;
    }
    synth.cancel();
    queue = chunks(pageText());
    setState(true);
    speakNext();
  });

  window.addEventListener("pagehide", function () { synth.cancel(); });
})();
