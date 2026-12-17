/* Kleine Helfer für alle Seiten. Speichert nichts, sendet nichts. */
(function () {
  var root = document.documentElement;

  /* Höhe des Kopfs, damit klebende Listen-Leisten darunter stehen bleiben */
  var head = document.querySelector("header.top");
  if (head) {
    var setHdr = function () { root.style.setProperty("--hdr", head.offsetHeight + "px"); };
    setHdr();
    addEventListener("resize", setHdr);
  }

  /* Zähler seit data-start, läuft jede Sekunde (Startseite) */
  var since = document.getElementById("since");
  if (since) {
    var t0 = Date.parse(since.getAttribute("data-start"));
    var pad = function (n) { return String(n).padStart(2, "0"); };
    var tick = function () {
      var s = Math.max(0, Math.floor((Date.now() - t0) / 1000));
      since.textContent = Math.floor(s / 86400) + "d " + pad(Math.floor(s % 86400 / 3600)) + ":" + pad(Math.floor(s % 3600 / 60)) + ":" + pad(s % 60);
    };
    if (!isNaN(t0)) { tick(); setInterval(tick, 1000); }
  }
  // eingeklappte Playlist öffnen, wenn ein Link auf einen Titel darin zeigt (ohne Speicher)
  var openTarget = function () { var t = location.hash.length > 1 && document.getElementById(location.hash.slice(1)); var d = t && t.closest("details");
    if (d && !d.open) { d.open = true; t.scrollIntoView(); } };
  openTarget(); addEventListener("hashchange", openTarget);

  /* 3D-Modell (Projekt-Unterseiten): Viewer und Modell laden erst nach Klick, beides vom eigenen Server */
  var me = document.currentScript && document.currentScript.src;
  var lib = null;
  var loadLib = function () {
    lib = lib || new Promise(function (ok, fail) {
      var s = document.createElement("script");
      s.src = new URL("vendor/three-viewer.min.js", me).href;
      s.onload = ok; s.onerror = function () { lib = null; fail(); };
      document.head.appendChild(s);
    });
    return lib;
  };
  var hasGL = function () {
    try { var c = document.createElement("canvas"); return !!(c.getContext("webgl2") || c.getContext("webgl")); } catch (e) { return false; }
  };
  Array.prototype.forEach.call(document.querySelectorAll(".m3d .stage[data-model]"), function (st) {
    var btn = st.querySelector(".m3d-go"), msg = st.querySelector(".m3d-msg");
    if (!btn || !me) return;
    btn.addEventListener("click", function () {
      if (!hasGL()) { msg.textContent = st.getAttribute("data-nogl"); return; }
      btn.disabled = true; msg.textContent = st.getAttribute("data-loading");
      loadLib().then(function () {
        return window.oh3d(st, st.getAttribute("data-model"), { label: st.getAttribute("data-label") });
      }).then(function () {
        st.classList.add("on"); msg.textContent = "";
      }, function () {
        btn.disabled = false; msg.textContent = st.getAttribute("data-error");
      });
    });
  });
})();
