/* The 2027 look (Jaxon, 2026-12-27: "this will be the site going forward, dont show this till jan 4th").
   In the head of every restyled page, straight before </head>, so its styles come last and nothing flashes.
   Before 4 January 2027 (the visitor's own clock) it does nothing and downloads nothing.
   ?look=new shows it early, ?look=welcome with the first-week "welcome back", and ?look=old turns it off, for that tab only.
   Once the old look is no longer wanted: make the styles permanent and delete this switch. */
(function () {
  var START = new Date(2027, 0, 4), root = document.documentElement, me = document.currentScript, v = null;
  try { v = new URLSearchParams(location.search).get("look"); if (v) sessionStorage.setItem("look", v); else v = sessionStorage.getItem("look"); } catch (e) {}
  if (v === "old" || (v !== "new" && v !== "welcome" && new Date() < START)) return;
  root.setAttribute("data-look", "n");
  // the first seven days of a term (dates from semesters.js), home page only
  var now = new Date(), S = window.Semesters, week = me.dataset.css === "home" && (v === "welcome" || (v !== "new" && !!S && ["spring-2027", "summer-2-2027"].some(function (id) {
    var s = S.byId(id), a = s && !s.estimated && S.startOf(s); return a && now >= a && now < new Date(a.getFullYear(), a.getMonth(), a.getDate() + 7);
  })));
  if (week) root.setAttribute("data-welcome", "");
  var css = me.dataset.css, dir = me.getAttribute("src").replace(/look\.js.*$/, "");   // "study" (quizzes, guides, cram sheets, charts) stands alone
  document.write((css === "study" ? [css] : [css, "timeless"]).map(function (n) { return '<link rel="stylesheet" href="' + dir + n + '.css">'; }).join(""));
  addEventListener("DOMContentLoaded", function () {
    if (!week && !document.querySelector("[data-prop]")) return;
    var s = document.createElement("script"); s.src = week ? "look/welcome.js" : "look/props.js"; document.body.appendChild(s);
  });
})();
