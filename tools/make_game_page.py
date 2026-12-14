#!/usr/bin/env python3
"""Builds the Demigods 2027 game page in the four languages: /demigods.html, /lb/, /fr/, /de/.
Edit the text here and run it again; it rewrites the four files."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://vkingstudios.com"
LANGS = ["en", "lb", "fr", "de"]


def url(lang):
    return SITE + ("/demigods.html" if lang == "en" else "/%s/demigods.html" % lang)


def home(lang):
    return "/" if lang == "en" else "/%s/" % lang


T = {
 "en": {
  "title": "Demigods 2027: arcade football where you play as yourself | VKing Studios",
  "desc": "Demigods 2027 is arcade football for the clubhouse TV: play as yourself, at your own club, with your real friends, then take on the gods of Greek myth. Watch it in action.",
  "nav": ["Home", "The game", "Contact"], "privacy": "Privacy and legal",
  "dateline": "A VKing Studios game",
  "lead": "Arcade football for the clubhouse TV. Play as yourself, at your own club, with your real friends. Then the gods of Greek myth turn up.",
  "cap1": "Real gameplay: Junglinster on Mount Olympus, with the gods watching from their thrones. Shirt numbers instead of names.",
  "h_feat": "What's in the game",
  "feat": [
    ["As yourself", "A pixel you, with your first name and your own trading card."],
    ["At your club", "Your badge, your colours, your ground. 80 Luxembourg clubs are in the game."],
    ["Two players, one screen", "Play together on the same team, or against each other."],
    ["Arena of the Gods", "The Minotaur, the Hydra, the Cyclopes, and finally the Olympians themselves."],
    ["A gift from the gods", "Every player carries one power from Greek myth, ready at the touch of a button."],
    ["Lëtzebuergesch first", "The whole game speaks Luxembourgish, with English one button away."],
  ],
  "h_facts": "At a glance",
  "facts": [
    ["Players", "One or two, on one screen, with game controllers."],
    ["For", "Children from about 8 to 13, and their parents and coaches."],
    ["Runs on", "A Windows laptop or PC, plugged into the TV with an HDMI cable. A version for TV sticks is planned."],
    ["Safe", "First names and pixel characters only. No photos, no adverts, no chat, no online play."],
    ["Made by", "Viktor, aged 10, who came up with it and designs it, and his dad, who builds it with him."],
  ],
  "h_wc": "Wanter Cup 2027",
  "wc_lead": "The game's first public outing, at FC Jeunesse Junglinster's indoor tournament for U11 Poussins and U13 Minimes teams.",
  "wc_p": "At the tournament the game has its own Wanter Cup edition: the hall in Junglinster, the tournament's teams, and an opening show before every game, presented by the tournament's main sponsor, Sopi Concept. A TV and two controllers will be set up by the hall, and anyone can walk up and play a match.",
  "cap2": "The Wanter Cup opening and a match in the hall, as they look in the game.",
  "wc_facts": [
    ["When", "Saturday 9 and Sunday 10 January 2027. It starts on Saturday at 13:30."],
    ["Where", "Centre polyvalent Gaston Stein, Junglinster."],
    ["Teams", "FC Jeunesse Junglinster (two teams), FC Kehlen, FC Etzella Ettelbruck, USAG Uckange, SV Eintracht Trier 05, Entente 2B and Racing FC Union Luxembourg."],
  ],
  "wc_more": "Read about the launch",
  "h_club": "Your club in the game",
  "club_p": "Clubs can have Demigods 2027 on their own clubhouse TV, with their badge, colours and teams.",
  "club_btn": "Get your club in", "contact_btn": "Get in touch",
  "news": "/news/wanter-cup-launch.html", "clubs": "/clubs.html",
  "alt1": "A match on Mount Olympus in Demigods 2027, with the gods watching from their thrones",
  "alt2": "The Wanter Cup opening show in Demigods 2027",
  "vname1": "Demigods 2027 gameplay: Mount Olympus",
  "vname2": "Demigods 2027: the Wanter Cup opening",
  "home_btn": "See it in action",
 },
 "lb": {
  "title": "Demigods 2027: Arcade-Fussball, an deem s du als du selwer spills | VKing Studios",
  "desc": "Demigods 2027 ass Arcade-Fussball fir den Tëlee an der Buvette: spill als du selwer, an dengem eegene Veräin, mat dengen echte Frënn, an da géint d'Gëtter aus de griichesche Mythen. Kuck et a Bewegung.",
  "nav": ["Haaptsäit", "D'Spill", "Kontakt"], "privacy": "Dateschutz a Rechtleches",
  "dateline": "E Spill vu VKing Studios",
  "lead": "Arcade-Fussball fir den Tëlee an der Buvette. Spill als du selwer, an dengem eegene Veräin, mat dengen echte Frënn. An da kommen d'Gëtter aus de griichesche Mythen.",
  "cap1": "Richteg aus dem Spill: Jonglënster um Olymp, an d'Gëtter kucken vun hiren Trounen no. Réckennummeren amplaz vun Nimm.",
  "h_feat": "Wat am Spill ass",
  "feat": [
    ["Als du selwer", "E Pixel-Du, mat dengem Virnumm an denger eegener Spillerkaart."],
    ["An dengem Veräin", "Däi Logo, deng Faarwen, däin Terrain. 80 Lëtzebuerger Veräiner sinn am Spill."],
    ["Zwee Spiller, ee Schierm", "Spillt zesummen an der selwechter Equipe, oder géinteneen."],
    ["D'Arena vun de Gëtter", "De Minotaurus, d'Hydra, d'Zyklopen, a fir de Schluss d'Olympier selwer."],
    ["E Kaddo vun de Gëtter", "All Spiller huet eng Kraaft aus de griichesche Mythen, prett op ee Knäppchendrock."],
    ["Lëtzebuergesch fir d'éischt", "Dat ganzt Spill schwätzt Lëtzebuergesch, an Englesch ass ee Knäppche wäit ewech."],
  ],
  "h_facts": "Op ee Bléck",
  "facts": [
    ["Spiller", "Een oder zwee, op engem Schierm, mat Gamecontrolleren."],
    ["Fir", "Kanner vu ronn 8 bis 13 Joer, an hir Elteren an Trainer."],
    ["Leeft op", "E Windows-Laptop oder PC, mat engem HDMI-Kabel un d'Tëlee ugeschloss. Eng Versioun fir TV-Sticks ass geplangt."],
    ["Sécher", "Just Virnimm a Pixel-Figuren. Keng Fotoen, keng Reklamm, keen Chat, keen Online-Spill."],
    ["Gemaach vum", "Viktor, 10 Joer al, deen d'Iddi hat an et designt, a sengem Papp, deen et mat him baut."],
  ],
  "h_wc": "Wanter Cup 2027",
  "wc_lead": "Dat éischt ëffentlecht Spill, um Hallentournoi vum FC Jeunesse Jonglënster fir U11-Poussins- an U13-Minimes-Equippen.",
  "wc_p": "Um Tournoi huet d'Spill seng eege Wanter-Cup-Editioun: d'Hal zu Jonglënster, d'Equippe vum Tournoi, an eng Eröffnungsshow virun all Match, presentéiert vum Haaptsponsor vum Tournoi, Sopi Concept. Bei der Hal steet en Tëlee mat zwee Controlleren, a jidderee ka laanscht kommen an e Match spillen.",
  "cap2": "D'Wanter-Cup-Eröffnung an e Match an der Hal, sou wéi se am Spill ausgesinn.",
  "wc_facts": [
    ["Wéini", "Samschdeg, 9., a Sonndeg, 10. Januar 2027. Et fänkt e Samschdeg um 13:30 Auer un."],
    ["Wou", "Centre polyvalent Gaston Stein, Jonglënster."],
    ["Equippen", "FC Jeunesse Jonglënster (zwou Equippen), FC Kehlen, FC Etzella Ettelbréck, USAG Uckange, SV Eintracht Trier 05, Entente 2B a Racing FC Union Lëtzebuerg."],
  ],
  "wc_more": "Liest méi iwwer de Start",
  "h_club": "Däi Veräin am Spill",
  "club_p": "Veräiner kënnen Demigods 2027 op hirem eegenen Tëlee an der Buvette hunn, mat hirem Logo, hire Faarwen an hiren Equippen.",
  "club_btn": "Däi Veräin derbäi", "contact_btn": "Schreif eis",
  "news": "/lb/news/wanter-cup-launch.html", "clubs": "/lb/clubs.html",
  "alt1": "E Match um Olymp an Demigods 2027, an d'Gëtter kucken vun hiren Trounen no",
  "alt2": "D'Wanter-Cup-Eröffnungsshow an Demigods 2027",
  "vname1": "Demigods 2027 am Spill: den Olymp",
  "vname2": "Demigods 2027: d'Wanter-Cup-Eröffnung",
  "home_btn": "Kuck et a Bewegung",
 },
 "fr": {
  "title": "Demigods 2027 : le foot arcade où tu joues en tant que toi-même | VKing Studios",
  "desc": "Demigods 2027, c'est du foot arcade pour la télé du club-house : joue en tant que toi-même, dans ton propre club, avec tes vrais amis, puis affronte les dieux de la mythologie grecque. Regarde-le en action.",
  "nav": ["Accueil", "Le jeu", "Contact"], "privacy": "Confidentialité et mentions légales",
  "dateline": "Un jeu VKing Studios",
  "lead": "Du foot arcade pour la télé du club-house. Joue en tant que toi-même, dans ton propre club, avec tes vrais amis. Puis les dieux de la mythologie grecque débarquent.",
  "cap1": "Extrait réel du jeu : Junglinster sur le mont Olympe, sous le regard des dieux sur leurs trônes. Des numéros de maillot à la place des prénoms.",
  "h_feat": "Ce qu'il y a dans le jeu",
  "feat": [
    ["Toi-même", "Un toi en pixels, avec ton prénom et ta propre carte de joueur."],
    ["Dans ton club", "Ton écusson, tes couleurs, ton terrain. 80 clubs luxembourgeois sont dans le jeu."],
    ["Deux joueurs, un écran", "Jouez ensemble dans la même équipe, ou l'un contre l'autre."],
    ["L'Arène des dieux", "Le Minotaure, l'Hydre, les Cyclopes, et pour finir les Olympiens eux-mêmes."],
    ["Un don des dieux", "Chaque joueur porte un pouvoir de la mythologie grecque, prêt d'une simple touche."],
    ["Le luxembourgeois d'abord", "Tout le jeu parle luxembourgeois, et l'anglais est à une touche."],
  ],
  "h_facts": "En bref",
  "facts": [
    ["Joueurs", "Un ou deux, sur un seul écran, avec des manettes."],
    ["Pour", "Les enfants d'environ 8 à 13 ans, leurs parents et leurs entraîneurs."],
    ["Fonctionne sur", "Un ordinateur portable ou PC sous Windows, branché à la télé avec un câble HDMI. Une version pour clés TV est prévue."],
    ["Sûr", "Uniquement des prénoms et des personnages en pixels. Pas de photos, pas de publicité, pas de chat, pas de jeu en ligne."],
    ["Créé par", "Viktor, 10 ans, qui en a eu l'idée et le conçoit, et son papa, qui le construit avec lui."],
  ],
  "h_wc": "Wanter Cup 2027",
  "wc_lead": "La première sortie publique du jeu, au tournoi en salle du FC Jeunesse Junglinster pour les équipes U11 Poussins et U13 Minimes.",
  "wc_p": "Au tournoi, le jeu a sa propre édition Wanter Cup : la salle de Junglinster, les équipes du tournoi, et un show d'ouverture avant chaque match, présenté par le sponsor principal du tournoi, Sopi Concept. Une télé et deux manettes seront installées près de la salle, et tout le monde peut venir jouer un match.",
  "cap2": "L'ouverture de la Wanter Cup et un match dans la salle, tels qu'ils apparaissent dans le jeu.",
  "wc_facts": [
    ["Quand", "Samedi 9 et dimanche 10 janvier 2027. Il commence le samedi à 13h30."],
    ["Où", "Centre polyvalent Gaston Stein, Junglinster."],
    ["Équipes", "FC Jeunesse Junglinster (deux équipes), FC Kehlen, FC Etzella Ettelbruck, USAG Uckange, SV Eintracht Trier 05, Entente 2B et Racing FC Union Luxembourg."],
  ],
  "wc_more": "En savoir plus sur le lancement",
  "h_club": "Ton club dans le jeu",
  "club_p": "Les clubs peuvent avoir Demigods 2027 sur la télé de leur club-house, avec leur écusson, leurs couleurs et leurs équipes.",
  "club_btn": "Inscrire ton club", "contact_btn": "Nous contacter",
  "news": "/fr/news/wanter-cup-launch.html", "clubs": "/fr/clubs.html",
  "alt1": "Un match sur le mont Olympe dans Demigods 2027, sous le regard des dieux sur leurs trônes",
  "alt2": "Le show d'ouverture de la Wanter Cup dans Demigods 2027",
  "vname1": "Demigods 2027 en jeu : le mont Olympe",
  "vname2": "Demigods 2027 : l'ouverture de la Wanter Cup",
  "home_btn": "Le voir en action",
 },
 "de": {
  "title": "Demigods 2027: Arcade-Fußball, in dem du als du selbst spielst | VKing Studios",
  "desc": "Demigods 2027 ist Arcade-Fußball für den Fernseher im Vereinsheim: Spiel als du selbst, in deinem eigenen Verein, mit deinen echten Freunden, und dann gegen die Götter der griechischen Sagen. Sieh es in Aktion.",
  "nav": ["Startseite", "Das Spiel", "Kontakt"], "privacy": "Datenschutz und Rechtliches",
  "dateline": "Ein Spiel von VKing Studios",
  "lead": "Arcade-Fußball für den Fernseher im Vereinsheim. Spiel als du selbst, in deinem eigenen Verein, mit deinen echten Freunden. Dann tauchen die Götter der griechischen Sagen auf.",
  "cap1": "Echte Spielszene: Junglinster auf dem Olymp, die Götter schauen von ihren Thronen zu. Rückennummern statt Namen.",
  "h_feat": "Was im Spiel steckt",
  "feat": [
    ["Als du selbst", "Ein Pixel-Du, mit deinem Vornamen und deiner eigenen Spielerkarte."],
    ["In deinem Verein", "Dein Wappen, deine Farben, dein Platz. 80 luxemburgische Vereine sind im Spiel."],
    ["Zwei Spieler, ein Bildschirm", "Spielt zusammen in derselben Mannschaft oder gegeneinander."],
    ["Die Arena der Götter", "Der Minotaurus, die Hydra, die Zyklopen und zum Schluss die Olympier selbst."],
    ["Ein Geschenk der Götter", "Jeder Spieler trägt eine Kraft aus den griechischen Sagen, auf Knopfdruck bereit."],
    ["Luxemburgisch zuerst", "Das ganze Spiel spricht Luxemburgisch, Englisch ist nur einen Knopf entfernt."],
  ],
  "h_facts": "Auf einen Blick",
  "facts": [
    ["Spieler", "Einer oder zwei, an einem Bildschirm, mit Gamecontrollern."],
    ["Für", "Kinder von etwa 8 bis 13 Jahren, ihre Eltern und Trainer."],
    ["Läuft auf", "Ein Windows-Laptop oder PC, per HDMI-Kabel an den Fernseher angeschlossen. Eine Version für TV-Sticks ist geplant."],
    ["Sicher", "Nur Vornamen und Pixel-Figuren. Keine Fotos, keine Werbung, kein Chat, kein Online-Spiel."],
    ["Gemacht von", "Viktor, 10 Jahre alt, der die Idee hatte und es gestaltet, und seinem Papa, der es mit ihm baut."],
  ],
  "h_wc": "Wanter Cup 2027",
  "wc_lead": "Der erste öffentliche Auftritt des Spiels, beim Hallenturnier des FC Jeunesse Junglinster für U11-Poussins- und U13-Minimes-Mannschaften.",
  "wc_p": "Beim Turnier hat das Spiel seine eigene Wanter-Cup-Ausgabe: die Halle in Junglinster, die Mannschaften des Turniers und eine Eröffnungsshow vor jedem Spiel, präsentiert vom Hauptsponsor des Turniers, Sopi Concept. Neben der Halle stehen ein Fernseher und zwei Controller, und jeder kann vorbeikommen und ein Spiel spielen.",
  "cap2": "Die Wanter-Cup-Eröffnung und ein Spiel in der Halle, so wie sie im Spiel aussehen.",
  "wc_facts": [
    ["Wann", "Samstag, 9., und Sonntag, 10. Januar 2027. Es beginnt am Samstag um 13:30 Uhr."],
    ["Wo", "Centre polyvalent Gaston Stein, Junglinster."],
    ["Mannschaften", "FC Jeunesse Junglinster (zwei Mannschaften), FC Kehlen, FC Etzella Ettelbruck, USAG Uckange, SV Eintracht Trier 05, Entente 2B und Racing FC Union Luxemburg."],
  ],
  "wc_more": "Mehr zum Start lesen",
  "h_club": "Dein Verein im Spiel",
  "club_p": "Vereine können Demigods 2027 auf dem eigenen Fernseher im Vereinsheim haben, mit ihrem Wappen, ihren Farben und ihren Mannschaften.",
  "club_btn": "Deinen Verein eintragen", "contact_btn": "Kontakt aufnehmen",
  "news": "/de/news/wanter-cup-launch.html", "clubs": "/de/clubs.html",
  "alt1": "Ein Spiel auf dem Olymp in Demigods 2027, die Götter schauen von ihren Thronen zu",
  "alt2": "Die Wanter-Cup-Eröffnungsshow in Demigods 2027",
  "vname1": "Demigods 2027 im Spiel: der Olymp",
  "vname2": "Demigods 2027: die Wanter-Cup-Eröffnung",
  "home_btn": "In Aktion ansehen",
 },
}


def ld(lang, t):
    video = lambda name, desc, f: {"@type": "VideoObject", "name": name, "description": desc,
        "thumbnailUrl": SITE + "/assets/clips/%s.jpg" % f, "contentUrl": SITE + "/assets/clips/%s.mp4" % f,
        "uploadDate": "2026-12-09T12:00:00+01:00", "duration": "PT15S"}
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "VideoGame", "@id": SITE + "/demigods.html#game", "name": "Demigods 2027", "url": url(lang),
         "genre": "Arcade football", "gamePlatform": "Windows", "inLanguage": ["lb", "en"],
         "playMode": ["SinglePlayer", "CoOp", "MultiPlayer"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 2},
         "image": SITE + "/assets/clips/demigods-gods.jpg", "description": t["desc"],
         "author": {"@type": "Organization", "@id": SITE + "/#studio", "name": "VKing Studios", "url": SITE + "/"},
         "trailer": video(t["vname1"], t["cap1"], "demigods-gods")},
        video(t["vname2"], t["cap2"], "demigods-wanter"),
        {"@type": "Event", "name": "Wanter Cup 2027", "startDate": "2027-01-09T13:30:00+01:00", "endDate": "2027-01-10",
         "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
         "description": t["wc_lead"], "image": SITE + "/assets/clips/wanter-hall.jpg",
         "organizer": {"@type": "SportsOrganization", "name": "FC Jeunesse Junglinster", "url": "https://fcjj.lu/"},
         "performer": {"@type": "SportsTeam", "name": "FC Jeunesse Junglinster youth teams", "sport": "Football"},
         "isAccessibleForFree": True,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "availability": "https://schema.org/InStock",
                    "validFrom": "2026-12-06", "url": SITE + "/news/wanter-cup-launch.html"},
         "location": {"@type": "Place", "name": "Centre polyvalent Gaston Stein",
                      "address": {"@type": "PostalAddress", "addressLocality": "Junglinster", "addressCountry": "LU"}}},
    ]}


def page(lang):
    t = T[lang]
    alts = " ".join('data-lang-%s="%s"' % (o, url(o)[len(SITE):]) for o in LANGS if o != lang)
    links = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (o, url(o)) for o in LANGS)
    feat = "\n".join('      <div class="point"><h3>%s</h3><p>%s</p></div>' % (h, p) for h, p in t["feat"])
    facts = "\n".join("    <li><b>%s</b> %s</li>" % (h, p) for h, p in t["facts"])
    wcf = "\n".join("    <li><b>%s</b> %s</li>" % (h, p) for h, p in t["wc_facts"])
    h = home(lang)
    lb = '<button type="button" data-lang="%s" aria-pressed="%s">%s</button>'
    langs = "\n      ".join(lb % (o, "true" if o == lang else "false", o.upper()) for o in ["lb", "fr", "de", "en"])
    return f"""<!DOCTYPE html>
