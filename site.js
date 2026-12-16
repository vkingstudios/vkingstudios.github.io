// VKing Studios site: language switch (English / Lëtzebuergesch) and the contact form.
// The English text lives in the HTML. Only the Luxembourgish text lives here.
(function () {
  "use strict";

  // The header logo: the crowned V, with the crown dropping onto the V and bouncing when the page
  // opens (and a little hop when you point at it). Without this script the plain logo.png stays.
  (function () {
    var img = document.querySelector(".top .brand img");
    if (!img) return;
    var base = (img.getAttribute("src") || "").replace(/logo\.png.*$/, "");
    var link = img.parentNode;
    var box = document.createElement("span");
    box.className = "crownv";
    box.setAttribute("aria-hidden", "true");
    var v = new Image(), c = new Image();
    v.className = "cv-v"; c.className = "cv-c";
    v.alt = ""; c.alt = "";
    var name = new Image();          // the designer's own lettering: KING over STUDIOS
    name.className = "brandname";
    name.alt = "";
    name.src = base + "logo-name.png";
    var left = 2, started = false;
    function go() {
      if (started) return;
      started = true;
      box.classList.add("go");
      setTimeout(function () { box.classList.remove("go"); box.classList.add("done"); zap(); }, 1800);
    }
    // Zeus's gold bolt: once the crown has settled, lightning strikes the logo from the side and
    // the logo glows for a moment. With room in the margin it comes in level from the left and
    // hits the corner of the V; on a narrow screen it comes in from the right, over the top of
    // the lettering, and hits the crown. Skipped for reduced motion.
    function zap() {
      if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      var ns = "http://www.w3.org/2000/svg";
      var r = box.getBoundingClientRect();
      var fromLeft = r.left >= 80;
      var w = fromLeft ? Math.min(150, Math.round(r.left - 10)) : Math.min(130, Math.round(window.innerWidth - r.right - 8));
      if (w < 40) return;
      var h = fromLeft ? 44 : 22;
      var svg = document.createElementNS(ns, "svg");
      svg.setAttribute("class", "cv-bolt");
      svg.setAttribute("viewBox", "0 0 100 " + h);
      svg.setAttribute("preserveAspectRatio", "none");
      svg.style.width = w + "px";
      svg.style.height = h + "px";
      if (fromLeft) {            // the tip lands on the V's top-left corner
        svg.style.left = (r.width * 0.06 - w) + "px";
        svg.style.top = (r.height * 0.31 - h * 0.5) + "px";
      } else {                   // the tip lands on the right-hand side of the crown
        svg.style.left = (r.width * 0.78) + "px";
        svg.style.top = (r.height * 0.14 - h * 0.5) + "px";
      }
      var pts = fromLeft ? "0,14 20,32 36,8 56,34 72,12 100,22" : "100,6 80,17 62,4 42,18 24,7 0,11";
      [["#ffc81e", "7", "0.45"], ["#ffc81e", "3.6", "1"], ["#fff6cf", "1.4", "1"]].forEach(function (a) {
        var pl = document.createElementNS(ns, "polyline");
        pl.setAttribute("points", pts);
        pl.setAttribute("fill", "none");
        pl.setAttribute("stroke", a[0]);
        pl.setAttribute("stroke-width", a[1]);
        pl.setAttribute("stroke-opacity", a[2]);
        pl.setAttribute("stroke-linejoin", "miter");
        pl.setAttribute("stroke-linecap", "round");
        pl.setAttribute("vector-effect", "non-scaling-stroke");
        svg.appendChild(pl);
      });
      box.appendChild(svg);
      box.classList.add("zap");
      setTimeout(function () { box.classList.remove("zap"); if (svg.parentNode) svg.parentNode.removeChild(svg); }, 700);
    }
    function loaded() { left -= 1; if (left <= 0) go(); }
    v.onload = loaded; c.onload = loaded;
    v.onerror = c.onerror = function () { box.classList.add("done"); };
    v.src = base + "logo-v.png";
    c.src = base + "logo-crown.png";
    box.appendChild(v); box.appendChild(c);
    link.setAttribute("aria-label", "VKing Studios");
    link.replaceChild(box, img);
    link.appendChild(name);
    setTimeout(go, 2500);
  })();

  var LB = {
    nav_about: "De Viktor",
    nav_game: "D'Spill",
    nav_arena: "Monsteren",
    nav_contact: "Kontakt",
    nav_signin: "Aloggen",
    hero_eyebrow: "De Viktor · Fussballspiller. Gamer. Grënner.",
    hero_h: "Spill als du selwer, <span>an dengem eegene Veräin</span>",
    hero_lead: "Spill Demigods 2027 an denger Buvette, als du selwer an als deng Equipe, a fuerder aner Lëtzebuerger Equippen eraus.",
    hero_cta1: "Fann däi Veräin",
    hero_cta2: "Léier de Viktor kennen",
    kick_where: "Komm a spill et um Wanter Cup · Jonglënster · Samschdeg, 9. Januar 2027 · 13:30",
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
    about_eyebrow: "Wien huet et gemaach",
    about_h: "Dat ass de <span>Viktor, 10</span>",
    t1: "Fussballspiller",
    t2: "Gamer",
    t3: "Grënner",
    t1p: "Ech spille gär Fussball, genee wéi s du.",
    t2p: "Ech game gär, genee wéi s du.",
    t3p: "Dofir hunn ech VKing Studios gegrënnt an d'Spill gemaach, dat mir zwee spille wëllen.",
    game_h: "Spill als <span>du selwer</span>",
    game_lead: "Däin Numm. Däi Veräin. Deng richteg Frënn.",
    p1_h: "Als du selwer",
    p1: "Eng Pixel-Versioun vun dir, mat dengem Virnumm an denger eegener Sammelkaart.",
    p2_h: "An dengem Veräin",
    p2: "Däi Badge, deng Faarwen, däin Terrain. 80 Lëtzebuerger Veräiner sinn am Spill.",
    p3_h: "Mat denge Frënn",
    p3: "Pass op si am Spill. Zwee Spiller, ee Schierm.",
    nav_get: "Fir däi Veräin",
    get_eyebrow: "Wat s du kriss",
    get_h: "Ee Spill. <span>De ganze Veräin.</span>",
    get_lead: "Gemaach fir d'Buvette. D'U9, d'U11 an d'U13 ronderëm ee Schierm: si spillen als si selwer a wuessen als ee Veräin zesummen.",
    w1_h: "Fir d'Spiller",
    w1: "Du, däi Virnumm an deng Frënn, an de Faarwe vun dengem Veräin.",
    w2_h: "Fir d'Elteren",
    w2: "Nëmme Virnimm a Pixel-Figuren. Keng Reklamm, kee Chat.",
    w3_h: "Fir d'Veräiner",
    w3: "Äre Badge, Är Faarwen an d'Nimm vun Äre Sponsoren, op der Tëlee an der Buvette, vun engem Laptop aus gespillt.",
    get_cta: "Bréng däi Veräin an d'Spill",
    nav_faq: "Froen",
    faq_eyebrow: "Froen an Äntwerten",
    faq_h: "Gutt <span>Froen</span>",
    kick_more: "Liest méi iwwer de Start",
    foot_news: "Neiegkeeten: de Start",
    q1: "Wat ass Demigods 2027?",
    q1a: "En Arcade-Fussballspill fir d'Buvette vum Fussballveräin. D'Kanner spillen als si selwer, fir hiren eegene Veräin, mat hire Frënn, géint déi aner Veräiner aus Lëtzebuerg.",
    q2: "Wat fir e Spill ass et?",
    q2a: "Retro-Arcade-Fussball: Pixel-Art, kuerz Matcher an einfach Steierung, déi e Kand vun néng Joer direkt versteet. Een oder zwee Spiller um selwechte Schierm.",
    q3: "Wien huet et gemaach?",
    q3a: "De Viktor, deen 10 Joer huet an zu Jonglënster Fussball spillt, hat d'Iddi an designt d'Spill. Säi Papp baut et mat him. VKing Studios ass dem Viktor säi Studio, an Demigods 2027 ass dat éischt Spill.",
    q4: "Wéi kënnt mäi Veräin an d'Spill?",
    q4a: "Luet d'Veräinsblat vun eiser Säit „Bréngt Äre Veräin an d'Spill“ erof, fëllt Är Equippen, d'Virnimm an d'Sponsoren aus a schéckt et zréck. Mir riichten d'Spill mat dem Badge, de Faarwen an den Equippe vun Ärem Veräin an.",
    q5: "Wat brauche mir fir ze spillen?",
    q5a: "E Windows-Laptop oder e klenge PC, mat engem HDMI-Kabel un d'Tëlee an der Buvette ugeschloss, an zwee Controller. Eng Versioun, déi direkt vun engem TV-Stick leeft, ass geplangt.",
    q6: "Ass et sécher fir Kanner?",
    q6a: "Jo. D'Spill benotzt nëmme Virnimm a Pixel-Figuren. Et gëtt keng Fotoen, keng Reklamm, kee Chat a keen Online-Spill.",
    q7: "Wou kënnt d'griichesch Mythologie an d'Spill?",
    q7a: "All Spiller huet ee Kaddo vun engem griichesche Gott oder Held, an an der Arena vun de Gëtter maache Cartoon-Monstere wéi de Minotaurus beim Match mat. Um Terrain si se wëll, soss si se witzeg.",
    q8: "Wéini a wou kann ech et ausprobéieren?",
    q8a: "Fir d'éischt um Wanter Cup zu Jonglënster, e Samschdeg, den 9. Januar 2027. Do stinn eng Tëlee a Controller bei der Hal, fir datt jiddereen spille kann.",
    q9: "Wéi eng Sprooche schwätzt d'Spill?",
    q9a: "Lëtzebuergesch fir d'éischt, an Englesch ass ee Knäppchen ewech.",
    clubs_all: "All 80 Veräiner am Spill",
    get_ask: "Eng Fro stellen",
    get_how: "Wéi et geet",
    cs_h: "Äre Veräin an d'Spill bréngen? Dräi Schrëtt",
    cs1: "D'Veräinsblat eroflueden",
    cs2: "Fëllt déi giel Zellen aus: Är Equippen, d'Virnimm an d'Sponsoren.",
    cs3: "Schreift eis hei. Mir äntwere per E-Mail, an Dir schéckt d'Blat zréck.",
    cs_more: "Wat mir froen, a wat mir ni froen",
    pick_as: "Du spills als",
    pick_h: "Wiel däi Veräin",
    pick_find: "Sich däi Veräin",
    pick_none: "Nach kee Veräin mat deem Numm. So eis Bescheed, da setze mir en derbäi.",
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
    contact_h: "Schwätz mam <span>Viktor</span>",
    contact_p: "Wëllt Dir Demigods op der Tëlee an Ärer Buvette? Eng Fro un de Viktor? D'Noriichte gi bei säi Papp, den Darren. Hie liest se mam Viktor an äntwert per E-Mail.",
    f_name: "Däin Numm",
    f_email: "Deng E-Mail",
    f_msg: "Noriicht",
    f_send: "Noriicht schécken",
    f_privacy: "Mir benotzen dat, wat s de schécks, nëmme fir dir ze äntwerten.",
    f_privacy_link: "Dateschutz",
    foot_privacy: "Dateschutz a Rechtleches",
    foot_what: "Spillstudio a Mécher vun Demigods 2027",
    foot_top: "Zréck no uewen",
    priv_back: "Zréck op d'Haaptsäit"
  };

  var MSG = {
    en: { sending: "Sending...", ok: "Thank you. Your message is on its way and we will reply by email.",
          fail: "Sorry, that did not send. Please try again in a moment.", setup: "The contact form is not switched on yet. Please come back soon." },
    lb: { sending: "Gëtt geschéckt...", ok: "Merci. Deng Noriicht ass ënnerwee a mir äntweren per E-Mail.",
          fail: "Dat huet leider net geklappt. Probéier et w.e.g. gläich nach eng Kéier.", setup: "De Kontaktformulaire ass nach net ageschalt. Komm w.e.g. geschwënn erëm." },
    fr: { sending: "Envoi en cours...", ok: "Merci. Ton message est en route et nous répondrons par e-mail.",
          fail: "Désolé, l'envoi n'a pas fonctionné. Réessaie dans un instant.", setup: "Le formulaire de contact n'est pas encore activé. Reviens bientôt." },
    de: { sending: "Wird gesendet...", ok: "Danke. Deine Nachricht ist unterwegs, und wir antworten per E-Mail.",
          fail: "Das hat leider nicht geklappt. Bitte versuch es gleich noch einmal.", setup: "Das Kontaktformular ist noch nicht eingeschaltet. Bitte komm bald wieder." }
  };

  // The few texts the script itself writes (the countdown's end, the picker's button, the
  // message it starts for a club), in every language the site has. %s is the club's name.
  var RT = {
    en: { kick: "Kick-off in", out: "The game is out!", cta: "Get %s in the game", msg: "Our club: %s. We would like Demigods 2027 in our clubhouse." },
    lb: { kick: "Ustouss an", out: "D'Spill ass do!", cta: "%s an d'Spill bréngen", msg: "Eise Veräin: %s. Mir hätte gär Demigods 2027 an eiser Buvette." },
    fr: { kick: "Coup d'envoi dans", out: "Le jeu est sorti !", cta: "Fais entrer %s dans le jeu", msg: "Notre club : %s. Nous aimerions avoir Demigods 2027 dans notre club-house." },
    de: { kick: "Anstoß in", out: "Das Spiel ist da!", cta: "%s ins Spiel bringen", msg: "Unser Verein: %s. Wir hätten Demigods 2027 gern in unserem Vereinsheim." }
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
    lang = ["lb", "fr", "de"].indexOf(next) >= 0 ? next : "en";
    // a page that exists once per language already carries its own text: nothing to swap
    var dict = document.documentElement.getAttribute("data-page-lang") ? {} : (lang === "lb" ? LB : EN);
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
    if (window.vkClubLabel) window.vkClubLabel();
    if (!document.documentElement.getAttribute("data-page-lang")) {
      try { localStorage.setItem("vking-lang", lang); } catch (e) { /* private window: fine */ }
    }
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
      label.textContent = RT[lang].out;
      return;
    }
    document.getElementById("cd-d").textContent = Math.floor(left / 86400);
    document.getElementById("cd-h").textContent = two(Math.floor(left % 86400 / 3600));
    document.getElementById("cd-m").textContent = two(Math.floor(left % 3600 / 60));
    document.getElementById("cd-s").textContent = two(left % 60);
    label.textContent = RT[lang].kick;   // without the script the label gives the date instead
    clock.hidden = false;
  }
  setInterval(countdown, 1000);

  remember();
  // Pages that exist once per language (the home page, the news) say which they are with
  // data-page-lang on <html>, and data-lang-en / data-lang-lb give the address of the other
  // language. There the buttons go to that page: search engines can then read each language.
  // Pages without it (the privacy note) swap their text in place, as before.
  var fixed = document.documentElement.getAttribute("data-page-lang");
  if (fixed) {
    setLang(fixed);
    each(".lang button", function (b) {
      b.addEventListener("click", function () {
        var to = b.getAttribute("data-lang");
        if (to === fixed) return;
        var url = document.documentElement.getAttribute("data-lang-" + to) || (to === "en" ? "/" : "/" + to + "/");
        window.location.href = url + (window.location.hash || "");
      });
    });
  } else {
    var start = null;
    try { start = localStorage.getItem("vking-lang"); } catch (e) { /* ignore */ }
    if (!start) start = (navigator.language || "").toLowerCase().indexOf("lb") === 0 ? "lb" : "en";
    setLang(start);
    each(".lang button", function (b) {
      b.addEventListener("click", function () { setLang(b.getAttribute("data-lang")); });
    });
  }

  // Club picker: every club in the game, as a grid of badges. Tap one to "play as" it.
  (function () {
    var grid = document.getElementById("club-grid"), clubs = window.VK_CLUBS;
    if (!grid || !clubs) return;
    var badge = document.getElementById("picked-badge"), nameEl = document.getElementById("picked-name");
    var search = document.getElementById("club-search"), none = document.getElementById("club-none");
    var buttons = [], current = 0, lastFill = "";
    var cta = document.getElementById("picked-cta"), msg = document.querySelector("#contact-form textarea");
    function nice(n) { return n.toLowerCase().replace(/(^|[\s\/\-'])([a-zà-ÿ])/g, function (m, a, b) { return a + b.toUpperCase(); }); }
    function label() {
      if (!cta) return;
      var n = nice(clubs[current].n);
      cta.textContent = RT[lang].cta.replace("%s", n);
    }
    window.vkClubLabel = label;
    if (cta) cta.addEventListener("click", function () {
      if (!msg) return;
      var n = nice(clubs[current].n);
      var text = RT[lang].msg.replace("%s", n);
      if (!msg.value || msg.value === lastFill) { msg.value = text; lastFill = text; }
    });

    function art(c, lazy) {
      if (c.b) {
        var im = document.createElement("img");
        im.src = "/assets/clubs/" + c.b; im.alt = ""; im.width = 128; im.height = 128;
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
      current = i; label();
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

  // Launch news sign-up: one email field and a consent box, sent like the contact form.
  (function () {
    var nf = document.getElementById("notify-form");
    if (!nf || !window.fetch) return;
    var nnote = nf.querySelector(".note"), nbtn = nf.querySelector("button[type=submit]");
    nf.addEventListener("submit", function (ev) {
      ev.preventDefault();
      nbtn.disabled = true;
      fetch(nf.action, { method: "POST", body: new FormData(nf), headers: { "Accept": "application/json" } })
        .then(function (r) {
          nnote.hidden = false;
          if (r.ok) { nnote.className = "note ok"; nnote.textContent = nf.getAttribute("data-ok"); nf.reset(); }
          else { nnote.className = "note bad"; nnote.textContent = nf.getAttribute("data-bad"); }
        })
        .catch(function () { nnote.hidden = false; nnote.className = "note bad"; nnote.textContent = nf.getAttribute("data-bad"); })
        .then(function () { nbtn.disabled = false; });
    });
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
