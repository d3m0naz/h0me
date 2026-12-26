#!/usr/bin/env python3
"""Baut die Dokus und Demos der Beta: site/doku/ -> site/beta/doku/, site/de/doku/ -> site/beta/de/doku/,
site/demo/ -> site/beta/demo/. Nach tools/build_doku.py oder Änderungen an einer Doku ausführen.

Inhalt und Skripte bleiben, die Eigen-Stile der Dokus entfallen zugunsten von assets/css/doku.css.
Kopf und Fuß stammen aus beta/docs.html der jeweiligen Sprache.
"""
import re
from html import escape, unescape
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
BETA = SITE / "beta"


def sub1(pattern, new, s):
    s, n = re.subn(pattern, lambda m: new, s, count=1, flags=re.S)
    assert n == 1, pattern
    return s


def build(src, out, lang, rel):
    s = src.read_text(encoding="utf-8")
    title = unescape(re.search(r"<title>(.*?)</title>", s, re.S)[1])
    body = s[s.index(">", s.index("<body")) + 1:s.index("</body>")]
    body = sub1(r'<header class="vlb">.*?</header>', "", body)
    body = sub1(r'<footer class="vlb.*?</footer>', "", body)
    body = re.sub(r"<style.*?</style>|<title>.*?</title>|<meta [^>]*>", "", body, flags=re.S)

    # eigener Hell/Dunkel-Knopf der Ollama-Doku
    if 'id="theme"' in body:
        body = sub1(r'<button class="theme".*?</button>', "", body)
        body = sub1(r'document\.getElementById\("theme"\).*?\n\}\);', "", body)
    # Diagrammfarben, die im Skript stehen
    for old, new in (("#b42318", "#f3f3f1"), ("#b7791f", "#737577"), ("#2f6f8f", "#f3f3f1")):
        body = body.replace(old, new)

    if "<article>" in body:
        body = body.replace("<article>", "<main>").replace("</article>", "</main>")
    assert body.count("<main>") == 1 and body.count("<h1") == 1, src
    body = body.replace("<main>", '<main id="main">')
    body = body.replace('<div class="wrap">', '<div class="doku-grid">').replace('<div class="layout">', '<div class="doku-grid">')
    # breite Tabellen und Code scrollen für sich, auch per Tastatur
    body = re.sub(r'<div class="table(?:-wrap)?">\s*(<table.*?</table>)\s*</div>', r"\1", body, flags=re.S)
    body = re.sub(r"<table.*?</table>", lambda m: f'<div class="table" tabindex="0">{m[0]}</div>', body, flags=re.S)
    body = body.replace("<pre>", '<pre tabindex="0">')

    # Rahmen aus beta/docs.html, Pfade an die Tiefe anpassen
    frame = (BETA / ("de/docs.html" if lang == "de" else "docs.html")).read_text(encoding="utf-8")
    up = "../" * (rel.count("/") + 1)
    frame = re.sub(r'(href|src)="(?!https?:|#)([^"]*)"', lambda m: f'{m[1]}="{up}{m[2]}"', frame)
    frame = re.sub(r'(hreflang="(?:de|en)")', r"\1", frame)
    frame = re.sub(r'href="([^"]*)docs\.html"( lang=)', lambda m: f'href="{m[1]}doku/{rel}"{m[2]}', frame)
    frame = frame.replace('docs.html" aria-current="page"', 'docs.html" aria-current="true"')
    frame = sub1(r"<title>.*?</title>", f"<title>{escape(title)} · oliverheld.com</title>", frame)
    frame = sub1(r'<meta name="description"[^>]*>', f'<meta name="description" content="{escape(title)}">', frame)
    frame = frame.replace("</head>", f'<link rel="stylesheet" href="{up}{"../" if lang == "de" else ""}assets/css/doku.css">\n</head>', 1)
    frame = sub1(r"<main id=.*?</main>", f'<div class="wrap doku">\n{body.strip()}\n</div>', frame)

    assert "localStorage" not in frame and "sessionStorage" not in frame, src
    assert not re.search(r'(src|<link[^>]*href)="(https?:)?//', frame), src
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(frame, encoding="utf-8")
    print(out.relative_to(SITE))


def main():
    for lang, src, out in (("en", SITE / "doku", BETA / "doku"), ("de", SITE / "de" / "doku", BETA / "de" / "doku")):
        for f in sorted(src.rglob("*.html")):
            rel = f.relative_to(src).as_posix()
            build(f, out / rel, lang, rel)
    # Demos behalten ihr Aussehen, ihre Links (../ueber-mich.html usw.) zeigen dadurch in die Beta
    (BETA / "demo").mkdir(exist_ok=True)
    for f in sorted((SITE / "demo").glob("*.html")):
        s = f.read_text(encoding="utf-8")
        (BETA / "demo" / f.name).write_text(sub1("</head>", '<meta name="robots" content="noindex">\n</head>', s), encoding="utf-8")
        print("beta/demo/" + f.name)


if __name__ == "__main__":
    main()
