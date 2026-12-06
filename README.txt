VKing Studios website
=====================
Plain files, no build step except one: the Luxembourgish home page.

Files
  index.html                   the home page, in English
  lb/index.html                the home page in Luxembourgish. DO NOT EDIT BY HAND: it is built
                               from index.html and the LB texts in site.js by
                                   python3 tools/build_lb.py
                               Run that after every change to index.html or to the LB texts.
  news/wanter-cup-launch.html  the launch news, English
  lb/news/...                  the same in Luxembourgish (written by hand)
  fr/, de/                     the home page and the news in French and German (built the same way,
                               from tools/texts_fr.json and tools/texts_de.json)
  clubs.html (+ lb/ fr/ de/)   "Get your club in": built by  python3 tools/build_clubs_page.py
  assets/sheets/               the club sheet in four languages: built by  python3 tools/build_club_sheet.py
  privacy.html                 privacy and legal note (English and Luxembourgish on one page)
  404.html                     "page not found"
  style.css                    colours and layout
  site.js                      Luxembourgish texts, language buttons, countdown, club picker, contact form
  clubs.js                     the clubs in the picker (made from the game's club list)
  sitemap.xml, robots.txt      what search engines are told
  assets/                      logo, photos, club badges, Bebas Neue font (+ its licence)

Contact form: delivered by Formspree (form "VKing Studios website").
Still to do: a fluent speaker should proofread all the Luxembourgish.
