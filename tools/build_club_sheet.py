"""Builds the club sheet a club fills in to get into Demigods 2027, in four languages:
assets/sheets/demigods-club-sheet-{en,lb,fr,de}.xlsx

    python3 tools/build_club_sheet.py

The sheet asks for as little as the game needs: first names and shirt numbers, never surnames,
birthdays, photos or contact details of children.
"""
import pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

root = pathlib.Path(__file__).resolve().parent.parent
NAVY, GOLD, FILL, GREY = "0E1B2E", "E1B43C", "FFF6D6", "6B7A90"
F = "Arial"
thin = Side(style="thin", color="C9CED6")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)

T = {
 "en": dict(tabs=["Read me", "Club", "Teams", "Players", "Sponsors"],
  title="Demigods 2027 · club sheet", sub="Fill in the yellow cells and send the file back to VKing Studios.",
  how=["How to fill it in",
       "1. Only the yellow cells are for you. Grey rows are examples: type over them or delete them.",
       "2. Club: your club's names, colours and ground.",
       "3. Teams: each team you want in the game (up to four per age group).",
       "4. Players: first names and shirt numbers only. Choose the look from the lists.",
       "5. Sponsors: names only, as they should appear on the pitch-side boards. No logos.",
       "6. Save the file and send it back to us by email. Write to us through vkingstudios.com first and we reply with the address."],
  rules=["What we never ask for",
         "No surnames, no dates of birth, no photos, no addresses, phone numbers or email addresses of children.",
         "Please do not add any of these anywhere in this file.",
         "The club confirms on the Club tab that the parents or guardians agree to their child's first name and shirt number appearing in the game."],
  club=[("Club name, as on the scoreboard", "FC Example Town"), ("Short name (3 or 4 letters)", "FCE"), ("Town", "Example Town"),
        ("Name of your ground", "Stade Example"), ("Your cheer or motto (optional)", "Allez Example"),
        ("Main club colour", "red"), ("Second club colour", "white"), ("Home shirt colour", "red"), ("Away shirt colour", "white"),
        ("Goalkeeper shirt colour", "yellow"), ("Contact person at the club (an adult)", "First name Surname"), ("Contact email", "name@club.lu"),
        ("Parents or guardians have agreed to first names and shirt numbers appearing in the game", "yes")],
  club_h=["What we need", "Your answer", "Example"],
  teams_h=["Team name", "Age group", "Boys, girls or mixed", "League or series (if you know it)"],
  teams_ex=["Example Town 1", "U11", "mixed", "Poussins series 5"],
  kinds=["boys", "girls", "mixed"],
  players_h=["Team name (as on the Teams tab)", "First name only", "Shirt number", "Position", "Hair style", "Hair colour", "Skin tone (1 lightest to 5 darkest)", "Stronger foot"],
  players_ex=["Example Town 1", "Alex", 7, "MF", "spiky", "brown", 2, "right"],
  pos=["GK", "DF", "MF", "FW"], hair=["short", "spiky", "curly", "very short", "ponytail", "long"], haircol=["black", "brown", "blond", "red", "grey"], foot=["right", "left", "both"],
  sponsors_h=["Sponsor name, as on the board", "Line under it (optional)"], sponsors_ex=["Bakery Example", "Example Town"],
  yes=["yes", "no"], example="Example"),
 "lb": dict(tabs=["Liest mech", "Veräin", "Equippen", "Spiller", "Sponsoren"],
  title="Demigods 2027 · Veräinsblat", sub="Fëllt déi giel Zellen aus a schéckt de Fichier zréck un VKing Studios.",
  how=["Wéi ausfëllen",
       "1. Nëmmen déi giel Zelle si fir Iech. Gro Zeile si Beispiller: iwwerschreift se oder läscht se.",
       "2. Veräin: d'Nimm, d'Faarwen an den Terrain vun Ärem Veräin.",
       "3. Equippen: all Equipe, déi Dir am Spill wëllt (bis zu véier pro Alterskategorie).",
       "4. Spiller: nëmme Virnimm an Trikotsnummeren. Wielt d'Ausgesinn aus de Lëschten.",
       "5. Sponsoren: nëmmen d'Nimm, sou wéi se op de Banden um Terrain stoe sollen. Keng Logoen.",
       "6. Späichert de Fichier a schéckt en eis per E-Mail zréck. Schreift eis fir d'éischt iwwer vkingstudios.com, mir äntwere mat der Adress."],
  rules=["Wat mir ni froen",
         "Keng Familljennimm, keng Gebuertsdatumer, keng Fotoen, keng Adressen, Telefonsnummeren oder E-Mail-Adresse vu Kanner.",
         "Setzt w.e.g. näischt dovun an dëse Fichier.",
         "De Veräin bestätegt um Blat Veräin, datt d'Elteren averstane sinn, datt de Virnumm an d'Trikotsnummer vun hirem Kand am Spill stinn."],
  club=[("Numm vum Veräin, wéi um Scoreboard", "FC Beispill"), ("Kuerzen Numm (3 oder 4 Buschtawen)", "FCB"), ("Uertschaft", "Beispill"),
        ("Numm vun Ärem Terrain", "Stade Beispill"), ("Äre Sproch oder Motto (fakultativ)", "Allez Beispill"),
        ("Haaptfaarf vum Veräin", "rout"), ("Zweet Faarf vum Veräin", "wäiss"), ("Faarf vum Heemtrikot", "rout"), ("Faarf vum Auswäertstrikot", "wäiss"),
        ("Faarf vum Goalkeeper-Trikot", "giel"), ("Kontaktpersoun am Veräin (en Erwuessenen)", "Virnumm Numm"), ("Kontakt-E-Mail", "numm@verain.lu"),
        ("D'Eltere sinn averstanen, datt Virnimm an Trikotsnummeren am Spill stinn", "jo")],
  club_h=["Wat mir brauchen", "Är Äntwert", "Beispill"],
  teams_h=["Numm vun der Equipe", "Alterskategorie", "Jongen, Meedercher oder gemëscht", "Championnat oder Serie (wann Dir et wësst)"],
  teams_ex=["Beispill 1", "U11", "gemëscht", "Poussins Serie 5"],
  kinds=["Jongen", "Meedercher", "gemëscht"],
  players_h=["Numm vun der Equipe (wéi um Blat Equippen)", "Nëmmen de Virnumm", "Trikotsnummer", "Positioun", "Frisur", "Hoerfaarf", "Hautfaarf (1 am hellsten bis 5 am däischtersten)", "Stäerkere Fouss"],
  players_ex=["Beispill 1", "Alex", 7, "MF", "stacheleg", "brong", 2, "riets"],
  pos=["GK", "DF", "MF", "FW"], hair=["kuerz", "stacheleg", "gekrauselt", "ganz kuerz", "Päerdsschwanz", "laang"], haircol=["schwaarz", "brong", "blond", "rout", "gro"], foot=["riets", "lénks", "béid"],
  sponsors_h=["Numm vum Sponsor, wéi op der Band", "Zeil drënner (fakultativ)"], sponsors_ex=["Bäckerei Beispill", "Beispill"],
  yes=["jo", "nee"], example="Beispill"),
 "fr": dict(tabs=["Lisez-moi", "Club", "Équipes", "Joueurs", "Sponsors"],
  title="Demigods 2027 · fiche du club", sub="Remplissez les cellules jaunes et renvoyez le fichier à VKing Studios.",
  how=["Comment la remplir",
       "1. Seules les cellules jaunes sont pour vous. Les lignes grises sont des exemples : remplacez-les ou supprimez-les.",
       "2. Club : les noms, les couleurs et le terrain de votre club.",
       "3. Équipes : chaque équipe que vous voulez dans le jeu (jusqu'à quatre par catégorie d'âge).",
       "4. Joueurs : prénoms et numéros de maillot uniquement. Choisissez l'apparence dans les listes.",
       "5. Sponsors : les noms seulement, tels qu'ils doivent figurer sur les panneaux au bord du terrain. Pas de logos.",
       "6. Enregistrez le fichier et renvoyez-le-nous par e-mail. Écrivez-nous d'abord via vkingstudios.com, nous répondons avec l'adresse."],
  rules=["Ce que nous ne demandons jamais",
         "Pas de noms de famille, pas de dates de naissance, pas de photos, pas d'adresses, de numéros de téléphone ni d'adresses e-mail d'enfants.",
         "Merci de n'ajouter aucune de ces informations dans ce fichier.",
         "Le club confirme dans l'onglet Club que les parents ou tuteurs acceptent que le prénom et le numéro de maillot de leur enfant figurent dans le jeu."],
  club=[("Nom du club, comme au tableau d'affichage", "FC Exemple"), ("Nom court (3 ou 4 lettres)", "FCE"), ("Localité", "Exemple"),
        ("Nom de votre terrain", "Stade Exemple"), ("Votre cri ou devise (facultatif)", "Allez Exemple"),
        ("Couleur principale du club", "rouge"), ("Deuxième couleur du club", "blanc"), ("Couleur du maillot à domicile", "rouge"), ("Couleur du maillot à l'extérieur", "blanc"),
        ("Couleur du maillot du gardien", "jaune"), ("Personne de contact au club (un adulte)", "Prénom Nom"), ("E-mail de contact", "nom@club.lu"),
        ("Les parents ou tuteurs acceptent que les prénoms et numéros de maillot figurent dans le jeu", "oui")],
  club_h=["Ce qu'il nous faut", "Votre réponse", "Exemple"],
  teams_h=["Nom de l'équipe", "Catégorie d'âge", "Garçons, filles ou mixte", "Championnat ou série (si vous le savez)"],
  teams_ex=["Exemple 1", "U11", "mixte", "Poussins série 5"],
  kinds=["garçons", "filles", "mixte"],
  players_h=["Nom de l'équipe (comme dans l'onglet Équipes)", "Prénom uniquement", "Numéro de maillot", "Poste", "Coiffure", "Couleur des cheveux", "Teint (1 le plus clair à 5 le plus foncé)", "Pied fort"],
  players_ex=["Exemple 1", "Alex", 7, "MF", "en pointes", "brun", 2, "droit"],
  pos=["GK", "DF", "MF", "FW"], hair=["court", "en pointes", "bouclé", "très court", "queue de cheval", "long"], haircol=["noir", "brun", "blond", "roux", "gris"], foot=["droit", "gauche", "les deux"],
  sponsors_h=["Nom du sponsor, comme sur le panneau", "Ligne en dessous (facultatif)"], sponsors_ex=["Boulangerie Exemple", "Exemple"],
  yes=["oui", "non"], example="Exemple"),
 "de": dict(tabs=["Bitte lesen", "Verein", "Mannschaften", "Spieler", "Sponsoren"],
  title="Demigods 2027 · Vereinsbogen", sub="Füllt die gelben Zellen aus und schickt die Datei an VKing Studios zurück.",
  how=["So wird er ausgefüllt",
       "1. Nur die gelben Zellen sind für euch. Graue Zeilen sind Beispiele: überschreibt oder löscht sie.",
       "2. Verein: Namen, Farben und Platz eures Vereins.",
       "3. Mannschaften: jede Mannschaft, die ins Spiel soll (bis zu vier pro Altersklasse).",
       "4. Spieler: nur Vornamen und Rückennummern. Das Aussehen wählt ihr aus den Listen.",
       "5. Sponsoren: nur die Namen, so wie sie auf den Banden stehen sollen. Keine Logos.",
       "6. Speichert die Datei und schickt sie uns per E-Mail zurück. Schreibt uns zuerst über vkingstudios.com, wir antworten mit der Adresse."],
  rules=["Wonach wir nie fragen",
         "Keine Nachnamen, keine Geburtsdaten, keine Fotos, keine Adressen, Telefonnummern oder E-Mail-Adressen von Kindern.",
         "Bitte tragt nichts davon in diese Datei ein.",
         "Der Verein bestätigt im Blatt Verein, dass die Eltern oder Erziehungsberechtigten einverstanden sind, dass Vorname und Rückennummer ihres Kindes im Spiel erscheinen."],
  club=[("Vereinsname, wie auf der Anzeigetafel", "FC Beispielort"), ("Kurzname (3 oder 4 Buchstaben)", "FCB"), ("Ort", "Beispielort"),
        ("Name eures Platzes", "Stade Beispiel"), ("Euer Schlachtruf oder Motto (freiwillig)", "Allez Beispiel"),
        ("Hauptfarbe des Vereins", "rot"), ("Zweite Vereinsfarbe", "weiß"), ("Farbe des Heimtrikots", "rot"), ("Farbe des Auswärtstrikots", "weiß"),
        ("Farbe des Torwarttrikots", "gelb"), ("Ansprechperson im Verein (eine erwachsene Person)", "Vorname Nachname"), ("Kontakt-E-Mail", "name@verein.lu"),
        ("Die Eltern oder Erziehungsberechtigten sind einverstanden, dass Vornamen und Rückennummern im Spiel erscheinen", "ja")],
  club_h=["Was wir brauchen", "Eure Antwort", "Beispiel"],
  teams_h=["Name der Mannschaft", "Altersklasse", "Jungen, Mädchen oder gemischt", "Liga oder Serie (falls bekannt)"],
  teams_ex=["Beispielort 1", "U11", "gemischt", "Poussins Serie 5"],
  kinds=["Jungen", "Mädchen", "gemischt"],
  players_h=["Name der Mannschaft (wie im Blatt Mannschaften)", "Nur der Vorname", "Rückennummer", "Position", "Frisur", "Haarfarbe", "Hautton (1 am hellsten bis 5 am dunkelsten)", "Starker Fuß"],
  players_ex=["Beispielort 1", "Alex", 7, "MF", "stachelig", "braun", 2, "rechts"],
  pos=["GK", "DF", "MF", "FW"], hair=["kurz", "stachelig", "lockig", "sehr kurz", "Pferdeschwanz", "lang"], haircol=["schwarz", "braun", "blond", "rot", "grau"], foot=["rechts", "links", "beide"],
  sponsors_h=["Name des Sponsors, wie auf der Bande", "Zeile darunter (freiwillig)"], sponsors_ex=["Bäckerei Beispiel", "Beispielort"],
  yes=["ja", "nein"], example="Beispiel"),
}


