/* Elie Mweze Biayi — shared site script (no dependencies). */
(function () {
  "use strict";

  /* Self-correcting SEO URLs: canonical / og:url / og:image / JSON-LD url follow the real domain. */
  try {
    var base = location.origin + location.pathname;
    var root = location.origin + location.pathname.replace(/[^\/]*$/, "");
    var canon = document.querySelector('link[rel="canonical"]'); if (canon) canon.href = base.replace(/index\.html?$/i, "");
    var ogu = document.querySelector('meta[property="og:url"]'); if (ogu) ogu.setAttribute("content", base);
    var ogi = document.querySelector('meta[property="og:image"]');
    if (ogi) { var v = ogi.getAttribute("content") || ""; if (!/^https?:/i.test(v)) ogi.setAttribute("content", root + v.replace(/^\.?\//, "")); }
    var ld = document.querySelector('script[type="application/ld+json"]');
    if (ld) { var j = JSON.parse(ld.textContent); j.url = root; ld.textContent = JSON.stringify(j); }
  } catch (e) {}

  /* Mobile navigation */
  var t = document.getElementById("navToggle"), n = document.getElementById("nav");
  if (t && n) {
    t.addEventListener("click", function () {
      var open = n.classList.toggle("open");
      t.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* Footer year */
  var yr = document.getElementById("yr"); if (yr) yr.textContent = new Date().getFullYear();

  /* Scroll reveal */
  var els = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window) || window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    els.forEach(function (e) { e.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -40px 0px" });
    els.forEach(function (e) { io.observe(e); });
  }

  /* Publication filter (research page). Each .pub carries data-topics="kinetics neutronics ..." */
  var controls = document.querySelectorAll("[data-filter]");
  if (controls.length) {
    var apply = function (f) {
      controls.forEach(function (c) { c.setAttribute("aria-pressed", c.getAttribute("data-filter") === f ? "true" : "false"); });
      document.querySelectorAll(".pub").forEach(function (p) {
        var topics = (p.getAttribute("data-topics") || "").split(/\s+/);
        p.hidden = !(f === "all" || topics.indexOf(f) !== -1);
      });
      document.querySelectorAll("[data-pubgroup]").forEach(function (g) {
        var any = g.querySelectorAll(".pub:not([hidden])").length > 0;
        var note = g.querySelector(".empty-note");
        if (note) note.style.display = any ? "none" : "block";
      });
      var st = document.getElementById("filterStatus");
      if (st) {
        var shown = document.querySelectorAll(".pub:not([hidden])").length;
        st.textContent = shown + (shown === 1 ? " item" : " items") + " shown";
      }
    };
    controls.forEach(function (c) {
      c.addEventListener("click", function () {
        var f = c.getAttribute("data-filter");
        if (c.classList.contains("area") && c.getAttribute("aria-pressed") === "true") f = "all";
        apply(f);
        if (c.classList.contains("area")) {
          var target = document.getElementById("publications");
          if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      });
    });
    var h = (location.hash || "").replace("#topic-", "");
    apply(/^(kinetics|neutronics|design|materials|collab)$/.test(h) ? h : "all");
  }

  /* BibTeX: toggle + copy */
  document.querySelectorAll("[data-bib]").forEach(function (b) {
    b.addEventListener("click", function () {
      var pre = document.getElementById(b.getAttribute("data-bib"));
      if (!pre) return;
      var show = pre.hidden;
      pre.hidden = !show;
      b.setAttribute("aria-expanded", show ? "true" : "false");
      if (show && navigator.clipboard) {
        navigator.clipboard.writeText(pre.textContent).then(function () {
          var old = b.lastChild.textContent; b.lastChild.textContent = " Copied!";
          setTimeout(function () { b.lastChild.textContent = old; }, 1600);
        }).catch(function () {});
      }
    });
  });

  /* Contact form: compose an e-mail in the visitor's own mail app (nothing is sent to a server). */
  var form = document.getElementById("contactForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = form.elements.name.value.trim(), from = form.elements.email.value.trim(), msg = form.elements.message.value.trim();
      var subject = "Website contact" + (name ? " — " + name : "");
      var body = msg + "\n\n— " + name + (from ? " <" + from + ">" : "");
      location.href = "mailto:" + form.getAttribute("data-to") + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    });
  }
})();