<html lang="{lang}" data-page-lang="{lang}" {alts}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta property="og:title" content="Demigods 2027 | VKing Studios">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="{SITE}/assets/clips/demigods-gods.jpg">
<meta property="og:video" content="{SITE}/assets/clips/demigods-gods.mp4">
<meta property="og:type" content="website">
<meta property="og:url" content="{url(lang)}">
<meta property="og:site_name" content="VKing Studios">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1b2e">
<link rel="canonical" href="{url(lang)}">
{links}
<link rel="alternate" hreflang="x-default" href="{url("en")}">
<script type="application/ld+json">{json.dumps(ld(lang, t), ensure_ascii=False)}</script>
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/icon-180.png">
<link rel="stylesheet" href="/style.css">
</head>
<body>

<header class="top">
  <div class="wrap">
    <a class="brand" href="{h}"><img src="/assets/logo.png" alt="VKing Studios" width="450" height="160"></a>
    <nav aria-label="Main">
      <a href="{h}">{t["nav"][0]}</a>
      <a href="{url(lang)[len(SITE):]}" aria-current="page">{t["nav"][1]}</a>
      <a href="{h}#contact">{t["nav"][2]}</a>
    </nav>
    <div class="lang" role="group" aria-label="Language">
      {langs}
    </div>
  </div>