def head(ws, cols, widths):
    for i, (c, w) in enumerate(zip(cols, widths), 1):
        cell = ws.cell(row=1, column=i, value=c)
        cell.font = Font(name=F, bold=True, color="FFFFFF", size=11)
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        cell.border = BOX
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[1].height = 34
    ws.freeze_panes = "A2"


def grid(ws, example, rows, ncols):
    for i, v in enumerate(example, 1):
        cell = ws.cell(row=2, column=i, value=v)
        cell.font = Font(name=F, italic=True, color=GREY)
        cell.fill = PatternFill("solid", fgColor="ECEEF2")
        cell.border = BOX
    for r in range(3, 3 + rows):
        for c in range(1, ncols + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = Font(name=F, size=11)
            cell.fill = PatternFill("solid", fgColor=FILL)
            cell.border = BOX


def choice(ws, col, options, last_row):
    dv = DataValidation(type="list", formula1='"' + ",".join(options) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add("%s3:%s%d" % (col, col, last_row))


def build(lang, t):
    wb = Workbook()
    ws = wb.active
    ws.title = t["tabs"][0]
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 118
    ws["A1"] = t["title"]
    ws["A1"].font = Font(name=F, bold=True, size=20, color=NAVY)
    ws["A2"] = t["sub"]
    ws["A2"].font = Font(name=F, size=12)
    r = 4
    for block in (t["how"], t["rules"]):
        ws.cell(row=r, column=1, value=block[0]).font = Font(name=F, bold=True, size=13, color=NAVY)
        r += 1
        for line in block[1:]:
            cell = ws.cell(row=r, column=1, value=line)
            cell.font = Font(name=F, size=11)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            ws.row_dimensions[r].height = 30
            r += 1
        r += 1
    legend = ws.cell(row=r, column=1, value="■  " + t["club_h"][1])
    legend.font = Font(name=F, size=11, bold=True)
    legend.fill = PatternFill("solid", fgColor=FILL)
    legend2 = ws.cell(row=r + 1, column=1, value="■  " + t["example"])
    legend2.font = Font(name=F, size=11, italic=True, color=GREY)
    legend2.fill = PatternFill("solid", fgColor="ECEEF2")
    ws.cell(row=r + 3, column=1, value="vkingstudios.com").font = Font(name=F, size=10, color=GREY)

    club = wb.create_sheet(t["tabs"][1])
    head(club, t["club_h"], [62, 40, 30])
    for i, (label, ex) in enumerate(t["club"], 2):
        a = club.cell(row=i, column=1, value=label)
        a.font = Font(name=F, size=11)
        a.alignment = Alignment(wrap_text=True, vertical="center")
        a.border = BOX
        b = club.cell(row=i, column=2)
        b.fill = PatternFill("solid", fgColor=FILL)
        b.font = Font(name=F, size=11)
        b.border = BOX
        c = club.cell(row=i, column=3, value=ex)
        c.font = Font(name=F, italic=True, color=GREY)
        c.border = BOX
        club.row_dimensions[i].height = 30
    last = 1 + len(t["club"])
    dv = DataValidation(type="list", formula1='"' + ",".join(t["yes"]) + '"', allow_blank=True)
    club.add_data_validation(dv)
    dv.add("B%d" % last)

    teams = wb.create_sheet(t["tabs"][2])
    head(teams, t["teams_h"], [30, 16, 28, 40])
    grid(teams, t["teams_ex"], 12, 4)
    choice(teams, "C", t["kinds"], 14)

    players = wb.create_sheet(t["tabs"][3])
    head(players, t["players_h"], [34, 20, 12, 12, 18, 16, 22, 16])
    grid(players, t["players_ex"], 80, 8)
    choice(players, "D", t["pos"], 82)
    choice(players, "E", t["hair"], 82)
    choice(players, "F", t["haircol"], 82)
    choice(players, "H", t["foot"], 82)
    tone = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    players.add_data_validation(tone)
    tone.add("G3:G82")
    num = DataValidation(type="whole", operator="between", formula1="1", formula2="99", allow_blank=True)
    players.add_data_validation(num)
    num.add("C3:C82")

    sponsors = wb.create_sheet(t["tabs"][4])
    head(sponsors, t["sponsors_h"], [44, 40])
    grid(sponsors, t["sponsors_ex"], 30, 2)

    out = root / "assets" / "sheets" / ("demigods-club-sheet-%s.xlsx" % lang)
    wb.save(out)
    print("written", out.relative_to(root))


for lang, t in T.items():
    build(lang, t)
