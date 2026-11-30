(function () {
  var panel = document.querySelector("[data-vaf-privacy]");
  if (!panel) return;
  var sw = panel.querySelector("[data-vaf-privacy-switch]");
  var state = sw.querySelector(".vaf-privacy__state");
  var status = panel.querySelector("[data-vaf-privacy-status]");
  var gpc = !!navigator.globalPrivacyControl;
  function stored() {
    var v = null;
    try { v = localStorage.getItem("vafPrivacy"); } catch (e) {}
    if (!v && /(?:^|; )vaf_privacy=off/.test(document.cookie)) v = "off";
    return v;
  }
  function save(v) {
    try { localStorage.setItem("vafPrivacy", v); } catch (e) {}
    document.cookie = "vaf_privacy=" + v + "; max-age=31536000; path=/; SameSite=Lax";
    // HubSpot's documented do-not-track cookie: while it is "yes", its tracking code sends nothing
    document.cookie = v === "off" ? "__hs_do_not_track=yes; max-age=31536000; path=/; SameSite=Lax" : "__hs_do_not_track=; max-age=0; path=/; SameSite=Lax";
  }
  function show(on) {
    sw.setAttribute("aria-checked", on ? "true" : "false");
    state.textContent = on ? panel.getAttribute("data-on") : panel.getAttribute("data-off");
  }
  var on = !(stored() === "off" || gpc);
  show(on);
  if (gpc) { sw.disabled = true; status.textContent = panel.getAttribute("data-gpc"); }
  sw.addEventListener("click", function () {
    if (gpc) return;
    on = !on;
    save(on ? "on" : "off");
    show(on);
    status.textContent = on ? panel.getAttribute("data-saved-on") : panel.getAttribute("data-saved-off");
  });
})();