</header>

<main class="wrap page article game-page">
  <p class="dateline">{t["dateline"]}</p>
  <h1>Demigods <span>2027</span></h1>
  <p class="lead">{t["lead"]}</p>
  <figure class="clip">
    <video autoplay muted loop playsinline preload="metadata" poster="/assets/clips/demigods-gods.jpg" width="960" height="540" aria-label="{t["alt1"]}">
      <source src="/assets/clips/demigods-gods.mp4" type="video/mp4">
      <img src="/assets/clips/demigods-gods.jpg" alt="{t["alt1"]}" width="960" height="540">
    </video>
    <figcaption>{t["cap1"]}</figcaption>
  </figure>

  <h2>{t["h_feat"]}</h2>
  <div class="points">
{feat}
  </div>

  <h2>{t["h_facts"]}</h2>
  <ul class="facts">
{facts}
  </ul>

  <section class="wc-block" id="wanter-cup">
    <h2>{t["h_wc"]}</h2>
    <p class="wc-lead">{t["wc_lead"]}</p>
    <figure class="clip">
      <video autoplay muted loop playsinline preload="metadata" poster="/assets/clips/demigods-wanter.jpg" width="960" height="540" aria-label="{t["alt2"]}">
        <source src="/assets/clips/demigods-wanter.mp4" type="video/mp4">
        <img src="/assets/clips/demigods-wanter.jpg" alt="{t["alt2"]}" width="960" height="540">
      </video>
      <figcaption>{t["cap2"]}</figcaption>
    </figure>
    <p>{t["wc_p"]}</p>
    <ul class="facts">
{wcf}
    </ul>
    <p><a class="btn ghost" href="{t["news"]}">{t["wc_more"]}</a></p>
  </section>

  <h2>{t["h_club"]}</h2>
  <p>{t["club_p"]}</p>
  <p><a class="btn" href="{t["clubs"]}">{t["club_btn"]}</a> &nbsp; <a class="btn ghost" href="{h}#contact">{t["contact_btn"]}</a></p>
</main>

<footer>
  <div class="wrap">
    <span>&copy; 2026 VKing Studios, Luxembourg</span>
    <span><a href="/privacy.html">{t["privacy"]}</a></span>
  </div>
</footer>

<script src="/site.js"></script>
</body>
</html>
"""


for lang in LANGS:
    path = os.path.join(ROOT, "demigods.html" if lang == "en" else os.path.join(lang, "demigods.html"))
    with open(path, "w", encoding="utf-8") as f:
        f.write(page(lang))
    print("wrote", path)
