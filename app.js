/* Broker Ready AL: lean study guide. Vanilla JS, hash routes, data from /data/*.json, localStorage for small prefs. */
(function () {
  "use strict";
  var LS = "brready-v1";
  var store = (function () { try { return JSON.parse(localStorage.getItem(LS)) || {}; } catch (e) { return {}; } })();
  function save() { try { localStorage.setItem(LS, JSON.stringify(store)); } catch (e) {} }
  var app = document.getElementById("app");
  var DATA = null;
  var quiz = null;

  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); }
  function boldify(text, bold) {
    var t = esc(text);
    if (!bold) return t;
    var b = esc(bold), i = t.indexOf(b);
    return i >= 0 ? t.slice(0, i) + "<b>" + b + "</b>" + t.slice(i + b.length) : t + " <b>(" + b + ")</b>";
  }
  function topicById(id) { return DATA.topics.filter(function (t) { return t.id === id; })[0]; }
  function qsFor(filter) { return DATA.questions.filter(filter); }
  function countIn(id) { return qsFor(function (q) { return q.topic === id; }).length; }
  function letter(i) { return String.fromCharCode(65 + i); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function setTab(tab) {
    document.querySelectorAll("[data-tab]").forEach(function (a) {
      var on = a.getAttribute("data-tab") === tab; a.classList.toggle("on", on);
      if (on) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
  }
  function render(html, tab, title) {
    app.innerHTML = html; setTab(tab || "");
    document.title = (title ? title + " \u2014 " : "") + "Broker Ready AL";
    window.scrollTo(0, 0);
  }

  // ---------- Home ----------
  function home() {
    var n = qsFor(function (q) { return q.section === "national"; }).length;
    var s = qsFor(function (q) { return q.section === "state"; }).length;
    render(
      '<p class="hello">Hi Ashley, ready to study?</p>' +
      '<section class="hero"><h1>Alabama broker exam, the high-yield version.</h1>' +
      '<p>Scannable cheat sheets, the Alabama law that changed in 2025, and quick practice by the official broker topic weights.</p>' +
      '<div class="stats"><span class="chip">National 80 q &#183; 2.5 hrs</span><span class="chip">State 40 q &#183; 1 hr</span><span class="chip">Pass: scaled 70</span></div></section>' +
      '<div class="grid two home">' +
      card("#/cheats", "1", "High-yield cheat sheets", DATA.guide.cheats.length + " one-screen sheets: math, foreclosure, tax, RECAD, trust funds, QB duties, Recovery Fund.") +
      card("#/law", "2", "Alabama law highlights", "Caveat emptor, dual agency after 2025, transaction facilitator, title theory, RECAD, Acts 2025-59 and 2025-380.") +
      card("#/bank", "3", "Question bank", (n + s) + " original questions (" + n + " national, " + s + " state) by official broker topic weight, each with the answer and why.") +
      card("#/quiz", "4", "Quick quiz", "Pick a topic, a section, or everything. Tap an answer, see right or wrong and why, then next.") +
      card("#/cards", "5", "Alabama flashcards", DATA.flash.cards.length + " terms with the definition, an exam tip and the citation. Tap to flip, filter by topic.") +
      '</div>', "", "");
  }
  function card(href, k, h, p) { return '<a class="card" href="' + href + '"><span class="k">Section ' + k + '</span><h3>' + esc(h) + '</h3><p>' + esc(p) + '</p></a>'; }

  // ---------- Cheat sheets ----------
  function cheats(id) {
    var list = DATA.guide.cheats;
    if (id) {
      var c = list.filter(function (x) { return x.id === id; })[0];
      if (!c) return cheats();
      var i = list.indexOf(c), prev = list[i - 1], next = list[i + 1];
      render('<div class="crumbs"><a href="#/cheats">&#8592; All cheat sheets</a></div><h1>' + esc(c.title) + '</h1>' +
        '<ul class="facts">' + c.items.map(function (it) {
          if (it.needsReview) return '<li class="nr"><span class="badge nr">Needs review</span>' + esc(it.text) + '<span class="src">' + esc(it.note) + '</span></li>';
          return '<li>' + boldify(it.text, it.bold) + '<span class="src">Source: ' + esc(it.source) + '</span></li>';
        }).join("") + '</ul>' +
        '<div class="row">' + (prev ? '<a class="btn alt" href="#/cheats/' + prev.id + '">&#8592; ' + esc(prev.title) + '</a>' : "") +
        (next ? '<a class="btn" href="#/cheats/' + next.id + '">' + esc(next.title) + ' &#8594;</a>' : "") + '</div>', "cheats", c.title);
      return;
    }
    render('<h1>High-yield cheat sheets</h1><p class="lede">One screen per topic. The testable fact is in bold. Anything not yet verified shows a <span class="badge nr">Needs review</span> badge with the number left out.</p>' +
      '<div class="grid two">' + list.map(function (c) {
        var nr = c.items.filter(function (x) { return x.needsReview; }).length;
        return '<a class="card" href="#/cheats/' + c.id + '"><h3>' + esc(c.title) + '</h3><p>' + c.items.length + ' facts' + (nr ? ' &#183; <span class="badge nr">' + nr + ' needs review</span>' : '') + '</p></a>';
      }).join("") + '</div>', "cheats", "Cheat sheets");
  }

  // ---------- Alabama law ----------
  function law() {
    var lab = { verified: ['ok', 'Verified'], changed: ['chg', 'Changed in 2025'], info: ['info', 'Heads-up'], review: ['nr', 'Needs review'] };
    render('<h1>Alabama law highlights</h1><p class="lede">What makes Alabama different, including the 2025 agency changes the Feb 2026 state outline reflects.</p>' +
      '<div class="grid two law">' + DATA.guide.law.map(function (l) {
        var b = lab[l.status] || lab.verified;
        return '<article class="card"><span class="badge ' + b[0] + '">' + b[1] + '</span><h3 style="margin-top:8px">' + esc(l.title) + '</h3>' +
          '<p style="color:var(--ink)">' + esc(l.body) + '</p><div class="tip"><b>Exam tip:</b> ' + esc(l.examTip) + '</div>' +
          '<ul>' + l.sources.map(function (s) { return '<li>' + esc(s) + '</li>'; }).join("") + '</ul></article>';
      }).join("") + '</div>', "law", "Alabama law");
  }

  // ---------- Question bank ----------
  function bank(topicId) {
    if (topicId) {
      var t = topicById(topicId); if (!t) return bank();
      var qs = qsFor(function (q) { return q.topic === topicId; });
      render('<div class="crumbs"><a href="#/bank/' + (t.section === "state" ? "s" : "n") + '">&#8592; ' + (t.section === "state" ? "Alabama state" : "National") + ' topics</a></div>' +
        '<h1>' + esc(t.name) + '</h1><p class="lede">' + t.examItems + ' of ' + (t.section === "state" ? 40 : 80) + ' broker exam items &#183; ' + qs.length + ' practice questions</p>' +
        '<div class="row" style="margin:0 0 14px"><a class="btn" href="#/quiz/' + t.id + '">Quiz me on this topic</a></div>' +
        (qs.length ? qs.map(function (q, i) {
          return '<article class="card q"><div class="meta"><span class="tag">' + esc(q.id) + '</span><span class="tag">' + esc(q.cognitive) + '</span></div>' +
            '<h3>' + (i + 1) + '. ' + esc(q.stem) + '</h3><ol>' + q.choices.map(function (c, j) {
              return '<li class="' + (j === q.answer ? 'right' : '') + '">' + letter(j) + '. ' + esc(c) + (j === q.answer ? ' &#10003;' : '') + '</li>';
            }).join("") + '</ol><div class="why"><b>Why:</b> ' + esc(q.why) + '<span class="src">Source: ' + esc(q.source) + '</span></div></article>';
        }).join("") : '<p class="card">No questions on this topic for brokers.</p>'), "bank", t.name);
      return;
    }
    var sec = store.bankSec === "s" ? "state" : "national";
    bankList(sec);
  }
  function bankList(sec) {
    var ts = DATA.topics.filter(function (t) { return t.section === sec; });
    var total = sec === "state" ? 40 : 80;
    render('<h1>Question bank</h1><p class="lede">Browse by the official Pearson VUE <b>broker</b> topic weights. Each question shows the answer and why.</p>' +
      '<div class="seg" role="group" aria-label="Exam section"><button type="button" data-sec="national" class="' + (sec === "national" ? "on" : "") + '">National (80)</button><button type="button" data-sec="state" class="' + (sec === "state" ? "on" : "") + '">Alabama state (40)</button></div>' +
      '<div class="grid two">' + ts.map(function (t) {
        var n = countIn(t.id), pct = Math.round(t.examItems / total * 100);
        var inner = '<div class="topic"><div><h3>' + esc(t.name) + '</h3><p>' + n + ' practice questions' + (t.examItems === 0 ? ' &#183; not on the broker exam' : '') + '</p></div><div class="w"><b>' + t.examItems + '</b>' + pct + '% of exam</div></div><div class="bar"><i style="width:' + Math.min(100, pct * 2.5) + '%"></i></div>';
        return t.examItems === 0 ? '<div class="card" style="opacity:.6">' + inner + '</div>' : '<a class="card" href="#/bank/' + t.id + '">' + inner + '</a>';
      }).join("") + '</div>', "bank", "Question bank");
    app.querySelectorAll("[data-sec]").forEach(function (b) {
      b.addEventListener("click", function () { store.bankSec = b.getAttribute("data-sec") === "state" ? "s" : "n"; save(); bankList(b.getAttribute("data-sec")); });
    });
  }

  // ---------- Quick quiz ----------
  function scopeLabel(scope) {
    if (scope === "all") return "Everything";
    if (scope === "national") return "National section";
    if (scope === "state") return "Alabama state section";
    var t = topicById(scope); return t ? t.name : "Everything";
  }
  function scopeFilter(scope) {
    if (scope === "all") return function () { return true; };
    if (scope === "national" || scope === "state") return function (q) { return q.section === scope; };
    return function (q) { return q.topic === scope; };
  }
  function quizPicker(pre) {
    var scope = pre || store.quizScope || "all";
    var opt = function (v, l) { return '<option value="' + v + '"' + (v === scope ? " selected" : "") + '>' + esc(l) + '</option>'; };
    var topicOpts = function (sec) { return DATA.topics.filter(function (t) { return t.section === sec && countIn(t.id); }).map(function (t) { return opt(t.id, t.name + " (" + countIn(t.id) + ")"); }).join(""); };
    render('<h1>Quick quiz</h1><p class="lede">Tap an answer to see right or wrong and why. No scores, no timer, just reps.</p>' +
      '<div class="card"><label class="sel" for="scope">What do you want to practice?</label><select id="scope">' +
      opt("all", "Everything (" + DATA.questions.length + ")") + opt("national", "National section only") + opt("state", "Alabama state section only") +
      '<optgroup label="National topics">' + topicOpts("national") + '</optgroup><optgroup label="Alabama state topics">' + topicOpts("state") + '</optgroup></select>' +
      '<div class="row"><button class="btn full" id="go" type="button">Start quiz</button></div></div>', "quiz", "Quick quiz");
    document.getElementById("go").addEventListener("click", function () {
      var v = document.getElementById("scope").value; store.quizScope = v; save(); startQuiz(v);
    });
  }
  function startQuiz(scope) {
    quiz = { scope: scope, items: shuffle(qsFor(scopeFilter(scope))), i: 0 };
    if (location.hash !== "#/quiz/run") location.hash = "#/quiz/run"; else showQ();
  }
  function showQ() {
    if (!quiz) return quizPicker();
    if (quiz.i >= quiz.items.length) {
      render('<h1>Nice work.</h1><p class="lede">You went through all ' + quiz.items.length + ' questions in ' + esc(scopeLabel(quiz.scope)) + '.</p>' +
        '<div class="row"><button class="btn" id="again" type="button">Go again</button><a class="btn alt" href="#/quiz">Pick another topic</a></div>', "quiz", "Quiz done");
      document.getElementById("again").addEventListener("click", function () { startQuiz(quiz.scope); });
      return;
    }
    var q = quiz.items[quiz.i], t = topicById(q.topic);
    render('<div class="crumbs"><a href="#/quiz">&#8592; Change topic</a></div>' +
      '<div class="progress">' + esc(scopeLabel(quiz.scope)) + ' &#183; ' + (quiz.i + 1) + ' of ' + quiz.items.length + '</div>' +
      '<article class="card" style="margin-top:8px"><div class="q meta" style="display:flex;gap:6px;flex-wrap:wrap"><span class="tag">' + esc(t.section === "state" ? "Alabama" : "National") + '</span><span class="tag">' + esc(t.name) + '</span></div>' +
      '<h2 style="margin:6px 0 0;color:var(--ink);font-size:18px;line-height:1.4">' + esc(q.stem) + '</h2>' +
      '<div class="choices">' + q.choices.map(function (c, j) { return '<button type="button" class="choice" data-i="' + j + '"><span class="l">' + letter(j) + '</span><span>' + esc(c) + '</span></button>'; }).join("") + '</div>' +
      '<div id="res"></div></article>', "quiz", "Quiz");
    app.querySelectorAll(".choice").forEach(function (b) {
      b.addEventListener("click", function () {
        var pick = +b.getAttribute("data-i"), ok = pick === q.answer;
        app.querySelectorAll(".choice").forEach(function (x) {
          var i = +x.getAttribute("data-i"); x.disabled = true;
          if (i === q.answer) x.classList.add("right"); else if (i === pick) x.classList.add("wrong");
        });
        document.getElementById("res").innerHTML = '<div class="result ' + (ok ? "ok" : "no") + '" role="status"><strong>' + (ok ? "&#10003; Right" : "&#10007; Not quite. Answer: " + letter(q.answer)) + '</strong>' + esc(q.why) +
          '<span class="src">Source: ' + esc(q.source) + '</span></div><div class="row"><button class="btn full" id="next" type="button">' + (quiz.i + 1 < quiz.items.length ? "Next question &#8594;" : "Finish") + '</button></div>';
        var n = document.getElementById("next"); n.focus({ preventScroll: true });
        n.addEventListener("click", function () { quiz.i++; showQ(); });
      });
    });
  }


  // ---------- Flashcards ----------
  var deck = { topic: "all", order: [], i: 0, back: false };
  function buildDeck(topic, shuf) {
    var list = DATA.flash.cards.filter(function (c) { return topic === "all" || c.topic === topic; });
    deck.topic = topic; deck.order = shuf ? shuffle(list) : list; deck.i = 0; deck.back = false;
  }
  function cardsPage() {
    if (!deck.order.length) buildDeck(store.cardTopic || "all", false);
    var topics = ["all"].concat(DATA.flash.topics);
    render('<h1>Alabama flashcards</h1><p class="lede">Term on the front. Tap the card to see the definition, exam tip and citation. Updated for the 2025 changes.</p>' +
      '<div class="chips" role="group" aria-label="Filter by topic">' + topics.map(function (t) {
        var n = t === "all" ? DATA.flash.cards.length : DATA.flash.cards.filter(function (c) { return c.topic === t; }).length;
        return '<button type="button" class="chipb' + (t === deck.topic ? " on" : "") + '" data-topic="' + esc(t) + '" aria-pressed="' + (t === deck.topic) + '">' + esc(t === "all" ? "All" : t) + " (" + n + ")</button>";
      }).join("") + '</div><div id="deck"></div>', "cards", "Flashcards");
    app.querySelectorAll("[data-topic]").forEach(function (b) {
      b.addEventListener("click", function () { var t = b.getAttribute("data-topic"); store.cardTopic = t; save(); buildDeck(t, false); cardsPage(); });
    });
    showCard();
  }
  function showCard() {
    var host = document.getElementById("deck"); if (!host) return;
    var c = deck.order[deck.i];
    if (!c) { host.innerHTML = '<p class="card">No cards in this topic.</p>'; return; }
    var badge = c.changedIn2025 ? '<span class="badge chg">Changed in 2025</span>' : "";
    host.innerHTML = '<div class="progress" aria-live="polite">' + esc(c.topic) + " &#183; card " + (deck.i + 1) + " of " + deck.order.length + '</div>' +
      '<button type="button" class="flip' + (deck.back ? " back" : "") + '" id="flip" aria-label="Flashcard: ' + esc(c.term) + '. Tap to flip." style="margin-top:8px"><div class="inner">' +
      '<div class="face front"><div style="margin-bottom:12px">' + badge + '</div><div class="t">' + esc(c.term) + '</div><div class="hint">Tap to flip</div></div>' +
      '<div class="face back"><span class="tag">' + esc(c.term) + '</span><div class="def">' + badge + " " + esc(c.definition) + '</div>' +
      '<div class="tipbox"><b>Exam tip:</b> ' + esc(c.tip) + '</div><span class="src">Source: ' + esc(c.source) + '</span></div></div></button>' +
      '<div class="nav"><button type="button" class="btn alt" id="prev">&#8592; Back</button><button type="button" class="btn alt" id="shuf">Shuffle</button><button type="button" class="btn" id="next">Next &#8594;</button></div>';
    document.getElementById("flip").addEventListener("click", function () { deck.back = !deck.back; this.classList.toggle("back", deck.back); });
    document.getElementById("prev").addEventListener("click", function () { deck.i = (deck.i - 1 + deck.order.length) % deck.order.length; deck.back = false; showCard(); });
    document.getElementById("next").addEventListener("click", function () { deck.i = (deck.i + 1) % deck.order.length; deck.back = false; showCard(); });
    document.getElementById("shuf").addEventListener("click", function () { buildDeck(deck.topic, true); showCard(); });
  }

  // ---------- Router ----------
  function route() {
    if (!DATA) return;
    var parts = (location.hash.replace(/^#\/?/, "") || "").split("/");
    var p = parts[0], arg = parts[1];
    if (p === "cheats") cheats(arg);
    else if (p === "law") law();
    else if (p === "install") installPage();
    else if (p === "cards") cardsPage();
    else if (p === "bank") { if (arg === "n" || arg === "s") { store.bankSec = arg; save(); bank(); } else bank(arg); }
    else if (p === "quiz") { if (arg === "run") showQ(); else if (arg) { store.quizScope = arg; save(); quizPicker(arg); } else quizPicker(); }
    else home();
  }
  window.addEventListener("hashchange", route);
  Promise.all(["topics", "questions", "guide", "flashcards"].map(function (n) { return fetch("data/" + n + ".json").then(function (r) { if (!r.ok) throw new Error(n); return r.json(); }); }))
    .then(function (d) { DATA = { topics: d[0], questions: d[1], guide: d[2], flash: d[3] }; route(); })
    .catch(function () { app.innerHTML = '<p class="card">Could not load the study data. Check your connection and reload.</p>'; });

  // ---------- PWA: service worker + install prompt (same pattern as Magic City Nights) ----------
  var nav = window.navigator;
  if ("serviceWorker" in nav && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {
    window.addEventListener("load", function () { nav.serviceWorker.register("sw.js").catch(function () {}); });
  }
  var mq = window.matchMedia ? window.matchMedia("(display-mode: standalone)") : null;
  function isStandalone() { return (mq && mq.matches) || nav.standalone === true; }
  var isIOS = /iphone|ipad|ipod/i.test(nav.userAgent) || (nav.platform === "MacIntel" && nav.maxTouchPoints > 1);
  var deferred = null, bar = null;
  function dismissedRecently() { return store.instDismiss && Date.now() - store.instDismiss < 14 * 864e5; }
  function hideBar(remember) { if (remember) { store.instDismiss = Date.now(); save(); } if (bar) { bar.remove(); bar = null; } }
  function showBar(mode) {
    if (bar || isStandalone() || dismissedRecently()) return;
    bar = document.createElement("div"); bar.className = "inst"; bar.setAttribute("role", "region"); bar.setAttribute("aria-label", "Install Broker Ready AL");
    bar.innerHTML = '<img src="icons/icon-192.png" width="40" height="40" alt=""><div><b>Get the app</b>' + (mode === "ios" ? "Add Broker Ready to your Home Screen" : "Study offline, full-screen") + '</div>' +
      '<button type="button" class="btn" id="inst-go">Install</button><button type="button" class="x" id="inst-x" aria-label="Dismiss install prompt">&#215;</button>';
    document.body.appendChild(bar);
    bar.querySelector("#inst-x").addEventListener("click", function () { hideBar(true); });
    bar.querySelector("#inst-go").addEventListener("click", function () {
      var d = deferred; deferred = null; if (!d) { hideBar(false); return; }
      d.prompt(); d.userChoice.then(function (c) { hideBar(c && c.outcome === "dismissed"); }).catch(function () { hideBar(false); });
    });
  }
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); deferred = e; showBar("android"); });
  window.addEventListener("appinstalled", function () { deferred = null; hideBar(false); });
  // ---------- iPhone / iPad Safari: first-run "Add to Home Screen" card ----------
  var isSafariIOS = isIOS && /safari/i.test(nav.userAgent) && !/crios|fxios|edgios|opios|gsa\//i.test(nav.userAgent);
  var STEPS = '<ol class="steps"><li><b>Tap the Share button</b> <span aria-hidden="true">(the square with the arrow, at the bottom of Safari)</span>.</li><li><b>Tap Add to Home Screen.</b></li><li><b>Tap Add.</b></li></ol>';
  function iosCard() {
    var host = document.getElementById("ioscard");
    if (!host) return;
    if (!isSafariIOS || isStandalone() || store.iosDismiss) { host.innerHTML = ""; return; }
    host.innerHTML = '<section class="ioscard" role="region" aria-label="Install Broker Ready AL on your iPhone"><button type="button" class="x" id="ios-x" aria-label="Dismiss install tips">&#215;</button>' +
      '<img src="icons/icon-192.png" width="44" height="44" alt=""><div><h2>Install on your iPhone</h2><p>Open it like an app and study offline.</p>' + STEPS + '</div></section>';
    document.getElementById("ios-x").addEventListener("click", function () { store.iosDismiss = 1; save(); iosCard(); });
  }
  function installPage() {
    var standalone = isStandalone();
    render('<div class="crumbs"><a href="#/">&#8592; Home</a></div><h1>How to install</h1>' +
      (standalone ? '<p class="card">You are already using the installed app. &#10003;</p>' : '') +
      '<div class="card"><h3>iPhone or iPad (Safari)</h3>' + STEPS +
      '<p>Use Safari for this. After the first load it works offline.</p></div>' +
      '<div class="card" style="margin-top:12px"><h3>Android (Chrome)</h3><ol class="steps"><li>Tap the install prompt, or the &#8942; menu.</li><li>Tap <b>Install app</b> or <b>Add to Home screen</b>.</li></ol></div>' +
      (isSafariIOS && store.iosDismiss ? '<div class="row"><button type="button" class="btn alt" id="ios-show">Show the install tip on the home screen again</button></div>' : ''), "", "How to install");
    var b = document.getElementById("ios-show");
    if (b) b.addEventListener("click", function () { delete store.iosDismiss; save(); iosCard(); b.remove(); });
  }
  iosCard();
})();
