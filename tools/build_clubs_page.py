"""Builds the "Get your club in" page in four languages: clubs.html, lb/clubs.html,
fr/clubs.html, de/clubs.html.

    python3 tools/build_clubs_page.py
"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
U = "https://vkingstudios.com"
LANGS = ["en", "lb", "fr", "de"]

T = {
 "en": dict(title="Get your club into Demigods 2027 | VKing Studios", desc="How a football club gets into Demigods 2027: download the club sheet, fill in your teams, first names and sponsors, and send it back. First names only, no photos or birthdays.",
  eyebrow="For clubs", h1="Get your club <span>in the game</span>",
  lead="Demigods 2027 is set up club by club. You tell us about your club on one sheet, and we build your club's copy of the game: your badge, your colours, your teams and your players' first names.",
  s1="1. Download the club sheet", p1="A small spreadsheet that opens in Excel, Numbers, LibreOffice or Google Sheets.", dl="Download the club sheet",
  s2="2. Fill in the yellow cells", p2="Your club's name, colours and ground. Your teams by age group. Your players' first names and shirt numbers, and how each one looks in the game. Your sponsors' names for the pitch-side boards.",
  s3="3. Send it back", p3="Write to us through the contact form. We reply by email, and you send the sheet back as an attachment. We then set up the game and tell you when it is ready.", contact="Write to us",
  h_data="What we ask for, and what we never ask for",
  d1="<b>We ask for:</b> first names, shirt numbers, positions and a simple look (hair, skin tone) for the pixel character.",
  d2="<b>We never ask for:</b> surnames, dates of birth, photos, addresses, phone numbers or email addresses of children.",
  d3="<b>Who decides:</b> the club fills in the sheet and confirms that the parents or guardians agree.",
  d4="<b>Where it goes:</b> into your club's copy of the game. Players' names are not published on this website.",
  d5="<b>Changing your mind:</b> ask us at any time to correct or remove what you sent.",
  nav_home="Home", nav_game="The game", nav_contact="Contact", privacy="Privacy and legal"),
 "lb": dict(title="Bréng däi Veräin an Demigods 2027 | VKing Studios", desc="Wéi e Fussballveräin an Demigods 2027 kënnt: d'Veräinsblat eroflueden, Equippen, Virnimm a Sponsoren ausfëllen an zréckschécken. Nëmme Virnimm, keng Fotoen oder Gebuertsdeeg.",
  eyebrow="Fir Veräiner", h1="Bréngt Äre Veräin <span>an d'Spill</span>",
  lead="Demigods 2027 gëtt Veräin fir Veräin ageriicht. Dir sot eis op engem Blat, wéi Äre Veräin ausgesäit, a mir bauen d'Spill fir Äre Veräin: Äre Badge, Är Faarwen, Är Equippen an d'Virnimm vun Äre Spiller.",
  s1="1. D'Veräinsblat eroflueden", p1="Eng kleng Tabell, déi an Excel, Numbers, LibreOffice oder Google Sheets opgeet.", dl="D'Veräinsblat eroflueden",
  s2="2. Déi giel Zellen ausfëllen", p2="Den Numm, d'Faarwen an den Terrain vun Ärem Veräin. Är Equippen no Alterskategorie. D'Virnimm an d'Trikotsnummere vun Äre Spiller, a wéi jidderee am Spill ausgesäit. D'Nimm vun Äre Sponsore fir d'Banden um Terrain.",
  s3="3. Zréckschécken", p3="Schreift eis iwwer de Kontaktformulaire. Mir äntwere per E-Mail, an Dir schéckt d'Blat als Unhang zréck. Dono riichte mir d'Spill an a soen Iech Bescheed, wann et fäerdeg ass.", contact="Schreift eis",
  h_data="Wat mir froen, a wat mir ni froen",
  d1="<b>Mir froen:</b> Virnimm, Trikotsnummeren, Positiounen an en einfacht Ausgesinn (Hoer, Hautfaarf) fir d'Pixel-Figur.",
  d2="<b>Mir froen ni:</b> Familljennimm, Gebuertsdatumer, Fotoen, Adressen, Telefonsnummeren oder E-Mail-Adresse vu Kanner.",
  d3="<b>Wien decidéiert:</b> de Veräin fëllt d'Blat aus a bestätegt, datt d'Elteren averstane sinn.",
  d4="<b>Wou et hikënnt:</b> an d'Spill vun Ärem Veräin. D'Nimm vun de Spiller ginn net op dësem Site verëffentlecht.",
  d5="<b>Wann Dir Iech ëmdecidéiert:</b> frot eis zu all Moment, dat ze korrigéieren oder ze läschen, wat Dir geschéckt hutt.",
  nav_home="Haaptsäit", nav_game="D'Spill", nav_contact="Kontakt", privacy="Dateschutz a Rechtleches"),
 "fr": dict(title="Faites entrer votre club dans Demigods 2027 | VKing Studios", desc="Comment un club de football entre dans Demigods 2027 : téléchargez la fiche du club, indiquez vos équipes, les prénoms et vos sponsors, puis renvoyez-la. Uniquement des prénoms, ni photos ni dates de naissance.",
  eyebrow="Pour les clubs", h1="Faites entrer votre club <span>dans le jeu</span>",
  lead="Demigods 2027 est préparé club par club. Vous nous décrivez votre club sur une fiche, et nous réalisons la version du jeu de votre club : votre écusson, vos couleurs, vos équipes et les prénoms de vos joueurs.",
  s1="1. Téléchargez la fiche du club", p1="Un petit tableur qui s'ouvre dans Excel, Numbers, LibreOffice ou Google Sheets.", dl="Télécharger la fiche du club",
  s2="2. Remplissez les cellules jaunes", p2="Le nom, les couleurs et le terrain de votre club. Vos équipes par catégorie d'âge. Les prénoms et numéros de maillot de vos joueurs, et l'apparence de chacun dans le jeu. Les noms de vos sponsors pour les panneaux au bord du terrain.",
  s3="3. Renvoyez-la", p3="Écrivez-nous via le formulaire de contact. Nous répondons par e-mail, et vous renvoyez la fiche en pièce jointe. Nous préparons ensuite le jeu et vous prévenons quand il est prêt.", contact="Écrivez-nous",
  h_data="Ce que nous demandons, et ce que nous ne demandons jamais",
  d1="<b>Nous demandons :</b> les prénoms, les numéros de maillot, les postes et une apparence simple (cheveux, teint) pour le personnage en pixels.",
  d2="<b>Nous ne demandons jamais :</b> noms de famille, dates de naissance, photos, adresses, numéros de téléphone ou adresses e-mail d'enfants.",
  d3="<b>Qui décide :</b> le club remplit la fiche et confirme que les parents ou tuteurs sont d'accord.",
  d4="<b>Où cela va :</b> dans la version du jeu de votre club. Les noms des joueurs ne sont pas publiés sur ce site.",
  d5="<b>Si vous changez d'avis :</b> demandez-nous à tout moment de corriger ou de supprimer ce que vous avez envoyé.",
  nav_home="Accueil", nav_game="Le jeu", nav_contact="Contact", privacy="Confidentialité et mentions légales"),
 "de": dict(title="Bringt euren Verein in Demigods 2027 | VKing Studios", desc="So kommt ein Fußballverein in Demigods 2027: Vereinsbogen herunterladen, Mannschaften, Vornamen und Sponsoren eintragen und zurückschicken. Nur Vornamen, keine Fotos oder Geburtsdaten.",
  eyebrow="Für Vereine", h1="Bringt euren Verein <span>ins Spiel</span>",
  lead="Demigods 2027 wird Verein für Verein eingerichtet. Ihr beschreibt euren Verein auf einem Bogen, und wir bauen das Spiel für euren Verein: euer Wappen, eure Farben, eure Mannschaften und die Vornamen eurer Spieler.",
  s1="1. Vereinsbogen herunterladen", p1="Eine kleine Tabelle, die sich in Excel, Numbers, LibreOffice oder Google Sheets öffnen lässt.", dl="Vereinsbogen herunterladen",
  s2="2. Die gelben Zellen ausfüllen", p2="Name, Farben und Platz eures Vereins. Eure Mannschaften nach Altersklasse. Die Vornamen und Rückennummern eurer Spieler und wie jeder im Spiel aussieht. Die Namen eurer Sponsoren für die Banden.",
  s3="3. Zurückschicken", p3="Schreibt uns über das Kontaktformular. Wir antworten per E-Mail, und ihr schickt den Bogen als Anhang zurück. Dann richten wir das Spiel ein und melden uns, wenn es fertig ist.", contact="Schreibt uns",
  h_data="Wonach wir fragen, und wonach wir nie fragen",
  d1="<b>Wir fragen nach:</b> Vornamen, Rückennummern, Positionen und einem einfachen Aussehen (Haare, Hautton) für die Pixelfigur.",
  d2="<b>Wir fragen nie nach:</b> Nachnamen, Geburtsdaten, Fotos, Adressen, Telefonnummern oder E-Mail-Adressen von Kindern.",
  d3="<b>Wer entscheidet:</b> Der Verein füllt den Bogen aus und bestätigt, dass die Eltern oder Erziehungsberechtigten einverstanden sind.",
  d4="<b>Wohin es geht:</b> in das Spiel eures Vereins. Die Namen der Spieler werden auf dieser Website nicht veröffentlicht.",
  d5="<b>Wenn ihr es euch anders überlegt:</b> Bittet uns jederzeit, zu korrigieren oder zu löschen, was ihr geschickt habt.",
  nav_home="Startseite", nav_game="Das Spiel", nav_contact="Kontakt", privacy="Datenschutz und Rechtliches"),
}


def url(lang, path):
    return ("" if lang == "en" else "/" + lang) + path


for lang, t in T.items():
    home = url(lang, "/")
    alts = "\n".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, U, url(l, "/clubs.html")) for l in LANGS)
    attrs = " ".join('data-lang-%s="%s"' % (l, url(l, "/clubs.html")) for l in LANGS if l != lang)
    buttons = "\n".join('      <button type="button" data-lang="%s" aria-pressed="%s">%s</button>' % (l, "true" if l == lang else "false", l.upper()) for l in ["lb", "fr", "de", "en"])
    html = f'''<!DOCTYPE html>
<html lang="{lang}" data-page-lang="{lang}" {attrs}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["title"].split(" | ")[0]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="{U}/assets/share-viktor.jpg">
<meta property="og:type" content="website">
<meta property="og:url" content="{U}{url(lang, "/clubs.html")}">
<meta property="og:site_name" content="VKing Studios">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1b2e">
<link rel="canonical" href="{U}{url(lang, "/clubs.html")}">
{alts}
<link rel="alternate" hreflang="x-default" href="{U}/clubs.html">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/icon-180.png">
<link rel="stylesheet" href="/style.css">
</head>
<body>

<header class="top">
  <div class="wrap">
    <a class="brand" href="{home}"><img src="/assets/logo.png" alt="VKing Studios" width="450" height="160"></a>
    <nav aria-label="Main">
      <a href="{home}">{t["nav_home"]}</a>
      <a href="{home}#game">{t["nav_game"]}</a>
      <a href="{home}#contact">{t["nav_contact"]}</a>
    </nav>
    <div class="lang" role="group" aria-label="Language">
{buttons}
    </div>
  </div>
</header>

<main class="wrap page article">
  <p class="dateline">{t["eyebrow"]}</p>
  <h1>{t["h1"]}</h1>
  <p class="lead">{t["lead"]}</p>
  <h2>{t["s1"]}</h2>
  <p>{t["p1"]}</p>
  <p><a class="btn" href="/assets/sheets/demigods-club-sheet-{lang}.xlsx">{t["dl"]}</a></p>
  <h2>{t["s2"]}</h2>
  <p>{t["p2"]}</p>
  <h2>{t["s3"]}</h2>
  <p>{t["p3"]}</p>
  <p><a class="btn ghost" href="{home}#contact">{t["contact"]}</a></p>
  <h2>{t["h_data"]}</h2>
  <ul class="facts">
    <li>{t["d1"]}</li>
    <li>{t["d2"]}</li>
    <li>{t["d3"]}</li>
    <li>{t["d4"]}</li>
    <li>{t["d5"]}</li>
  </ul>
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
'''
    out = root / (url(lang, "/clubs.html").lstrip("/"))
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("written", out.relative_to(root))
