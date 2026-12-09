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
})();
