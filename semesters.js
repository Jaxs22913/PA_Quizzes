/* Semester registry — the single source of truth for which class belongs to
   which term.

   The class list used to be restated in four places (index.html's tabs,
   guides.html's cards, arcade.js's DEMO_CLASSES, and the group-quizzes
   manifest). Semester lives here instead, and each of those reads it, so a new
   term is one edit rather than four that can drift apart.

   Adding a semester:
     1. Add an entry below, in chronological order.
     2. In index.html, add a matching <div class="semester" data-semester="ID">
        block with its own header, progress bar and tab strip.
     3. That's it — the switcher, the progress bar, search scoping, the guides
        page, Arcade's class tabs and the Group Study picker all follow.

   A term with an empty `classes` list is never the one a page opens on (see
   home() below): until its courses are listed here, visitors keep landing on the
   last term that has something in it. Once a term's classes ARE listed, one more
   manual step: move its block to the top
   of #semester-card in index.html and give `hidden` back to the term that just
   ended. Everything is toggled by home.js, but only after it runs, so whichever
   block is unhidden in the markup is what paints first — leave a finished term
   there and it flashes its heading and tabs on every load before being swapped
   out. Sorting order elsewhere (the picker menu, `preferred()`) is derived from
   the dates and needs no such upkeep; this one spot cannot be, because it has
   to be right before any JavaScript has run.

   `classes` holds the tab ids used by index.html (data-tab / tab-panel id),
   arcade.js (DEMO_CLASSES id) and the group manifest's class field, so one
   name works everywhere. A class that runs across two terms is listed in both;
   an individual exam can override its semester with data-semester on the
   .exam-section, which is how a course like the Anatomy Practicum can carry
   Exams 2-3 in one term and 4+ in the next without being split in two. */
