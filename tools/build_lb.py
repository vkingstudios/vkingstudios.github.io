"""Builds the home page in the other languages: lb/index.html from the Luxembourgish texts in
site.js, fr/index.html and de/index.html from tools/texts_fr.json and tools/texts_de.json. Run it after every change to index.html or to the LB texts:

    python3 tools/build_lb.py

Why separate pages: a search engine reads the page as it is sent. Text swapped in by a script
after loading is invisible to it, so each language needs an address of its own.
"""
import json, re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
SOURCE = (root / "index.html").read_text(encoding="utf-8")
js = (root / "site.js").read_text(encoding="utf-8")

block = js[js.index("var LB = {"):js.index("var MSG")]
LB = {}
for m in re.finditer(r'^\s{4}(\w+):\s*("(?:[^"\\]|\\.)*"),?\s*$', block, flags=re.M):
    LB[m.group(1)] = json.loads(m.group(2))


LB.setdefault("_title", "VKing Studios | Demigods 2027, d'Fussballspill, an deem s du als du selwer spills")
LB.setdefault("_desc", "VKing Studios ass e Spillstudio aus Lëtzebuerg, gegrënnt vum Viktor, deen 10 Joer huet. Dat éischt Spill ass Demigods 2027: Arcade-Fussball fir d'Tëlee an der Buvette, wou s du als du selwer spills, an dengem eegene Veräin, mat denge Frënn.")
LB.setdefault("_og", "Spill als du selwer, an dengem Veräin, mat denge Frënn. Dem Viktor säin éischt Spill.")
TEXTS = {"lb": LB,
         "fr": json.loads((root / "tools" / "texts_fr.json").read_text(encoding="utf-8")),
         "de": json.loads((root / "tools" / "texts_de.json").read_text(encoding="utf-8"))}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(lang, T):
    html = SOURCE
    missing = []

    def text(m):
        k = m.group(2)
        if k not in T:
            missing.append(k)
            return m.group(0)
        return m.group(1) + esc(T[k]) + m.group(4)
    html = re.sub(r'(<[^>]*\bdata-i18n="(\w+)"[^>]*>)([^<]*)(<)', text, html)
    html = re.sub(r'(<(h[1-6])[^>]*\bdata-i18n-html="(\w+)"[^>]*>)(.*?)(</\2>)',
                  lambda m: (m.group(1) + T[m.group(3)] + m.group(5)) if m.group(3) in T else (missing.append(m.group(3)) or m.group(0)), html, flags=re.S)

    def attr(tag_attr, real_attr):
        nonlocal html
        def rep(m):
            tag = m.group(0)
            k = re.search(tag_attr + r'="(\w+)"', tag).group(1)
            if k not in T:
                missing.append(k)
                return tag
            return re.sub(real_attr + r'="[^"]*"', real_attr + '="' + T[k].replace('"', "&quot;") + '"', tag, count=1)
        html = re.sub(r'<[^>]*\b' + tag_attr + r'="\w+"[^>]*>', rep, html)
    attr("data-i18n-alt", "alt")
    attr("data-i18n-ph", "placeholder")

    # the page's own identity
    for a, b in {
        '<html lang="en" data-page-lang="en">': '<html lang="%s" data-page-lang="%s">' % (lang, lang),
        '<link rel="canonical" href="https://vkingstudios.com/">': '<link rel="canonical" href="https://vkingstudios.com/%s/">' % lang,
        '<meta property="og:url" content="https://vkingstudios.com/">': '<meta property="og:url" content="https://vkingstudios.com/%s/">' % lang,
    }.items():
        assert a in html, a
        html = html.replace(a, b)
    q = lambda t: t.replace('"', "&quot;")
    html = re.sub(r"<title>.*?</title>", lambda m: "<title>" + esc(T["_title"]) + "</title>", html, count=1)
    html = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="' + q(T["_desc"]) + '">', html, count=1)
    html = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: '<meta property="og:description" content="' + q(T["_og"]) + '">', html, count=1)
    html = html.replace('aria-pressed="true">EN', 'aria-pressed="false">EN').replace('aria-pressed="false">%s<' % lang.upper(), 'aria-pressed="true">%s<' % lang.upper())

    # the questions-and-answers data for search engines is in English: these pages leave it out
    html = "\n".join(l for l in html.split("\n") if not l.startswith('{"@type": "FAQPage"') and not l.startswith('{"@type":"FAQPage"'))
    html = html.replace('\n,\n]}\n</script>', '\n]}\n</script>').replace('},\n]}\n</script>', '}\n]}\n</script>')
    assert '"FAQPage"' not in html

    # one folder down: everything it loads is addressed from the top of the site
    for a, b in [('href="style.css"', 'href="/style.css"'), ('src="site.js"', 'src="/site.js"'), ('src="clubs.js"', 'src="/clubs.js"'),
                 ('src="assets/', 'src="/assets/'), ('href="assets/', 'href="/assets/'), ('href="privacy.html"', 'href="/privacy.html"'),
                 ('href="news/wanter-cup-launch.html"', 'href="/%s/news/wanter-cup-launch.html"' % lang),
                 ('href="clubs.html"', 'href="/%s/clubs.html"' % lang),
                 ('demigods-club-sheet-en.xlsx', 'demigods-club-sheet-%s.xlsx' % lang)]:
        html = html.replace(a, b)

    (root / lang).mkdir(exist_ok=True)
    (root / lang / "index.html").write_text(html, encoding="utf-8")
    left = sorted(set(missing))
    print("%s/index.html written;" % lang, ("missing: " + ", ".join(left)) if left else "nothing missing")
    return not left


ok = all([build(lang, T) for lang, T in TEXTS.items()])
sys.exit(0 if ok else 1)
