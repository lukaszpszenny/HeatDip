/* Heat Dip site extras: copy-to-clipboard for the club text, and
   pause the short dip loop for people who prefer reduced motion,
   fold long sections on small screens, and the optional cookieless
   GoatCounter counter (off unless goatcounterCode is set in config.js). */
(function () {
  "use strict";
  var contact = document.getElementById("contact");
  function label(key, fallback) {
    var v = contact && contact.getAttribute("data-i18n-" + key);
    return v || fallback;
  }
  document.querySelectorAll("[data-copy-target]").forEach(function (btn) {
    var original = btn.textContent;
    btn.addEventListener("click", function () {
      var src = document.getElementById(btn.getAttribute("data-copy-target"));
      if (!src) return;
      var value = src.value || src.textContent || "";
      function done() {
        btn.textContent = label("copied", "Copied") + " ✓";
        setTimeout(function () { btn.textContent = original; }, 1800);
      }
      function fallback() {
        src.focus();
        src.select();
        try { if (document.execCommand("copy")) done(); } catch (e) {}
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(value).then(done).catch(fallback);
      } else {
        fallback();
      }
    });
  });
  // Notify buttons: one compact row instead of four copy/Gmail clusters.
  document.querySelectorAll("#notify .mail-cluster").forEach(function (c) {
    var a = c.querySelector("a[href^='mailto:']");
    if (a) c.parentNode.insertBefore(a, c);
    c.parentNode.removeChild(c);
  });
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("video.loop-video").forEach(function (v) {
    if (reduce) {
      v.removeAttribute("autoplay");
      v.pause();
      v.setAttribute("controls", "");
    }
  });

  // Small screens: show the first part of long sections, rest behind a button.
  var small = window.matchMedia && window.matchMedia("(max-width: 599px)").matches;
  var folds = [];
  function fold(section, items, after) {
    if (!section || !items.length || !after) return;
    var label = section.getAttribute("data-mfold");
    if (!label) return;
    items.forEach(function (el) { el.classList.add("mfold-item"); });
    section.classList.add("mfold-on");
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "btn btn-ghost mfold-btn";
    btn.setAttribute("aria-expanded", "false");
    btn.textContent = label + " ▾";
    btn.addEventListener("click", function () { open(section); });
    after.parentNode.insertBefore(btn, after.nextSibling);
    section._mfoldBtn = btn;
    folds.push(section);
  }
  function open(section) {
    section.classList.remove("mfold-on");
    if (section._mfoldBtn) section._mfoldBtn.parentNode.removeChild(section._mfoldBtn);
    section._mfoldBtn = null;
  }
  function q(root, sel) { return root ? Array.prototype.slice.call(root.querySelectorAll(sel)) : []; }
  if (small) {
    var pro = document.getElementById("pro");
    var cmp = pro && pro.querySelector(".cmp-wrap");
    fold(pro, q(pro, ".pro-features > .card:nth-child(n+5)").concat(cmp ? [cmp] : []), cmp);
    ["face", "mors-level"].forEach(function (id) {
      var sec = document.getElementById(id);
      var grid = sec && sec.querySelector(".face-grid");
      if (!grid) return;
      var rest = [], n = grid.nextElementSibling;
      while (n) { rest.push(n); n = n.nextElementSibling; }
      fold(sec, rest, rest[rest.length - 1]);
    });
    var howto = document.getElementById("howto");
    var ol = howto && howto.querySelector(".howto-steps ol");
    fold(howto, ol ? [ol] : [], ol);
    var safety = document.getElementById("safety");
    var sItems = q(safety, ".safety-item:nth-child(n+4)");
    fold(safety, sItems, sItems.length ? sItems[sItems.length - 1].parentNode : null);
    var chl = document.getElementById("changelog");
    var cl = chl && chl.querySelector(".changelog");
    fold(chl, q(chl, ".changelog > li:nth-child(n+3)"), cl);
    function openForHash() {
      var id = location.hash.slice(1);
      if (!id) return;
      var t = document.getElementById(id);
      folds.forEach(function (sec) { if (t && sec !== t && sec.contains(t)) open(sec); });
    }
    window.addEventListener("hashchange", openForHash);
    openForHash();
  }

  // Optional cookieless visit counter (GoatCounter). Off while the code is empty.
  var cfg = window.HEATDIP_CONFIG || {};
  var code = String(cfg.goatcounterCode || "").trim().toLowerCase();
  if (/^[a-z0-9-]+$/.test(code)) {
    var gc = document.createElement("script");
    gc.async = true;
    gc.src = "https://gc.zgo.at/count.js";
    gc.setAttribute("data-goatcounter", "https://" + code + ".goatcounter.com/count");
    document.body.appendChild(gc);
    document.querySelectorAll("[data-counter-text]").forEach(function (p) {
      var span = p.querySelector("[data-privacy-site]");
      if (span) span.textContent = p.getAttribute("data-counter-text");
    });
  }

  // Click events for GoatCounter (only sent when the counter is on).
  var LANG = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase();
  function gcEvent(name, where) {
    if (!window.goatcounter || typeof window.goatcounter.count !== "function") return;
    try { window.goatcounter.count({ path: name, title: location.pathname + (where ? " " + where : ""), event: true }); } catch (e) {}
  }
  function slug(v) {
    return String(v || "").toLowerCase().replace(/\(.*?\)/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "inny";
  }
  function mailEvent(href) {
    var subject = "";
    var m = /[?&]subject=([^&]*)/i.exec(href || "");
    if (m) { try { subject = decodeURIComponent(m[1].replace(/\+/g, " ")); } catch (e) { subject = m[1]; } }
    var n = /notify me:\s*(.+)$/i.exec(subject);
    if (n) return "klik-dajznac-" + slug(n[1]);
    n = /I want\s+(.+)$/i.exec(subject);
    if (n) return "klik-chce-" + slug(n[1]);
    if (/club/i.test(subject)) return "klik-klub-kontakt";
    if (/notify me$/i.test(subject)) return "klik-mail-powiadom";
    return "klik-mail-kontakt";
  }
  function clickEvent(el) {
    if (el.closest(".mail-copy")) return "klik-kopiuj-mail";
    if (el.closest("[data-copy-target]")) return "klik-kopiuj-tekst-klub";
    if (el.closest(".mfold-btn")) return null;
    var tagged = el.closest("[data-gc-event]");
    if (tagged) return tagged.getAttribute("data-gc-event");
    var a = el.closest("a[href]");
    if (!a) return null;
    var href = a.getAttribute("href") || "";
    var guide = !!a.closest(".guide-cta, .guide-page .header-cta");
    if (/apps\.garmin\.com/i.test(href)) {
      if (/b386c269/i.test(href)) return (guide ? "klik-poradnik-garmin-colddip-" : "klik-garmin-colddip-") + LANG;
      if (/fb505708/i.test(href)) return "klik-twarz-mors";
      if (/fe325c7e/i.test(href)) return "klik-twarz-mors-level";
      if (a.closest(".faces-card-goals, #dip-goals")) return "klik-twarz-dip-goals";
      if (a.closest(".faces-card-afterdrop, #afterdrop")) return "klik-twarz-afterdrop";
      return "klik-garmin-inne";
    }
    if (/kzl\.io\/cold-dip-pro/i.test(href)) return "klik-pro";
    if (/kzl\.io\/morslevel/i.test(href)) return "klik-morslevel-odblokuj";
    if (/kzl\.io\/code/i.test(href)) return "klik-kiezelpay-kod";
    if (a.classList.contains("js-zepp-store") || /zepp\.com/i.test(href)) return "klik-zepp-store";
    if (/^mailto:/i.test(href)) {
      if (a.closest("#watch-results")) return "klik-mail-zegarek";
      return mailEvent(href);
    }
    if (a.classList.contains("mail-gmail")) {
      var cl = a.closest(".mail-cluster");
      var orig = cl && cl.querySelector("a[href^='mailto:']");
      return (orig ? mailEvent(orig.getAttribute("href")) : "klik-mail-kontakt") + "-gmail";
    }
    if (/(^|\/)amazfit\.html/i.test(href) && !a.closest(".lang-panel")) return "klik-amazfit";
    if (a.hasAttribute("download")) return "klik-pobierz-grafike";
    return null;
  }
  document.addEventListener("click", function (ev) {
    var name = ev.target && ev.target.closest ? clickEvent(ev.target) : null;
    if (!name || !window.goatcounter || typeof window.goatcounter.count !== "function") return;
    var sec = ev.target.closest("section[id], header, footer, aside");
    gcEvent(name, sec ? (sec.id ? "#" + sec.id : sec.tagName.toLowerCase()) : "");
  }, true);

  // "Notify me" and club forms: one row into the insert-only table, no account needed.
  var UTM_KEY = "colddip-utm";
  (function keepUtm() {
    var q = location.search.replace(/^\?/, "").split("&").filter(function (p) { return /^utm_[a-z]+=/i.test(p); }).join("&");
    try { if (q) sessionStorage.setItem(UTM_KEY, q); } catch (e) {}
  })();
  function utm() {
    try { return sessionStorage.getItem(UTM_KEY) || ""; } catch (e) { return ""; }
  }
  document.querySelectorAll("[data-notify-platform]").forEach(function (a) {
    a.addEventListener("click", function () {
      var v = a.getAttribute("data-notify-platform");
      var r = document.querySelector('.notify-form input[name="platform"][value="' + v + '"]');
      if (r) r.checked = true;
      var sec = document.getElementById("notify");
      if (sec && sec.classList.contains("mfold-on")) sec.classList.remove("mfold-on");
      setTimeout(function () {
        var em = document.querySelector('.notify-form input[name="email"]');
        if (em) { try { em.focus({ preventScroll: true }); } catch (e) { em.focus(); } }
      }, 350);
    });
  });
  document.querySelectorAll("form[data-cd-form]").forEach(function (form) {
    var status = form.querySelector(".nf-status");
    var btn = form.querySelector(".nf-submit");
    var kind = form.getAttribute("data-cd-form");
    function say(msg, ok) {
      status.textContent = msg;
      status.classList.toggle("is-ok", !!ok);
      status.classList.toggle("is-err", !ok);
    }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var cfg = window.HEATDIP_CONFIG || {};
      var email = (form.email.value || "").trim();
      var pick = form.querySelector('input[name="platform"]:checked') || form.querySelector('input[name="platform"][type="hidden"]');
      if (!pick) { say(form.getAttribute("data-msg-pick"), false); return; }
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || email.length > 254) {
        say(form.getAttribute("data-msg-email"), false); form.email.focus(); return;
      }
      var platform = pick.value;
      var label = pick.getAttribute("data-label") || platform;
      var okMsg = (form.getAttribute("data-msg-ok") || "").replace("{p}", label);
      if (form.website && form.website.value) { say(okMsg, true); form.reset(); return; } // bots
      if (!cfg.notifyUrl || !cfg.notifyKey || !window.fetch) { say(form.getAttribute("data-msg-err"), false); return; }
      var body = {
        email: email,
        platform: platform,
        model: form.model && form.model.value.trim() ? form.model.value.trim().slice(0, 120) : null,
        message: form.message && form.message.value.trim() ? form.message.value.trim().slice(0, 2000) : null,
        lang: LANG,
        utm: utm().slice(0, 300) || null,
        page: location.pathname.slice(0, 200)
      };
      btn.disabled = true;
      say(form.getAttribute("data-msg-sending"), true);
      fetch(cfg.notifyUrl, {
        method: "POST",
        headers: { "apikey": cfg.notifyKey, "Content-Type": "application/json", "Prefer": "return=minimal" },
        body: JSON.stringify(body)
      }).then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        say(okMsg, true);
        form.reset();
        gcEvent(kind === "klub" ? "klik-klub-kontakt" : "klik-powiadom-" + platform, kind === "klub" ? "#clubs form" : "#notify form");
      }).catch(function () {
        say(form.getAttribute("data-msg-err"), false);
      }).then(function () { btn.disabled = false; });
    });
  });

  // Phones: Pro, watch faces and changelog are long — show a preview with a button; any link into them opens them.
  (function collapseLongSections() {
    if (!(window.matchMedia && window.matchMedia("(max-width: 599px)").matches)) return;
    var secs = [];
    ["pro", "faces", "changelog"].forEach(function (id) {
      var sec = document.getElementById(id);
      if (!sec || sec.hidden) return;
      var nav = document.querySelector('.nav a[href="#' + id + '"]');
      var label = "";
      if (nav) {
        for (var n = nav.firstChild; n; n = n.nextSibling) if (n.nodeType === 3) label += n.textContent;
        label = label.trim();
      }
      if (!label) { var h = sec.querySelector("h2, .morslevel-kicker"); label = h ? h.textContent.trim() : id; }
      var wrap = document.createElement("div");
      wrap.className = "wrap msec-more";
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "btn btn-ghost msec-btn";
      btn.setAttribute("aria-expanded", "false");
      btn.textContent = label + " ▾";
      wrap.appendChild(btn);
      sec.classList.add("msec-collapsed");
      sec.parentNode.insertBefore(wrap, sec.nextSibling);
      btn.addEventListener("click", function () { openSec(sec); });
      sec._msec = wrap;
      secs.push(sec);
    });
    if (!secs.length) return;
    function openSec(sec) {
      if (!sec.classList.contains("msec-collapsed")) return;
      sec.classList.remove("msec-collapsed");
      if (sec._msec && sec._msec.parentNode) sec._msec.parentNode.removeChild(sec._msec);
    }
    function openFor(id) {
      var t = id && document.getElementById(id);
      if (!t) return;
      secs.forEach(function (sec) { if (sec === t || sec.contains(t)) openSec(sec); });
    }
    document.addEventListener("click", function (ev) {
      var a = ev.target.closest && ev.target.closest('a[href^="#"]');
      if (a) openFor(a.getAttribute("href").slice(1));
    }, true);
    window.addEventListener("hashchange", function () { openFor(location.hash.slice(1)); var t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); });
    if (location.hash) { openFor(location.hash.slice(1)); var t0 = document.getElementById(location.hash.slice(1)); if (t0) { setTimeout(function () { t0.scrollIntoView(); }, 0); window.addEventListener("load", function () { t0.scrollIntoView(); }); } }
  })();

  // Garmin store links in the page language (static HTML already has it; this covers links set from config.js).
  var STORE_LOC = { en: "en-US", pl: "pl-PL", de: "de-DE", cs: "cs-CZ", sk: "sk-SK", fi: "fi-FI", nb: "nb-NO", sv: "sv-SE", es: "es-ES", ru: "ru-RU", uk: "en-US", da: "da-DK", fr: "fr-FR", nl: "nl-NL", hu: "hu-HU", it: "it-IT", lt: "en-US" };
  function localizeStoreLinks() {
    var loc = STORE_LOC[LANG] || "en-US";
    document.querySelectorAll('a[href*="apps.garmin.com/"]').forEach(function (a) {
      var h = a.getAttribute("href") || "";
      var n = h.replace(/apps\.garmin\.com\/(?:[a-z]{2}-[A-Z]{2}\/)?apps\//, "apps.garmin.com/" + loc + "/apps/");
      if (n !== h) a.setAttribute("href", n);
    });
  }
  localizeStoreLinks();
  window.addEventListener("load", localizeStoreLinks);

  // Phones: sticky download / notify bar once the main hero button has scrolled away.
  // Also shown on guide pages, where there is no hero CTA.
  (function mobileCtaBar() {
    if (window.matchMedia && !window.matchMedia("(max-width: 799px)").matches) return;
    var hero = document.querySelector(".hero .cta-row a.btn-xl:not([hidden])")
      || document.querySelector(".hero .cta-row a.btn:not([hidden])");
    var store = hero
      || document.querySelector(".guide-cta .cta-row a.btn:not([hidden])")
      || document.querySelector("a.header-cta:not([hidden])");
    if (!store) return;
    var label = store.querySelector && store.querySelector(".btn-main");
    var bar = document.createElement("aside");
    bar.className = "mobile-cta-bar";
    bar.setAttribute("aria-label", (label ? label.textContent : store.textContent).trim());
    var a = document.createElement("a");
    var href = store.getAttribute("href") || "#notify";
    a.href = href;
    var ext = /^(https?:)?\/\//i.test(href) && href.indexOf(location.host) === -1;
    if (ext) { a.target = "_blank"; a.rel = "noopener"; }
    a.textContent = (label ? label.textContent : store.textContent).trim();
    a.tabIndex = -1;
    bar.appendChild(a);
    document.body.appendChild(bar);
    document.body.classList.add("has-mobile-cta");
    function setBar(on) {
      bar.classList.toggle("is-on", on);
      a.tabIndex = on ? 0 : -1;
      bar.setAttribute("aria-hidden", on ? "false" : "true");
    }
    if (hero && "IntersectionObserver" in window) {
      var heroSeen = true;
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { heroSeen = e.isIntersecting || e.boundingClientRect.top > 0; });
        setBar(!heroSeen);
      }, { threshold: 0 });
      io.observe(hero);
    } else {
      // Guides and other inner pages: keep the bar visible so the store / notify CTA stays in reach.
      setBar(true);
    }
  })();

  // Mobile hamburger: wrap nav + header CTAs in a drawer, add a 44px toggle.
  (function mobileNav() {
    var header = document.querySelector(".header");
    var nav = header && header.querySelector(".nav");
    if (!header || !nav) return;
    var wrap = header.querySelector(".wrap") || header;
    var ctas = Array.prototype.slice.call(header.querySelectorAll(".header-cta"));
    var langBox = header.querySelector("details.lang");
    var drawer = document.createElement("div");
    drawer.className = "nav-drawer";
    drawer.id = "nav-drawer";

    var MENU = { en: "Menu", pl: "Menu", de: "Menü", cs: "Menu", sk: "Menu", fi: "Valikko", nb: "Meny", sv: "Meny", es: "Menú", ru: "Меню", uk: "Меню", da: "Menu", fr: "Menu", nl: "Menu", hu: "Menü", it: "Menu", lt: "Meniu" };
    var CLOSE = { en: "Close menu", pl: "Zamknij menu", de: "Menü schließen", cs: "Zavřít menu", sk: "Zavrieť menu", fi: "Sulje valikko", nb: "Lukk meny", sv: "Stäng menyn", es: "Cerrar menú", ru: "Закрыть меню", uk: "Закрити меню", da: "Luk menu", fr: "Fermer le menu", nl: "Menu sluiten", hu: "Menü bezárása", it: "Chiudi menu", lt: "Uždaryti meniu" };
    var lang = LANG || "en";
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "nav-toggle";
    btn.setAttribute("aria-controls", "nav-drawer");
    btn.setAttribute("aria-expanded", "false");
    btn.setAttribute("aria-label", MENU[lang] || "Menu");
    var ICON_OPEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
    var ICON_CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
    btn.innerHTML = ICON_OPEN;
    wrap.appendChild(btn);

    var backdrop = document.createElement("button");
    backdrop.type = "button";
    backdrop.className = "nav-backdrop";
    backdrop.setAttribute("aria-label", CLOSE[lang] || "Close menu");
    backdrop.setAttribute("hidden", "");
    document.body.appendChild(backdrop);

    var lastFocus = null;
    var mq = window.matchMedia ? window.matchMedia("(max-width: 799px)") : { matches: true, addListener: function () {} };
    function placeNav() {
      if (mq.matches) {
        if (drawer.parentNode !== document.body) document.body.appendChild(drawer);
        if (nav.parentNode !== drawer) drawer.appendChild(nav);
        ctas.forEach(function (cta) { if (cta.parentNode !== drawer) drawer.appendChild(cta); });
      } else {
        setOpen(false);
        if (langBox) {
          wrap.insertBefore(nav, langBox);
          ctas.forEach(function (cta) { wrap.insertBefore(cta, langBox); });
        } else {
          wrap.insertBefore(nav, btn);
          ctas.forEach(function (cta) { wrap.insertBefore(cta, btn); });
        }
        if (drawer.parentNode) drawer.parentNode.removeChild(drawer);
      }
    }
    function isOpen() { return document.body.classList.contains("is-nav-open"); }
    function setOpen(on) {
      document.body.classList.toggle("is-nav-open", on);
      btn.setAttribute("aria-expanded", on ? "true" : "false");
      btn.setAttribute("aria-label", on ? (CLOSE[lang] || "Close menu") : (MENU[lang] || "Menu"));
      btn.innerHTML = on ? ICON_CLOSE : ICON_OPEN;
      backdrop.classList.toggle("is-on", on);
      if (on) backdrop.removeAttribute("hidden");
      else backdrop.setAttribute("hidden", "");
      if (on) {
        lastFocus = document.activeElement;
        document.querySelectorAll("details.lang[open]").forEach(function (el) { el.open = false; });
        var first = drawer.querySelector("a, button");
        if (first) first.focus();
      } else if (lastFocus && typeof lastFocus.focus === "function") {
        lastFocus.focus();
      }
    }
    placeNav();
    if (mq.addEventListener) mq.addEventListener("change", placeNav);
    else if (mq.addListener) mq.addListener(placeNav);
    btn.addEventListener("click", function () { setOpen(!isOpen()); });
    backdrop.addEventListener("click", function () { setOpen(false); });
    drawer.addEventListener("click", function (ev) {
      var a = ev.target.closest && ev.target.closest("a");
      if (a) setOpen(false);
    });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && isOpen()) { setOpen(false); btn.focus(); }
    });
  })();

})();

