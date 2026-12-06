// VKing Studios site: language switch (English / Lëtzebuergesch) and the contact form.
// The English text lives in the HTML. Only the Luxembourgish text lives here.
(function () {
  "use strict";

  var LB = {
    nav_about: "De Viktor",
    nav_game: "D'Spill",
    nav_arena: "Monsteren",
    nav_club: "Buvette",
    nav_contact: "Kontakt",
    hero_eyebrow: "De Viktor · Fussballspiller. Gamer. Grënner.",
    hero_h: "Spill als du selwer, <span>an dengem eegene Veräin</span>",
    hero_lead: "Demigods 2027 ass d'Fussballspill, dat e Jong vun 10 Joer gemaach huet. Däin Numm, däi Badge, deng richteg Matspiller. An dann kënnt e Minotaurus.",
    hero_cta1: "Fann däi Veräin",
    hero_cta2: "Léier de Viktor kennen",
    kick_where: "Wanter Cup · Jonglënster · Samschdeg, 9. Januar 2027 · 13:30",
    kick_title: "Ustouss an",
    cd_d: "Deeg",
    cd_h: "Stonnen",
    cd_m: "Min",
    cd_s: "Sek",
    tk1: "Spill als du selwer",
    tk2: "An dengem Veräin",
    tk3: "Mat denge Frënn",
    tk4: "Passen a lafen",
    tk5: "Opgepasst: Minotaurus",
    alt_hero: "De Viktor um Terrain vu sengem Veräin, d'Äerm verschränkt, ee Fouss um Ball",
    alt_t1: "De Viktor a senger Veräinsjackett, d'Äerm wäit op virum Wandbild vum Veräin",
    alt_t2: "De Viktor hält e Controller an d'Luucht",
    alt_t3: "De Viktor am Blazer iwwer dem Fussballdress, d'Äerm verschränkt, hie laacht",
    alt_club: "De Viktor op engem Hocker op der Tribün vum Veräin, de Controller an den Hänn, hie laacht a kuckt op den Terrain",
    about_eyebrow: "Dat ass de Viktor",
    about_h: "Profifussballer. <span>Spillmécher.</span>",
    about_lead: "De Viktor huet 10 Joer an zwee Dreem: Profifussballer ginn a seng eege Spiller bauen. Demigods 2027 ass Spill Nummer eent.",
    t1: "Fussballspiller",
    t2: "Gamer",
    t3: "Grënner",
    a1_h: "Virun Banken an Affekote gepitcht. Op Däitsch.",
    a1: "Mam Start-up vu sengem Papp, Regsearch AI, bei Helaba, Baker McKenzie an DekaBank.",
    a2_h: "Erkläert KI-Reegelen op YouTube",
    a2: "Kuerz Videoen iwwer DORA a Responsible AI.",
    a3_h: "Chef vum Spaass",
    a3: "Seng Iddien, säin Numm fir de Studio, an hien test all Versioun als Éischten. Säi Papp baut et mat him.",
    game_h: "Spill als <span>du selwer</span>",
    game_lead: "Däin Numm. Däi Veräin. Deng richteg Matspiller.",
    p1_h: "Als du selwer",
    p1: "Eng Pixel-Versioun vun dir, mat dengem Virnumm an denger eegener Sammelkaart.",
    p2_h: "An dengem Veräin",
    p2: "Däi Badge, deng Faarwen, däin Terrain. 80 Lëtzebuerger Veräiner sinn am Spill.",
    p3_h: "Mat denge Matspiller",
    p3: "Pass op deng richteg Frënn. Zwee Spiller, ee Schierm.",
    pick_as: "Du spills als",
    pick_h: "Wiel däi Veräin",
    pick_find: "Sich däi Veräin",
    pick_none: "Nach kee Veräin mat deem Numm. So eis Bescheed, da setze mir en derbäi.",
    g1: "Passen a lafen gewënnt",
    g2: "Lëtzebuergesch fir d'éischt",
    g3: "Championnat, Coupen, Futsal, Eelefmeteren",
    arena_eyebrow: "De Spaass",
    arena_h: "Dann kommen <span>d'Gëtter</span>",
    arena_lead: "Cartoon-Monsteren aus der griichescher Mythologie stiermen den Terrain. Wëll am Spill, witzeg iwwerall soss.",
    m1_h: "De Minotaurus",
    m1: "„MÄI Ball!“ An dann rennt e lass.",
    m2_h: "D'Trojanescht Päerd",
    m2: "Gesäit aus wéi e Kaddo. Ass kee Kaddo.",
    m3_h: "Talos",
    m3: "Bronze-Ris. Geheit Fielsbrocken. Pass op de Schiet op.",
    m4_h: "D'Sirenen",
    m4: "Schéine Gesank. Schlecht fir d'Verdeedegung.",
    m5_h: "D'Draachenzänn",
    m5: "Séi se, an et wuesse Skelett-Kricher.",
    m6_h: "D'Harpyien",
    m6: "Erof. Geklaut. Fort.",
    ar_gift: "All Spiller huet ee Kaddo vun engem Gott oder Held",
    club_eyebrow: "Gemaach fir d'Buvette",
    club_h: "Däi Veräin, <span>op der Tëlee an der Buvette</span>",
    club_lead: "Eng kleng Këscht un der Tëlee, zwee Controller. D'Kanner spillen als si selwer, während d'Elteren hire Kaffi fäerdeg drénken.",
    launch_b: "Éischten Optrëtt:",
    launch: "Wanter Cup, Jonglënster, Samschdeg, den 9. Januar 2027. Tëlee a Controller bei der Hal. Komm a spill.",
    club_cta: "Fro no fir Är Buvette",
    c1_h: "D'Spill vun Ärem Veräin",
    c1: "Äre Badge, Är Faarwen, Är Equippen, Ären Terrain.",
    c2_h: "Är Sponsoren",
    c2: "Hir Nimm op de Banden um Terrain.",
    c3_h: "Sécher vun Ufank un",
    c3: "Nëmme Virnimm a Pixel-Figuren.",
    pr1_b: "D'Kanner kommen fir d'éischt.",
    pr1: "De Viktor ass dat eenzegt Kand, dat hei genannt oder gewise gëtt, op Wonsch vu senger Famill.",
    pr2_b: "Keng Reklamm, keen Tracking.",
    pr2: "A keng Cookien.",
    pr3_b: "Fair Play.",
    pr3: "Eis eege Konscht a korrekt lizenzéiert Material.",
    contact_eyebrow: "Kontakt",
    contact_h: "So <span>moien</span>",
    contact_p: "Wëllt Dir Demigods op der Tëlee an Ärer Buvette? Eng Fro? Den Darren äntwert per E-Mail.",
    f_name: "Däin Numm",
    f_email: "Deng E-Mail",
    f_msg: "Noriicht",
    f_send: "Noriicht schécken",
    f_privacy: "Mir benotzen dat, wat s de schécks, nëmme fir dir ze äntwerten.",
    f_privacy_link: "Dateschutz",
    foot_privacy: "Dateschutz a Rechtleches",
    foot_top: "Zréck no uewen",
    priv_back: "Zréck op d'Haaptsäit"
  };

  var MSG = {
    en: {
      sending: "Sending...",
      ok: "Thank you. Your message is on its way and we will reply by email.",
      fail: "Sorry, that did not send. Please try again in a moment.",
      setup: "The contact form is not switched on yet. Please come back soon."
    },
    lb: {
      sending: "Gëtt geschéckt...",
      ok: "Merci. Deng Noriicht ass ënnerwee a mir äntweren per E-Mail.",
      fail: "Dat huet leider net geklappt. Probéier et w.e.g. gläich nach eng Kéier.",
      setup: "De Kontaktformulaire ass nach net ageschalt. Komm w.e.g. geschwënn erëm."
    }
  };

  var EN = {};          // filled from the page the first time, so we can switch back
  var lang = "en";

  function each(sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); }

  function remember() {
    each("[data-i18n]", function (el) { EN[el.getAttribute("data-i18n")] = el.textContent; });
    each("[data-i18n-html]", function (el) { EN[el.getAttribute("data-i18n-html")] = el.innerHTML; });
    each("[data-i18n-alt]", function (el) { EN[el.getAttribute("data-i18n-alt")] = el.getAttribute("alt"); });
    each("[data-i18n-ph]", function (el) { EN[el.getAttribute("data-i18n-ph")] = el.getAttribute("placeholder"); });
  }

  function setLang(next) {
    lang = next === "lb" ? "lb" : "en";
    var dict = lang === "lb" ? LB : EN;
    each("[data-i18n]", function (el) {
      var k = el.getAttribute("data-i18n");
      if (dict[k] !== undefined) el.textContent = dict[k];
    });
    each("[data-i18n-html]", function (el) {
      var k = el.getAttribute("data-i18n-html");
      if (dict[k] !== undefined) el.innerHTML = dict[k];
    });
    each("[data-i18n-alt]", function (el) {
      var k = el.getAttribute("data-i18n-alt");
      if (dict[k] !== undefined) el.setAttribute("alt", dict[k]);
    });
    each("[data-i18n-ph]", function (el) {
      var k = el.getAttribute("data-i18n-ph");
      if (dict[k] !== undefined) el.setAttribute("placeholder", dict[k]);
    });
    each("[data-lang-block]", function (el) { el.hidden = el.getAttribute("data-lang-block") !== lang; });
    each(".lang button", function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-lang") === lang ? "true" : "false");
    });
    document.documentElement.lang = lang;
    countdown();
    try { localStorage.setItem("vking-lang", lang); } catch (e) { /* private window: fine */ }
  }

  // Live countdown to kick-off at the Wanter Cup: Saturday 9 January 2027, 13:30 in Luxembourg (12:30 UTC).
  var KICKOFF = Date.UTC(2027, 0, 9, 12, 30, 0);
  function two(n) { return (n < 10 ? "0" : "") + n; }
  function countdown() {
    var clock = document.getElementById("clock"), label = document.getElementById("kick-label");
    if (!clock || !label) return;
    var left = Math.floor((KICKOFF - Date.now()) / 1000);
    if (left <= 0) {
      clock.hidden = true;
      label.textContent = lang === "lb" ? "D'Spill ass do!" : "The game is out!";
      return;
    }
    document.getElementById("cd-d").textContent = Math.floor(left / 86400);
    document.getElementById("cd-h").textContent = two(Math.floor(left % 86400 / 3600));
    document.getElementById("cd-m").textContent = two(Math.floor(left % 3600 / 60));
    document.getElementById("cd-s").textContent = two(left % 60);
    clock.hidden = false;
  }
  setInterval(countdown, 1000);

  remember();
  var start = null;
  try { start = localStorage.getItem("vking-lang"); } catch (e) { /* ignore */ }
  if (!start) start = (navigator.language || "").toLowerCase().indexOf("lb") === 0 ? "lb" : "en";
  setLang(start);
  each(".lang button", function (b) {
    b.addEventListener("click", function () { setLang(b.getAttribute("data-lang")); });
  });

  // Club picker: every club in the game, as a grid of badges. Tap one to "play as" it.
  (function () {
    var grid = document.getElementById("club-grid"), clubs = window.VK_CLUBS;
    if (!grid || !clubs) return;
    var badge = document.getElementById("picked-badge"), nameEl = document.getElementById("picked-name");
    var search = document.getElementById("club-search"), none = document.getElementById("club-none");
    var buttons = [];

    function art(c, lazy) {
      if (c.b) {
        var im = document.createElement("img");
        im.src = "assets/clubs/" + c.b; im.alt = ""; im.width = 128; im.height = 128;
        if (lazy) im.loading = "lazy";
        return im;
      }
      var sh = document.createElement("span");   // no badge yet: a plain shield with the club's short name
      sh.className = "shield"; sh.textContent = c.s;
      return sh;
    }
    function pick(i, remember) {
      var c = clubs[i];
      badge.textContent = ""; badge.appendChild(art(c, false));
      nameEl.textContent = c.n;
      buttons.forEach(function (b, k) { b.setAttribute("aria-pressed", k === i ? "true" : "false"); });
      badge.classList.remove("pop"); void badge.offsetWidth; badge.classList.add("pop");
    }
    clubs.forEach(function (c, i) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "club"; b.title = c.n; b.setAttribute("aria-label", c.n);
      b.appendChild(art(c, true));
      b.addEventListener("click", function () { pick(i, true); });
      grid.appendChild(b); buttons.push(b);
    });
    function plain(t) { return t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
    search.addEventListener("input", function () {
      var q = plain(search.value.trim()), shown = 0;
      clubs.forEach(function (c, i) {
        var hit = !q || plain(c.n).indexOf(q) !== -1;
        buttons[i].hidden = !hit; if (hit) shown++;
      });
      none.hidden = shown > 0;
    });
    try { localStorage.removeItem("vking-club"); } catch (e) { /* fine */ }
    pick(0, false);   // always opens on our own club, Junglinster (first in the list)
  })();

  // Contact form: send in the background so the visitor stays on the page.
  var form = document.getElementById("contact-form");
  if (!form) return;
  var note = document.getElementById("form-note");
  var button = form.querySelector("button[type=submit]");

  function say(kind, text) {
    note.className = "note" + (kind ? " " + kind : "");
    note.textContent = text;
    note.hidden = false;
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var m = MSG[lang];
    if (form.action.indexOf("YOUR_FORM_ID") !== -1) { say("bad", m.setup); return; }
    button.disabled = true;
    say("", m.sending);
    fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
      .then(function (r) {
        if (!r.ok) throw new Error("status " + r.status);
        form.reset();
        say("ok", m.ok);
      })
      .catch(function () { say("bad", m.fail); })
      .then(function () { button.disabled = false; });
  });
})();
