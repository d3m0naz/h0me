#!/usr/bin/env python3
"""Kopiert pool/*.html und pool/<ordner>/*.html (Deutsch) nach site/de/doku/
und pool/en/*.html und pool/en/<ordner>/*.html (Englisch) nach site/doku/.
Ergänzt Kopfzeile, Fuß, Sprachumschalter und die Farben der Website.

localStorage-Aufrufe werden entfernt (Seite speichert nichts im Browser).

Die Originale in pool/ bleiben unverändert. Einfach nach jeder Änderung
im pool erneut ausführen:  python3 tools/build_doku.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, SRC_EN = ROOT / "pool", ROOT / "pool" / "en"
SITE = ROOT / "site"
OUT = {"de": SITE / "de" / "doku", "en": SITE / "doku"}  # Ausgabe je Sprache

STYLE = """<style>
.vlb{--v-bg:#13161a;--v-line:#262c33;--v-ink:#d4d9d0;--v-muted:#7d8791;--v-dim:#535c66;--v-green:#7ee787;--v-violet:#c49bff;--v-cyan:#79c0ff;--v-on:#0d0f11}
@media (prefers-color-scheme: light){:root:not([data-theme="dark"]) .vlb{--v-bg:#ecebe4;--v-line:#dddbd2;--v-ink:#2a2f2b;--v-muted:#68706a;--v-dim:#9aa098;--v-green:#2f7d32;--v-violet:#7a46c9;--v-cyan:#1f6fb2;--v-on:#f4f3ee}}
:root[data-theme="light"] .vlb{--v-bg:#ecebe4;--v-line:#dddbd2;--v-ink:#2a2f2b;--v-muted:#68706a;--v-dim:#9aa098;--v-green:#2f7d32;--v-violet:#7a46c9;--v-cyan:#1f6fb2;--v-on:#f4f3ee}
.vlb .tgl{font:inherit;color:var(--v-muted);background:none;border:0;padding:2px 6px;border-radius:4px;cursor:pointer;display:inline-flex;align-items:center}
.vlb .tgl:hover{color:var(--v-green)}
@media (max-width:900px){header.vlb div>a:nth-child(2){margin-left:auto}header.vlb .tgl{order:1;margin-right:-6px}header.vlb div>span{order:2;flex-basis:100%}}  /* mobil: Umschalter neben die Marke */
.vlb{font:12.5px/1.5 ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,monospace;background:var(--v-bg);color:var(--v-muted);border-bottom:1px solid var(--v-line)}
.vlb div{max-width:880px;margin:0 auto;padding:9px 24px;display:flex;flex-wrap:wrap;gap:4px 18px;justify-content:space-between;align-items:center}
.vlb a{color:var(--v-ink);text-decoration:none}.vlb a:hover{color:var(--v-green)}
.vlb b{color:var(--v-green);font-weight:400}.vlb s{color:var(--v-dim);text-decoration:none}.vlb i{font-style:normal;color:var(--v-violet)}
.vlb .h{color:var(--v-cyan)}
.vlb .lang{display:inline-flex;gap:6px;align-items:center}
.vlb .lang a{display:inline-block;width:22px;height:15px;border-radius:2px;opacity:.55;overflow:hidden;line-height:0}
.vlb .lang a:hover,.vlb .lang a[aria-current]{opacity:1}
.vlb .lang svg{width:100%;height:100%;display:block}
header.vlb,footer.vlb{margin:0;padding:0;max-width:none}  /* allgemeine header/footer-Regeln der Dokus nicht erben */
footer.vlb-foot{border-top:1px solid var(--v-line);border-bottom:0;margin-top:32px}
.vlb-foot .sess{background:var(--v-green);color:var(--v-on);padding:2px 8px;font-weight:600;margin-right:8px}
@media print{.vlb{display:none}}
</style>"""

# Farben der Dokus an die Website angleichen (Palette aus site/assets/style.css).
# Die Pool-Dokus benennen ihre Variablen unterschiedlich, deshalb werden alle
# bekannten Namen gesetzt. :root:root:root schlägt die Selektoren der Originale.
PAL = {
    "dark": dict(bg="#0d0f11", bg2="#13161a", surface="#161a1e", surface2="#1c2126", line="#262c33",
                 line2="#323a43", ink="#d4d9d0", muted="#7d8791", green="#7ee787", amber="#f0b45a",
                 red="#ff7b72", cyan="#79c0ff", scheme="dark"),
    "light": dict(bg="#f4f3ee", bg2="#ecebe4", surface="#fbfaf6", surface2="#f0efe8", line="#dddbd2",
                  line2="#cfccc1", ink="#2a2f2b", muted="#68706a", green="#2f7d32", amber="#a86400",
                  red="#c4372c", cyan="#1f6fb2", scheme="light"),
}


def theme_vars(c):
    soft = lambda col: f"color-mix(in srgb,{col} 12%,{c['bg']})"
    v = {
        "bg": c["bg"], "surface": c["surface"], "card": c["surface"], "sidebar": c["bg2"],
        "code": c["surface2"], "code-bg": c["surface2"], "soft": c["surface2"],
        "pre-bg": c["surface2"], "pre-text": c["ink"],
        "fg": c["ink"], "ink": c["ink"], "text": c["ink"], "muted": c["muted"],
        "line": c["line2"], "border": c["line2"],
        "accent": c["green"], "accent-soft": soft(c["green"]), "ok": c["green"], "bad": c["red"],
        "warn": c["amber"], "warn-soft": soft(c["amber"]), "warnbg": soft(c["amber"]),
        "warn-bg": soft(c["amber"]), "warn-line": c["amber"],
        "note-bg": soft(c["amber"]), "note-border": c["amber"],
    }
    return "".join(f"--{k}:{val};" for k, val in v.items()) + f"color-scheme:{c['scheme']};"


D, L = theme_vars(PAL["dark"]), theme_vars(PAL["light"])
THEME = ("<style>\n"
         f":root:root:root,:root:root:root[data-theme=\"dark\"]{{{D}}}\n"
         f"@media (prefers-color-scheme: light){{:root:root:root:not([data-theme=\"dark\"]){{{L}}}}}\n"
         f":root:root:root[data-theme=\"light\"]{{{L}}}\n"
         "body{background:var(--bg)!important}\n"
         ".copy{background:var(--surface)!important;color:var(--muted)!important;border-color:var(--line)!important}\n"
         ".copy:hover{color:var(--accent)!important}\n"
         "#theme.theme{display:none!important}\n"  # eigener Umschalter der Ollama-Doku, ersetzt durch assets/theme.js
         "</style>")

FLAG_DE = ('<svg viewBox="0 0 5 3" preserveAspectRatio="none" aria-hidden="true"><rect width="5" height="1" fill="#000"/>'
           '<rect y="1" width="5" height="1" fill="#D00"/><rect y="2" width="5" height="1" fill="#FFCE00"/></svg>')
FLAG_EN = ('<svg viewBox="0 0 60 30" preserveAspectRatio="none" aria-hidden="true"><clipPath id="fl-c"><path d="M0,0 v30 h60 v-30 z"/></clipPath>'
           '<clipPath id="fl-t"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath>'
           '<g clip-path="url(#fl-c)"><path d="M0,0 v30 h60 v-30 z" fill="#012169"/>'
           '<path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/>'
           '<path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#fl-t)" stroke="#C8102E" stroke-width="4"/>'
           '<path d="M30,0 v30 M0,15 h60" stroke="#fff" stroke-width="10"/>'
           '<path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/></g></svg>')


def lang_switch(lang, R, rel):
    """Flaggen: beide Sprachen zeigen auf dieselbe Seite. rel = Pfad ab Sprachordner."""
    de_url, en_url = R + "de/" + rel, R + rel
    cur_de = ' aria-current="page"' if lang == "de" else ""
    cur_en = ' aria-current="page"' if lang == "en" else ""
    return ('<span class="lang" role="navigation" aria-label="Sprache / Language">'
            f'<a href="{de_url}" hreflang="de" lang="de" title="Deutsch" aria-label="Deutsch"{cur_de}>{FLAG_DE}</a>'
            f'<a href="{en_url}" hreflang="en" lang="en" title="English" aria-label="English"{cur_en}>{FLAG_EN}</a></span>')


HEAD = {
    "de": ('<header class="vlb"><div><a href="{B}" style="text-decoration:none"><b>ai</b><s>@</s><span class="h">oliverheld.com</span><s>$</s></a>'
           '<a href="{B}docs.html">← docs</a><span><i>ki-generiert</i> · von einem menschen geprüft · <i>...for now.</i></span>{LANG}</div></header>'),
    "en": ('<header class="vlb"><div><a href="{B}" style="text-decoration:none"><b>ai</b><s>@</s><span class="h">oliverheld.com</span><s>$</s></a>'
           '<a href="{B}docs.html">← docs</a><span><i>ai-generated</i> · checked by a human · <i>...for now.</i></span>{LANG}</div></header>'),
}
FOOT = {
    "de": ('<footer class="vlb vlb-foot"><div><span><span class="sess">[oliverheld.com]</span>'
           '<a href="{B}">0:index</a> &nbsp;<a href="{B}ueber-mich.html">1:über-mich</a> &nbsp;<a href="{B}docs.html">2:docs</a> &nbsp;<a href="{B}projekte.html">3:projekte</a> &nbsp;<a href="{B}musik.html">4:musik</a> &nbsp;'
           '<a href="{B}visuell.html">5:visuell</a> &nbsp;<a href="{B}impressum.html">6:impressum</a> &nbsp;<a href="{B}datenschutz.html">7:datenschutz</a></span>'
           '<span>cookies:<b>0</b> tracker:<b>0</b> · 88% ai (inkl. slop)</span></div></footer>'),
    "en": ('<footer class="vlb vlb-foot"><div><span><span class="sess">[oliverheld.com]</span>'
           '<a href="{B}">0:index</a> &nbsp;<a href="{B}ueber-mich.html">1:about-me</a> &nbsp;<a href="{B}docs.html">2:docs</a> &nbsp;<a href="{B}projekte.html">3:projects</a> &nbsp;<a href="{B}musik.html">4:music</a> &nbsp;'
           '<a href="{B}visuell.html">5:visuals</a> &nbsp;<a href="{B}impressum.html">6:imprint</a> &nbsp;<a href="{B}datenschutz.html">7:privacy</a></span>'
           '<span>cookies:<b>0</b> tracker:<b>0</b> · 88% ai (incl. slop)</span></div></footer>'),
}


STORAGE = re.compile(r"try \{[^{}]*localStorage[^{}]*\} catch \(e\) \{\}")


def build(f, out, lang, rel):
    """rel: Pfad ab Sprachordner, z. B. doku/x.html. Die Seite liegt in OUT[lang]."""
    R = "../" * (len(out.relative_to(SITE).parts) - 1)  # Weg zurück zur Wurzel von site/
    lang_dir = SITE / "de" if lang == "de" else SITE    # Wurzel der eigenen Sprache
    B = "../" * (len(out.relative_to(lang_dir).parts) - 1)  # Startseite der eigenen Sprache
    html = f.read_text(encoding="utf-8")
    html = STORAGE.sub("", html)
    html = FONTS.sub("", html)  # keine externen Schriften, Fallback auf Systemschriften
    assert "localStorage" not in html and "sessionStorage" not in html, f
    assert not re.search(r'(src|<link[^>]*href)="(https?:)?//', html), f  # externe Links per <a> erlaubt
    html = html.replace("</head>", '<meta name="referrer" content="no-referrer">\n'
                        f'<link rel="icon" href="{R}assets/favicon.svg" type="image/svg+xml">\n'
                        + STYLE + "\n" + THEME + "\n"
                        f'<script src="{R}assets/theme.js"></script>\n</head>', 1)
    head = HEAD[lang].replace("{B}", B).replace("{LANG}", lang_switch(lang, R, "doku/" + rel))
    html = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + head, html, count=1)
    html = html.replace("</body>", FOOT[lang].replace("{B}", B) + "\n</body>", 1)
    if re.search(r"<html[^>]*\slang=", html):
        html = re.sub(r'(<html[^>]*\slang=")[^"]*"', lambda m: m.group(1) + lang + '"', html, count=1)
    else:
        html = html.replace("<html", f'<html lang="{lang}"', 1)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(out.relative_to(SITE))


# Vollbild-Demos: eigene Seite ohne Doku-Kopf, nur Rücklink + Pflichtlinks in der Leiste.
# Datei → (Ziel, Regex, nach dessen Treffer die Leiste eingefügt wird)
DEMOS = {
    "NEON RASTER – Amiga-Style Demo.html": ("demo/neon-raster.html", r'<div id="bar">.*?(?=\n</div>)'),
    "c116-rosette.html": ("demo/c116-rosette.html", r'<header>.*?(?=\n</header>)'),
    "Amiga 2000 · NComm · Nowosibirsk BBS.html": ("demo/a2000-ncomm.html", r'<div class="foot">[^<]*'),
    "AUR-Warnung_ Angriffs-Demo.html": ("demo/aur-warnung.html", r'<div class="foot">[^<]*?(?=\s*</div>)'),
}
# Textkorrekturen beim Kopieren (Originale im pool bleiben unverändert)
REPLACE = [
    ("SONDERN DIREKT AUF DEINEM MAC !!!", "SONDERN DIREKT IN DEINEM BROWSER !!!"),
    ("<b>Ein Zeile reicht:</b>", "<b>Eine Zeile reicht:</b>"),
    ("AUR-Sicherheits-Demo · Simulation · Quellen zu den Vorfällen siehe Begleittext",
     "AUR-Sicherheits-Demo · Simulation"),
]
FONTS = re.compile(r'<link[^>]*fonts\.(googleapis|gstatic)\.com[^>]*>\n?')
DEMO_BAR = ('<span class="sitebar"><a href="../ueber-mich.html#werdegang">← about me</a>'
            '<i>ai-generated</i><a href="../impressum.html">imprint</a>'
            '<a href="../datenschutz.html">privacy</a></span>')
DEMO_STYLE = """<style>
.sitebar{display:inline-flex;flex-wrap:wrap;gap:4px 10px;margin-left:10px;font-size:11px;white-space:nowrap}
.sitebar a{color:#7d8791;text-decoration:none}.sitebar a:hover{color:#7ee787}
.sitebar i{font-style:normal;color:#c49bff}
#bar{height:auto!important;min-height:44px;padding:4px 8px}
header .sitebar{margin-left:auto;font-size:12px}
</style>"""


def build_demo(f, out, anchor):
    html = f.read_text(encoding="utf-8")
    html = FONTS.sub("", html)  # keine externen Schriften, Fallback monospace
    for old, new in REPLACE:
        html = html.replace(old, new)
    assert "localStorage" not in html and "sessionStorage" not in html, f
    assert not re.search(r'(src|href)="(https?:)?//', html), f
    html = html.replace("</head>", '<meta name="referrer" content="no-referrer">\n'
                        '<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">\n'
                        + DEMO_STYLE + "\n</head>", 1)
    html, n = re.subn(anchor, lambda m: m.group(0) + "\n  " + DEMO_BAR, html, count=1, flags=re.S)
    assert n == 1, f
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(out.relative_to(SITE))


# saubere Dateinamen für Pool-Dokus mit Leerzeichen
NAMES = {"Headscale auf eigenem VPS.html": "headscale-vps.html"}
SKIP = {"headscale-neuer-vps.html"}  # Überarbeitung, nicht veröffentlichen


def main():
    for name, (rel, anchor) in DEMOS.items():
        build_demo(SRC / name, SITE / rel, anchor)
    # Deutsch: pool/*.html und pool/<ordner>/*.html, ohne pool/en
    de = [f for f in sorted(SRC.glob("*.html")) if f.name not in DEMOS and f.name not in SKIP]
    de += [f for f in sorted(SRC.glob("*/*.html")) if f.parent != SRC_EN]
    for f in de:
        rel = NAMES.get(f.name, f.name) if f.parent == SRC else f"{f.parent.name}/{f.name}"
        build(f, OUT["de"] / rel, "de", rel)
    # Englisch: pool/en/*.html und pool/en/<ordner>/*.html
    for f in sorted(SRC_EN.glob("*.html")) + sorted(SRC_EN.glob("*/*.html")):
        rel = f.relative_to(SRC_EN).as_posix()
        build(f, OUT["en"] / rel, "en", rel)


if __name__ == "__main__":
    main()
