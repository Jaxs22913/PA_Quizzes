/* The exams still to come, on the homepage and the Guides page.

   Exam dates and the lectures each exam covers are known long before any lecture is posted, and an empty tab
   reads as broken. So every class lists its upcoming exams from calendar-data.js, each one opening to the
   lectures it covers.

   It steps aside exam by exam (2026-12-27; it used to be class by class): an exam that has a real .exam-section
   on the homepage, or a real .guide-subgroup on the Guides page, is left out here, and so is one already sat.
   Nothing to remember to delete later. */
(function () {
  "use strict";

  var cal = window.CalendarData;
  if (!cal) return;

  /* The calendar prefixes every entry with its own course name ("CMS I -
     EXAM #2- Ophthalmology Block Exam"), which is redundant once the row is
     already inside that course's tab. Strip the prefix and tidy the spacing
     the school's typing leaves behind. */
  function shorten(title) {
    var t = title
      .replace(/^(CMS|PDM|PMD|Pharm|Clin(?:ical)?\s*Path(?:ophysiology)?|PD)\s*I{1,3}\b\s*[-–—:]?\s*/i, "")
      .replace(/^Microbiology\s*[-–—:]?\s*/i, "")
      .replace(/^Interpretation of Med(?:ical)?\s*Lit(?:erature)?\s*[-–—:]?\s*/i, "");
    /* Lecture ranges first: "(10-14)" -> "(10–14)". This has to run BEFORE the
       separator rule below, which would otherwise turn the range into
       "(10 — 14)" and leave nothing for this to match. The separator rule then
       deliberately lists only hyphen and em-dash, so it cannot undo the
       en-dash just inserted here. */
    t = t.replace(/(\d)\s*[-–]\s*(\d)/g, "$1–$2");
    // "EXAM #2- Ophthalmology" -> "Exam #2 — Ophthalmology"; "Acid-Base" and "OB-GYN" keep their hyphen
    t = t.replace(/\s*—\s*|\s+-\s*|-\s+|(#\d+)-/g, "$1 — ").replace(/#\s+/g, "#").replace(/\s{2,}/g, " ");
    t = t.replace(/\bEXAM\b/g, "Exam").replace(/\bRETEST\b/g, "Retest")
         .replace(/\bCOURSE REMEDIATION EXAM\b/gi, "Course Remediation Exam");
    return t.trim().replace(/^—\s*/, "");
  }

  function ymd(d) {
    return d.getFullYear() + "-" +
      String(d.getMonth() + 1).padStart(2, "0") + "-" +
      String(d.getDate()).padStart(2, "0");
  }

  function shortDate(iso) {
    var p = iso.split("-");
    var d = new Date(+p[0], +p[1] - 1, +p[2]);
    return d.toLocaleDateString("en-US", { weekday: "short", month: "short", day: "numeric" });
  }

  var today = ymd(new Date());

  // "Exam 1" or "GI OSCE", what it is on, and the lecture range, from "CMS II - EXAM #1 - GI (Lectures 1-7)"
  function describe(e) {
    var t = shorten(e.t), m = /^Exam\s*#(\d+)\s*(?:—\s*)?([^(]*)(?:\((.*)\))?/i.exec(t);
    if (!m) return { key: t.toLowerCase().replace(/[^a-z0-9]+/g, "-"), name: t, topic: "", covers: "" };
    var covers = (m[3] || "").replace(/Lectures (\d+)$/, "Lecture $1").replace(/\bLab (\d+–)/, "Labs $1");
    return { key: m[1], num: +m[1], name: "Exam " + m[1], topic: m[2].trim(), covers: covers };
  }
  function inRange(n, text, word) {
    var m = new RegExp(word + "s? (\\d+)(?:–(\\d+))?").exec(text);
    return !!m && n >= +m[1] && n <= +(m[2] || m[1]);
  }
  // The lectures (and labs) an exam covers, once each, in number order
  function covered(cls, d) {
    var seen = {};
    return cal.all.filter(function (e) {
      if (e.c !== cls || (e.k !== "lecture" && e.k !== "lab")) return false;
      var n = /#(\d+)/.exec(e.t), k = e.k + (n && n[1]);
      if (!n || seen[k] || !inRange(+n[1], d.covers, e.k === "lab" ? "Lab" : "Lecture")) return false;
      seen[k] = 1; return true;
    }).map(function (e) {
      var n = +/#(\d+)/.exec(e.t)[1];
      // the topic only: lecturer names on the calendar have been wrong before, and many still say TBD
      var topic = shorten(e.t).replace(/^(LECTURE|LAB)( GROUP)?\s*(#\d+)?\s*—?\s*/i, "").replace(/^#\d+\s*—\s*/, "").replace(/\s*—?\s*#\d+.*$/, "").replace(/\s*—\s*TBD.*$/, "");
      return { n: n, lab: e.k === "lab", topic: topic, d: e.d };
    }).sort(function (a, b) { return a.lab - b.lab || a.n - b.n; });
  }
  function el(tag, cls, text) { var x = document.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; }
  function toCome(cls) { return cal.all.filter(function (e) { return e.c === cls && e.k === "exam" && e.d >= today; }); }

  /* ----- Arcade (arcade.html renders its own rows): what an exam covers, and its date while it is still ahead ----- */
  window.examInfo = function (cls, n) {
    for (var i = 0; i < cal.all.length; i++) {
      var e = cal.all[i], d = e.c === cls && e.k === "exam" ? describe(e) : null;
      if (d && d.num === +n) return { topic: d.topic, covers: d.covers, date: e.d >= today ? shortDate(e.d) : "" };
    }
    return null;
  };

  /* ----- homepage: one closed section per exam ----- */
  document.querySelectorAll(".tab-panel[data-class]").forEach(function (panel) {
    var cls = panel.dataset.class, built = {};
    panel.querySelectorAll(".exam-section > summary").forEach(function (s) {
      var m = /Exam\s*(\d+)/i.exec(s.textContent); if (m) built[m[1]] = s;
    });
    toCome(cls).forEach(function (e) {
      var d = describe(e);
      if (built[d.key]) { built[d.key].appendChild(el("span", "ep-date", shortDate(e.d))); return; }   // real content: keep the date
      var sec = el("details", "exam-section exam-planned"), sum = el("summary"), name = el("span");
      name.textContent = d.name + (d.topic ? " — " + d.topic : "") + (d.covers ? " (" + d.covers + ")" : "");
      sum.appendChild(name); sum.appendChild(el("span", "ep-date", shortDate(e.d))); sec.appendChild(sum);
      var box = el("div", "exam-content"), list = covered(cls, d);
      box.appendChild(el("p", "cs-lead", d.num ? "Nothing to open yet. These are the lectures on this exam. Its study guide and quizzes go here once they are posted." : "Nothing to open yet. Practice stations and run-sheets go here."));
      if (list.length) {
        var ol = el("ol", "cs-list");
        list.forEach(function (l) {
          var li = el("li", "cs-row"); li.appendChild(el("span", "cs-date", shortDate(l.d)));
          li.appendChild(el("span", "cs-title", (l.lab ? "Lab " : "") + l.n + ". " + l.topic)); ol.appendChild(li);
        });
        box.appendChild(ol);
      }
      sec.appendChild(box); panel.appendChild(sec);
    });
  });

  /* ----- Guides page: one card per exam, until that exam has real guides ----- */
  document.querySelectorAll(".guide-group[data-class]").forEach(function (group) {
    var cls = group.dataset.class, reg = window.Semesters, sem = reg && reg.ofClass ? reg.ofClass(cls) : null, grid = null;
    toCome(cls).forEach(function (e) {
      var d = describe(e);
      if (group.querySelector('.guide-subgroup[data-exam="' + d.key + '"]')) return;
      if (!grid) { var sg = el("div", "guide-subgroup"); sg.appendChild(el("p", "guide-subgroup-title", "Coming up")); grid = el("div", "guide-grid"); sg.appendChild(grid); group.appendChild(sg); }
      var c = el("div", "guide-card planned"); if (sem) c.setAttribute("data-semester", sem.id || sem);
      c.appendChild(el("span", "planned-badge", shortDate(e.d)));
      c.appendChild(el("p", "guide-card-title", d.name + (d.topic ? " — " + d.topic : "")));
      c.appendChild(el("p", "guide-card-desc", d.num ? (d.covers ? d.covers + ". " : "") + "The study guide, cram sheet and charts go here." : "The run-sheet and charts go here."));
      grid.appendChild(c);
    });
  });
})();