(function () {
  "use strict";

  var SEMESTERS = [
    {
      id: "summer-1-2026",
      label: "Summer Semester 1 – 2026",
      short: "Semester 1",
      start: "2026-05-18",
      // last real day of the semester: remediation exams happen ON Aug 14, so
      // the whole day still reads as "in progress"
      end: "2026-08-14",
      // last actual CLASS day — the Aug 10-14 exam/remediation week is not
      // class days, which is what "class days left" counts to
      lastClassDay: "2026-08-07",
      // the program counts this as a 12-week semester even though the calendar
      // span is ~12.6 weeks; trust the program's number over the date math
      totalWeeks: 12,
      classes: ["physio", "pharmacodynamics", "anatomy", "anatomy-practicum",
                "intro-pa", "cam-nutrition", "physical-diagnosis"]
    },

    /* Fall 2026 dates are REAL — the academic calendar PDFs for the schedule
       (~/Desktop/PA Quizzes/Calendars/Fall Semester - 2026) and the course
       syllabi for the term itself. Same shape as Summer I:
         start        Aug 17, the Start of Semester Talk and first lectures
         lastClassDay Dec 3, the last regular course final (Microbiology #3);
                      Dec 4-11 is retests and course remediation, which is not
                      class time — the same distinction Summer I draws
         end          Dec 11, the last remediation exam, so that day still
                      reads as "in progress"

       totalWeeks is 16, and it comes from the syllabi rather than from the
       dates above: all five state the course as 08/17/2026 - 12/06/2026, which
       is 112 days, exactly 16 weeks. Counting to Dec 11 instead gives 16.7 and
       rounds to 17, which is what this said before the syllabi arrived — the
       remediation week is not part of the program's own term. Summer I's note
       applies here too: trust the program's number over the date math. */
    {
      id: "fall-2026",
      label: "Fall Semester – 2026",
      short: "Semester 2",
      start: "2026-08-17",
      end: "2026-12-11",
      lastClassDay: "2026-12-03",
      totalWeeks: 16,
      /* Ordered by how much of the term each course actually takes up — CMS I
         is 51 lectures and eight block exams, Clin Path I is ten lectures and
         two. That puts the tab you reach for most first, the same way
         Physiology leads Summer I. */
      /* Interpretation of Medical Literature was pulled from this term
         (Jaxon, 2026-09-13) and is back as of 2026-09-18, when its decks and
         readings were posted. Leaving its folder->class rule in place while it
         was out is what made restoring it a one-line change here. It sits last
         because it is the smallest course: no block exams, one computerised
         exam, and the rest of the grade on participation and a group project. */
      classes: ["cms-1", "pdm-1", "microbiology", "pharm-1",
                "physical-diagnosis-2", "clin-path-1", "med-lit"]
    },

    /* A didactic term with no calendar yet (Summer 2 now) has dates that are
       ESTIMATED from the usual academic calendar and are marked `estimated` —
       the UI says "dates to be confirmed" rather than stating them as fact.
       Replace them with the real ones (and drop the flag) as each calendar
       arrives; nothing else needs to change.

       `classes` is empty until a term's courses are known. A semester with no
       classes still appears in the switcher, showing an empty state, so the
       shape of the year is visible before any content exists for it. */
    {
      id: "spring-2027",
      label: "Spring Semester – 2027",
      short: "Semester 3",
      // From the class's Outlook calendar, exported 2026-12-27 (the school calls the term
      // Winter 2027): first day Jan 4, last course exam Apr 30 (CMS III #8), retests and
      // remediation through May 7. Professor Shah finalizes it by Jan 4, so expect changes.
      start: "2027-01-04",
      end: "2027-05-07",
      lastClassDay: "2027-04-30",
      totalWeeks: 17,
      /* Most of the term first, as in Fall. CMS III starts Mar 15, when CMS II ends. */
      classes: ["cms-2", "cms-3", "pharm-2", "pdm-2",
                "physical-diagnosis-3", "clin-path-2"]
    },
    {
      id: "summer-2-2027",
      label: "Summer Semester 2 – 2027",
      short: "Semester 4",
      estimated: true,
      start: "2027-05-17",
      end: "2027-08-13",
      lastClassDay: "2027-08-06",
      totalWeeks: 12,
      classes: []
    }
  ];

  function startOf(s) { return parseLocal(s.start); }
  function endOf(s) { return parseLocal(s.end, true); }

  // Parse as LOCAL midnight. new Date("2026-05-18") parses as UTC, which lands
  // on the previous evening in US timezones and shifts every week number by a
  // day — the same date-only-string trap noted in the Bulk Tracker work.
  function parseLocal(str, endOfDay) {
    var p = String(str).split("-");
    return new Date(+p[0], +p[1] - 1, +p[2],
                    endOfDay ? 23 : 0, endOfDay ? 59 : 0, endOfDay ? 59 : 0);
  }

  /* The semester containing `now`; if none does (a gap between terms, or before
     the first), the nearest upcoming one, else the most recent. Never null so
     callers don't each need a fallback. */
  function current(now) {
    now = now || new Date();
    var i;
    for (i = 0; i < SEMESTERS.length; i++) {
      if (now >= startOf(SEMESTERS[i]) && now <= endOf(SEMESTERS[i])) return SEMESTERS[i];
    }
    for (i = 0; i < SEMESTERS.length; i++) {
      if (now < startOf(SEMESTERS[i])) return SEMESTERS[i];
    }
    return SEMESTERS[SEMESTERS.length - 1];
  }

  function byId(id) {
    for (var i = 0; i < SEMESTERS.length; i++) {
      if (SEMESTERS[i].id === id) return SEMESTERS[i];
    }
    return null;
  }

  /* Which term a page should open on, given whatever the visitor last picked.

     The homepage, the guides page and the Arcade all share one localStorage
     key, and all three used to let the saved value win outright. That quietly
     became wrong the moment a term ended: everyone in the cohort had used the
     site all summer, so every one of them had "summer-1-2026" saved and would
     have opened onto a finished semester on the first day of Fall.

     A saved term outranks the current one only while it is still running. Pick
     a FUTURE term and it sticks -- that is a real choice about where you are
     headed. Pick one that is already over and it holds for that visit but does
     not follow you to the next, because reviewing old material is a detour,
     not a new home.

     "For that visit" is sessionStorage, written by remember(). Without it the
     Arcade re-asked this function right after a pick, was told the finished term
     had ended, and never drew its decks (found 2026-12-24).

     A saved term with no classes is ignored too: from Dec 12 the homepage opened
     on empty Spring for everyone and saved that as though it had been chosen.

     Nothing needs editing at the next rollover; the dates already say which
     term is which. Callers still have to check that they can actually DISPLAY
     the answer -- a page may not have a block for every term. */
  function preferred(saved, now) {
    var visit = null;
    try { visit = sessionStorage.getItem("visitSemester"); } catch (e) {}
    if (visit && byId(visit)) return visit;
    var sem = saved ? byId(saved) : null;
    if (sem && sem.classes.length && (now || new Date()) <= endOf(sem)) return sem.id;
    return home(now).id;
  }

  /* The term to open on when nobody has chosen: the current one, unless it has no
     classes yet -- then the latest term that does. current() itself stays purely
     about dates, for the callers that mean "what does the calendar say". */
  function home(now) {
    var cur = current(now);
    for (var i = SEMESTERS.indexOf(cur); i >= 0; i--) {
      if (SEMESTERS[i].classes.length) return SEMESTERS[i];
    }
    return cur;
  }

  /* Call when a person PICKS a term (never for the term a page opened on). */
  function remember(id) {
    try { sessionStorage.setItem("visitSemester", id); } catch (e) {}
    try { localStorage.setItem("activeSemester", id); } catch (e) {}
  }

  /* Two surfaces spell the same class differently: the Arcade's tab id for
     Physiology is "physiology" while index.html's is "physio". Renaming either
     would strand the saved active tab in every existing visitor's
     localStorage, so the registry accepts both spellings instead. */
  var ALIASES = { physiology: "physio" };

  /* Which semester a class belongs to. Returns the FIRST match, so a class
     spanning two terms resolves to the earlier one unless an exam overrides. */
  function ofClass(classId) {
    var id = ALIASES[classId] || classId;
    for (var i = 0; i < SEMESTERS.length; i++) {
      if (SEMESTERS[i].classes.indexOf(id) !== -1) return SEMESTERS[i];
    }
    return null;
  }


  /* Repo folder -> class id. Several surfaces only know a quiz by its path
     (guides.html cards, the group manifest, the atlas), so the mapping lives
     here with everything else rather than being re-derived per page.
     Order matters: "Anatomy Practicum" must be tested before "Anatomy". */
  var FOLDER_CLASS = [
    [/^Anatomy Practicum/i, "anatomy-practicum"],
    [/^Anatomy/i, "anatomy"],
    [/^Physiology/i, "physio"],
    // Physical Diagnosis 2 must be tested before Physical Diagnosis, which
    // would otherwise swallow it and file every Fall folder under Summer I.
    [/^Physical Diagnosis 2/i, "physical-diagnosis-2"],
    [/^Physical Diagnosis (3|III)\b/i, "physical-diagnosis-3"],
    [/^Physical Diagnosis/i, "physical-diagnosis"],
    [/^CAM.?Nutrition/i, "cam-nutrition"],
    [/^Nutrition Class/i, "cam-nutrition"],
    // Likewise Pharmacology I vs Pharmacodynamics: both start "Pharma".
    [/^Pharmacodynamics/i, "pharmacodynamics"],
    // The Spring courses (II, III) come before the Fall ones for the same reason.
    // Their ids are ready here; a course only appears once it is in a term's `classes`.
    [/^Pharmacology (2|II)\b/i, "pharm-2"],
    [/^Pharmacology/i, "pharm-1"],
    [/^Intro to PA/i, "intro-pa"],
    // Both spellings for the two courses the school abbreviates: content
    // folders use the full name, but the calendar and the school's own
    // paperwork say CMS and PDM, so either can turn up in a path.
    [/^Clinical Medicine( and | ?& ?)Surgery (3|III)\b/i, "cms-3"],
    [/^Clinical Medicine( and | ?& ?)Surgery (2|II)\b/i, "cms-2"],
    [/^Clinical Medicine( and | ?& ?)Surgery/i, "cms-1"],
    [/^CMS (3|III)\b/i, "cms-3"],
    [/^CMS (2|II)\b/i, "cms-2"],
    [/^CMS/i, "cms-1"],
    [/^Clinical Path[a-z]* (2|II)\b/i, "clin-path-2"],
    [/^Clinical Path/i, "clin-path-1"],
    [/^Principles of Diagnostic Medicine (2|II)\b/i, "pdm-2"],
    [/^Principles of Diagnostic Medicine/i, "pdm-1"],
    [/^PDM (2|II)\b/i, "pdm-2"],
    [/^PDM/i, "pdm-1"],
    [/^Microbiology/i, "microbiology"],
    [/^Interpretation of Medical Literature/i, "med-lit"]
  ];

  function classOfPath(path) {
    // "Folder/file.html", "/Folder/file.html" and "/PA_Quizzes/Folder/file.html" all name the same
    // folder: every page is one folder deep, so it is the segment before the file name
    var raw = String(path || ""), dec = raw;
    try { dec = decodeURIComponent(raw); } catch (e) {}
    var parts = dec.split("/").filter(Boolean);
    var folder = parts.length > 1 ? parts[parts.length - 2] : (parts[0] || "");
    for (var i = 0; i < FOLDER_CLASS.length; i++) {
      if (FOLDER_CLASS[i][0].test(folder)) return FOLDER_CLASS[i][1];
    }
    return null;
  }

  window.Semesters = {
    all: SEMESTERS,
    current: current,
    preferred: preferred,
    home: home,
    remember: remember,
    byId: byId,
    ofClass: ofClass,
    classOfPath: classOfPath,
    semesterOfPath: function (p) { var c = classOfPath(p); return c ? ofClass(c) : null; },
    parseLocal: parseLocal,
    startOf: startOf,
    endOf: endOf,
    /* Semester id for one element, honouring a per-exam data-semester override
       and otherwise inheriting from the enclosing .semester block. */
    ofElement: function (el) {
      var override = el.closest ? el.closest("[data-semester]") : null;
      return override ? override.getAttribute("data-semester") : null;
    }
  };
})();
