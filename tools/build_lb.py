"""Builds lb/index.html, the Luxembourgish home page, from index.html and the Luxembourgish
texts in site.js. Run it after every change to index.html or to the LB texts:

    python3 tools/build_lb.py

Why a separate page: a search engine reads the page as it is sent. Text swapped in by a script
after loading is invisible to it, so the Luxembourgish needs an address of its own.
"""
import json, re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text(encoding="utf-8")
js = (root / "site.js").read_text(encoding="utf-8")

block = js[js.index("var LB = {"):js.index("var MSG")]
LB = {}
for m in re.finditer(r'^\s{4}(\w+):\s*("(?:[^"\\]|\\.)*"),?\s*$', block, flags=re.M):
    LB[m.group(1)] = json.loads(m.group(2))

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

missing = []
def text(m):
    k = m.group(2)
    if k not in LB:
        missing.append(k)
        return m.group(0)
    return m.group(1) + esc(LB[k]) + m.group(4)
html = re.sub(r'(<[^>]*\bdata-i18n="(\w+)"[^>]*>)([^<]*)(<)', text, html)

def inner(m):
    k = m.group(2)
    if k not in LB:
        missing.append(k)
        return m.group(0)
    return m.group(1) + LB[k] + m.group(4)
html = re.sub(r'(<(h[1-6])[^>]*\bdata-i18n-html="(\w+)"[^>]*>)(.*?)(</\2>)',
              lambda m: (m.group(1) + LB[m.group(3)] + m.group(5)) if m.group(3) in LB else (missing.append(m.group(3)) or m.group(0)), html, flags=re.S)

def attr(tag_attr, real_attr):
    global html
    def rep(m):
        tag = m.group(0)
        k = re.search(tag_attr + r'="(\w+)"', tag).group(1)
        if k not in LB:
            missing.append(k)
            return tag
        return re.sub(real_attr + r'="[^"]*"', real_attr + '="' + LB[k].replace('"', "&quot;") + '"', tag, count=1)
    html = re.sub(r'<[^>]*\b' + tag_attr + r'="\w+"[^>]*>', rep, html)
attr("data-i18n-alt", "alt")
attr("data-i18n-ph", "placeholder")

# the page's own identity
HEAD = {
    '<html lang="en" data-page-lang="en">': '<html lang="lb" data-page-lang="lb">',
    '<link rel="canonical" href="https://vkingstudios.com/">': '<link rel="canonical" href="https://vkingstudios.com/lb/">',
    '<meta property="og:url" content="https://vkingstudios.com/">': '<meta property="og:url" content="https://vkingstudios.com/lb/">',
}
for a, b in HEAD.items():
    assert a in html, a
    html = html.replace(a, b)
html = re.sub(r"<title>.*?</title>", "<title>VKing Studios | Demigods 2027, d'Fussballspill, an deem s du als du selwer spills</title>", html, count=1)
html = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="VKing Studios ass e Spillstudio aus Lëtzebuerg, gegrënnt vum Viktor, deen 10 Joer huet. Dat éischt Spill ass Demigods 2027: Arcade-Fussball fir d\'Tëlee an der Buvette, wou s du als du selwer spills, an dengem eegene Veräin, mat denge Frënn.">', html, count=1)
html = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Spill als du selwer, an dengem Veräin, mat denge Frënn. Dem Viktor säin éischt Spill.">', html, count=1)
html = html.replace('aria-pressed="true">EN', 'aria-pressed="false">EN').replace('aria-pressed="false">LB', 'aria-pressed="true">LB')

# the questions-and-answers data for search engines is in English: this page leaves it out
html = "\n".join(l for l in html.split("\n") if not l.startswith('{"@type": "FAQPage"') and not l.startswith('{"@type":"FAQPage"'))
html = html.replace('\n,\n]}\n</script>', '\n]}\n</script>').replace('},\n]}\n</script>', '}\n]}\n</script>')
assert '"FAQPage"' not in html

# one folder down: everything it loads is addressed from the top of the site
for a, b in [('href="style.css"', 'href="/style.css"'), ('src="site.js"', 'src="/site.js"'), ('src="clubs.js"', 'src="/clubs.js"'),
             ('src="assets/', 'src="/assets/'), ('href="assets/', 'href="/assets/'), ('href="privacy.html"', 'href="/privacy.html"'),
             ('href="news/wanter-cup-launch.html"', 'href="/lb/news/wanter-cup-launch.html"')]:
    html = html.replace(a, b)

(root / "lb").mkdir(exist_ok=True)
(root / "lb" / "index.html").write_text(html, encoding="utf-8")
left = sorted(set(missing))
print("lb/index.html written,", len(LB), "texts;", "missing: " + ", ".join(left) if left else "nothing missing")
sys.exit(1 if left else 0)
