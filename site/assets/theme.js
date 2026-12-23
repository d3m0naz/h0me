/* Darstellung umschalten: auto → hell → dunkel.
   Speichert nichts im Browser. Die Wahl steht nur als ?theme=… in der Adresse
   und wird an die Links innerhalb dieser Website weitergegeben.
   Läuft im <head>, damit die Seite gleich in der richtigen Farbe erscheint. */
(function () {
  var MODES = ["auto", "light", "dark"];
  var DE = /^de\b/i.test(document.documentElement.lang || "");
  var NAME = DE
    ? { auto: "auto (wie das System)", light: "hell", dark: "dunkel" }
    : { auto: "auto (like the system)", light: "light", dark: "dark" };
  var LABEL = DE ? ["Darstellung: ", ", weiter mit "] : ["Display: ", ", next: "];
  var ICON = {
    auto: '<circle cx="8" cy="8" r="6"/><path d="M8 2a6 6 0 0 1 0 12z" fill="currentColor" stroke="none"/>',
    light: '<circle cx="8" cy="8" r="2.8"/><path d="M8 1v2M8 13v2M1 8h2M13 8h2M3 3l1.4 1.4M11.6 11.6L13 13M3 13l1.4-1.4M11.6 4.4L13 3"/>',
    dark: '<path d="M13.5 10A6 6 0 0 1 6 2.5 6 6 0 1 0 13.5 10z"/>'
  };
  var root = document.documentElement;
  var mode = new URLSearchParams(location.search).get("theme");
  if (MODES.indexOf(mode) < 0) mode = "auto";

  function apply() {
    if (mode === "auto") root.removeAttribute("data-theme");
    else root.setAttribute("data-theme", mode);
  }
  apply();

  function withMode(href) {
    var u = new URL(href, location.href);
    if (u.protocol !== location.protocol || u.host !== location.host) return null;
    if (mode === "auto") u.searchParams.delete("theme");
    else u.searchParams.set("theme", mode);
    return u.href;
  }

  function relink() {
    var links = document.querySelectorAll("a[href]");
    for (var i = 0; i < links.length; i++) {
      var a = links[i], h = a.getAttribute("href");
      if (!h || h.charAt(0) === "#" || a.hasAttribute("download") || /^(mailto|tel|javascript):/i.test(h)) continue;
      var n = withMode(a.href);
      if (n) a.href = n;
    }
    var here = withMode(location.href);
    if (here && here !== location.href) try { history.replaceState(null, "", here); } catch (e) {}
  }

  function init() {
    var host = document.querySelector("header.vlb > div") || document.querySelector("header.top .wrap");
    if (!host) return;
    var b = document.createElement("button");
    b.type = "button";
    b.className = "tgl";
    function show() {
      var next = MODES[(MODES.indexOf(mode) + 1) % MODES.length];
      b.innerHTML = '<svg viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true">' + ICON[mode] + "</svg>";
      b.title = LABEL[0] + NAME[mode] + LABEL[1] + NAME[next];
      b.setAttribute("aria-label", b.title);
    }
    b.addEventListener("click", function () {
      mode = MODES[(MODES.indexOf(mode) + 1) % MODES.length];
      apply();
      show();
      relink();
    });
    show();
    host.appendChild(b);
    relink();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();

/* Winterdeko für die Marke oben links: Schnee auf den Buchstaben, ein paar Flocken.
   Endet von selbst nach dem 26.12.2026, 23:59:59 Uhr (MEZ), auch auf offenen Seiten.
   Danach kann dieser Block weg. Steht hier, weil die Dokus nur theme.js laden. */
(function () {
  var END = Date.parse("2026-12-27T00:00:00+01:00");
  if (Date.now() >= END) return;
  var CSS =
    ".winter{--snow:#fff;position:relative;display:inline-block}" +
    "@media (prefers-color-scheme:light){:root:not([data-theme=dark]) .winter{--snow:#8dbbe0}}" +
    ":root[data-theme=light] .winter{--snow:#8dbbe0}" +
    ".winter .snow{position:absolute;left:0;top:-6px;background:var(--snow);pointer-events:none}" +
    ".winter .flakes{position:absolute;inset:-10px -8px -8px;overflow:hidden;pointer-events:none}" +
    ".winter .flakes i{position:absolute;top:0;width:3px;height:3px;border-radius:50%;background:var(--snow);opacity:.75;animation:winter-fall 7s linear infinite}" +
    "@keyframes winter-fall{from{transform:translate(0,-4px)}50%{transform:translate(5px,20px)}to{transform:translate(-2px,46px)}}" +
    "@media (prefers-reduced-motion:reduce){.winter .flakes i{animation-play-state:paused}}";

  /* Oberkante der Buchstaben ausmessen und nur dort Schnee auflegen. Das Ergebnis ist eine
     Maske, die Farbe kommt aus dem CSS und folgt so dem Hell/Dunkel-Knopf. */
  function snowCap(brand) {
    var S = 4, PAD = 6, text = brand.textContent;
    var probe = document.createElement("span");
    probe.style.cssText = "display:inline-block;width:0;height:0";
    brand.appendChild(probe);
    var r = brand.getBoundingClientRect(), base = probe.getBoundingClientRect().bottom - r.top + PAD;
    probe.remove();
    var c = document.createElement("canvas"), g = c.getContext("2d", { willReadFrequently: true });
    var w = c.width = Math.ceil(r.width * S), h = c.height = Math.ceil((r.height + PAD) * S);
    if (!g || !w) return null;
    var cs = getComputedStyle(brand);
    g.scale(S, S);
    g.font = cs.fontWeight + " " + cs.fontSize + " " + cs.fontFamily;
    g.fillText(text, 0, base);
    var px = g.getImageData(0, 0, w, h).data, top = [], x, y;
    for (x = 0; x < w; x++) {
      for (y = 0; y < h && px[(y * w + x) * 4 + 3] < 128; y++);
      top.push(y);
    }
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.clearRect(0, 0, w, h);
    for (x = 0; x < w; x++) {
      /* nur auf flachen Stellen bleibt Schnee liegen, nicht an Kanten oder unten an den Füßen */
      if (top[x] > (base - parseFloat(cs.fontSize) * .35) * S || Math.abs(top[x] - (top[x - 2] || 0)) > 3 && Math.abs(top[x] - (top[x + 2] || 0)) > 3) continue;
      g.beginPath();
      g.arc(x, top[x] - S * .5, S * (.85 + .25 * Math.sin(x / 9)), 0, 7);
      g.fill();
    }
    var el = document.createElement("span"), url = "url(" + c.toDataURL() + ") 0 0/100% 100% no-repeat";
    el.className = "snow";
    el.setAttribute("aria-hidden", "true");
    el.style.width = w / S + "px";
    el.style.height = h / S + "px";
    el.style.webkitMask = url;
    el.style.mask = url;
    return el;
  }

  function init() {
    var brand = document.querySelector("header.top .brand, header.vlb > div > a");
    if (!brand) return;
    var style = document.createElement("style");
    style.textContent = CSS;
    document.head.appendChild(style);
    var box = document.createElement("span");
    box.className = "flakes";
    box.setAttribute("aria-hidden", "true");
    /* [links in %, Start in s, Dauer in s] */
    [[3, 1, 7], [17, 4.6, 8], [31, 2.4, 6.5], [46, 6, 9], [60, .6, 7.5], [74, 3.6, 8.5], [87, 5.4, 7], [96, 2, 9]].forEach(function (f) {
      var i = document.createElement("i");
      i.style.left = f[0] + "%";
      i.style.animationDelay = -f[1] + "s";
      i.style.animationDuration = f[2] + "s";
      box.appendChild(i);
    });
    brand.classList.add("winter");
    var cap = snowCap(brand);
    if (cap) brand.appendChild(cap);
    brand.appendChild(box);
    /* sekündlich prüfen statt ein langer Timer: stimmt auch nach dem Ruhezustand */
    var timer = setInterval(function () {
      if (Date.now() < END) return;
      clearInterval(timer);
      brand.classList.remove("winter");
      box.remove();
      if (cap) cap.remove();
      style.remove();
    }, 1000);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
