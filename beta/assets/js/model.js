/* 3D-Modell: Anzeigeprogramm und Modell laden erst nach einem Klick, beides vom eigenen Server.
   Ohne JavaScript bleiben Standbild und Download. */
document.querySelectorAll(".stage[data-model]").forEach(function (st) {
  var btn = st.querySelector("button"), msg = st.querySelector("[role=status]"), d = st.dataset;
  btn.hidden = false;
  btn.addEventListener("click", function () {
    var c = document.createElement("canvas");
    if (!c.getContext("webgl2") && !c.getContext("webgl")) { msg.textContent = d.nogl; return; }
    btn.disabled = true;
    msg.textContent = d.loading;
    new Promise(function (ok, fail) {
      if (window.oh3d) return ok();
      var s = document.createElement("script");
      s.src = d.lib; s.onload = ok; s.onerror = fail;
      document.head.appendChild(s);
    }).then(function () {
      return window.oh3d(st, d.model, { label: d.label });
    }).then(function () {
      st.classList.add("on");
      msg.textContent = "";
    }, function () {
      btn.disabled = false;
      msg.textContent = d.error;
    });
  });
});
