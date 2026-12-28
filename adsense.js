/* Wayaroo website AdSense loader with WebView guard, IntersectionObserver lazy viewability, and zero-cookie Europe (EEA/UK/CH) consent bar. */
(function () {
  var ADS_RUNTIME_ON = false;
  if (!ADS_RUNTIME_ON) return;
  var CLIENT = "ca-pub-6318067996201537";
  var SLOT = "1115457180";
  var KEY = "wy_eu_ads";
  var ua = navigator.userAgent || "";
  if (
    (window.Capacitor && typeof window.Capacitor.isNativePlatform === "function" && window.Capacitor.isNativePlatform()) ||
    /; wv\)|\bWayarooApp\b/i.test(ua)
  ) {
    return;
  }

  var tz = "";
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
  var inEurope =
    /^(Europe|Arctic)\//.test(tz) ||
    /^(Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe)|Africa\/Ceuta|Asia\/(Nicosia|Famagusta)|America\/(Cayenne|Guadeloupe|Martinique|Marigot|St_Barthelemy)|Indian\/(Reunion|Mayotte))$/.test(tz);

  var loaded = false;
  var preconnected = false;
  function ensureAdSenseScript() {
    if (!preconnected && document.head) {
      preconnected = true;
      var pc = document.createElement("link");
      pc.rel = "preconnect";
      pc.href = "https://pagead2.googlesyndication.com";
      pc.crossOrigin = "anonymous";
      document.head.appendChild(pc);
    }
    if (!loaded && document.head) {
      loaded = true;
      var s = document.createElement("script");
      s.async = true;
      s.crossOrigin = "anonymous";
      s.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + CLIENT;
      document.head.appendChild(s);
    }
  }

  function watchFill(el) {
    if (!el || typeof window.MutationObserver !== "function") return;
    var host = el.closest ? el.closest(".adslot") : el.parentElement;
    var sync = function () {
      var st = el.getAttribute("data-ad-status");
      if (st === "filled") {
        if (host) {
          host.hidden = false;
          host.classList.add("is-filled");
        }
      } else if (st === "unfilled") {
        if (host) {
          host.classList.remove("is-filled");
          host.hidden = true;
        }
      }
    };
    var mo = new window.MutationObserver(sync);
    mo.observe(el, { attributes: true, attributeFilter: ["data-ad-status"] });
    sync();
  }

  function pushOne(el, retried) {
    if (!el || el.dataset.wyInit || el.getAttribute("data-adsbygoogle-status")) return;
    if (SLOT && !el.getAttribute("data-ad-slot")) el.setAttribute("data-ad-slot", SLOT);
    var host = el.closest ? el.closest(".adslot") : el.parentElement;
    var w = el.offsetWidth || (host && host.offsetWidth) || 0;
    if (w < 120 && !retried) {
      var retry = window.requestAnimationFrame || function (fn) { setTimeout(fn, 32); };
      retry(function () { pushOne(el, true); });
      return;
    }
    if (w < 120) return;
    el.dataset.wyInit = "1";
    watchFill(el);
    ensureAdSenseScript();
    try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
  }

  function pushSlots() {
    var slots = document.querySelectorAll("ins.adsbygoogle");
    if (!slots.length) return;
    var vh = window.innerHeight || 900;
    var hasIO = typeof window.IntersectionObserver === "function";
    var io = hasIO
      ? new window.IntersectionObserver(
          function (entries) {
            for (var j = 0; j < entries.length; j++) {
              if (entries[j].isIntersecting) {
                var target = entries[j].target;
                io.unobserve(target);
                var ins = target.tagName === "INS" ? target : target.querySelector("ins.adsbygoogle");
                if (ins) pushOne(ins, false);
              }
            }
          },
          { rootMargin: "600px 0px" }
        )
      : null;
    for (var i = 0; i < slots.length; i++) {
      var el = slots[i];
      if (el.dataset.wyInit || el.getAttribute("data-adsbygoogle-status")) continue;
      if (SLOT && !el.getAttribute("data-ad-slot")) el.setAttribute("data-ad-slot", SLOT);
      var host = (el.closest && el.closest(".adslot")) || el;
      var rect = typeof host.getBoundingClientRect === "function" ? host.getBoundingClientRect() : null;
      if (!io || !rect || rect.top <= vh + 600) {
        pushOne(el, false);
      } else {
        io.observe(host);
      }
    }
  }

  function isEditorialEligible() {
    if (/\/(about|what-is-wayaroo|cities|guides|privacy|terms|support|credits|404|get)(\.html)?$/i.test(location.pathname || "")) return false;
    var rob = document.querySelector('meta[name="robots"]');
    if (rob && /noindex/i.test(rob.getAttribute("content") || "")) return false;
    if (document.body) {
      var clone = document.body.cloneNode(true);
      var drop = clone.querySelectorAll("script,style,nav,footer,aside.adslot");
      for (var d = 0; d < drop.length; d++) drop[d].remove();
      var text = (clone.textContent || "").replace(/\s+/g, " ").trim();
      var words = text ? text.split(" ").length : 0;
      if (words < 650) return false;
    }
    return true;
  }

  function loadAds() {
    if (!isEditorialEligible()) return;
    document.documentElement.classList.add("ads-on");
    ensureAdSenseScript();
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", pushSlots, { once: true });
    } else {
      pushSlots();
    }
  }

  function getChoice() {
    try { return localStorage.getItem(KEY) || ""; } catch (e) { return ""; }
  }
  function setChoice(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
  }

  if (!inEurope) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", loadAds, { once: true });
    } else {
      loadAds();
    }
    return;
  }

  function showBar() {
    var old = document.getElementById("wy-eu-consent");
    if (old) old.remove();
    var bar = document.createElement("aside");
    bar.id = "wy-eu-consent";
    bar.className = "eu-consent";
    bar.setAttribute("role", "dialog");
    bar.setAttribute("aria-label", "Cookie and ad choice");

    var p = document.createElement("p");
    p.appendChild(document.createTextNode("Wayaroo is free. With your permission, Google shows ads and uses cookies on wayaroo.com. "));
    var a = document.createElement("a");
    a.href = "https://wayaroo.com/privacy.html";
    a.textContent = "Privacy policy";
    p.appendChild(a);

    var actions = document.createElement("div");
    actions.className = "eu-actions";

    var allow = document.createElement("button");
    allow.type = "button";
    allow.className = "eu-btn primary";
    allow.textContent = "Allow Google ads";
    allow.addEventListener("click", function () {
      setChoice("allow");
      bar.remove();
      loadAds();
    });

    var deny = document.createElement("button");
    deny.type = "button";
    deny.className = "eu-btn";
    deny.textContent = "No ads";
    deny.addEventListener("click", function () {
      var wasLoaded = loaded;
      setChoice("deny");
      bar.remove();
      document.documentElement.classList.remove("ads-on");
      if (wasLoaded) location.reload();
    });

    actions.appendChild(allow);
    actions.appendChild(deny);
    bar.appendChild(p);
    bar.appendChild(actions);
    document.body.appendChild(bar);
  }

  function addFooterLink() {
    var foot = document.querySelector("footer");
    if (!foot || foot.querySelector(".wy-ad-choice")) return;
    var p = foot.querySelector("p:nth-of-type(2)") || foot.querySelector("p");
    if (!p) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "footlink wy-ad-choice";
    btn.textContent = "Ad & cookie choice";
    btn.addEventListener("click", showBar);
    p.appendChild(btn);
  }

  function initEurope() {
    addFooterLink();
    var choice = getChoice();
    if (choice === "allow") {
      loadAds();
    } else if (!choice) {
      showBar();
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initEurope, { once: true });
  } else {
    initEurope();
  }
})();
