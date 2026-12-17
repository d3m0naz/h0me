# ai@oliverheld.com

Statische Website (HTML/CSS, kein Build-Framework, nur ein Python-Skript für die Dokus).
Quelle in `site/`, live auf https://oliverheld.com über GitHub Pages (Repo `d3m0naz/h0me`, Branch `gh-pages`).

## Befehle

- Dokus und Demos neu bauen: `python3 tools/build_doku.py` (schreibt `site/doku/`, `site/de/doku/`, `site/demo/`).
  Die zwei handgeschriebenen Dokus (siehe Sprachen) werden nicht gebaut.
- Impressum-SVG: siehe Abschnitt Impressum (braucht die gitignorte `impressum.txt`).
- Tests und Linter: keine vorhanden. Prüfung über die Asserts in `build_doku.py` und per Screenshot.
- Lokal zeigen: `open site/index.html` (bzw. `preview.html`), Screenshots siehe Werkzeuge.
- Deploy: siehe Abschnitt Deploy.

## Architektur

Der Datenfluss, der aus mehreren Dateien besteht:

- `pool/` (deutsch) und `pool/en/` (englisch) sind die Quellen der Dokus. Die Originale bleiben unverändert.
- `tools/build_doku.py` macht daraus `site/` (siehe Dokus und Demos): Site-Kopf und -Fuß, Farben über
  `theme_vars()`/`PAL`, Textkorrekturen über `REPLACE`, `STORAGE`/`FONTS` entfernen localStorage und
  Google-Fonts, `NAMES` und `SKIP` steuern Dateinamen und Auslassungen, `DEMOS` werden ohne Doku-Kopf gebaut.
- `site/` ist die einzige veröffentlichte Ausgabe. Was nicht committet ist, geht nicht live.
- `preview.html` ist eine Kopie von `index.html`, keine Ableitung. Inhalt gleich, nur mit `noindex` und
  ohne `canonical`/`hreflang`.
- Jede Seite hat denselben Aufbau (seit dem Rework 2026-12): `<head>` mit `color-scheme`, `canonical` und
  `hreflang` (en, de, x-default) auf `https://oliverheld.com/…`, `theme.js` und `site.js` (defer). Kopf mit
  Marke, Icon-Menü (`nav` mit SVG + `<span class="nt">`), Flaggen, Theme-Knopf. Fuß `footer.tmux` mit
  `0:index … 7:datenschutz`, aktive Seite mit `*` und `aria-current`. Änderungen am Kopf oder Fuß betreffen
  jede Seite in beiden Sprachen und die Doku-Fußzeile `FOOT` in `build_doku.py`.
- `assets/site.js`: gemeinsames Skript ohne Speicher (Kopfhöhe `--hdr`, Zähler `#since`, öffnet eingeklappte
  Playlists bei Sprung auf `#tNN`). Keine Inline-Skripte in den Seiten.
- `404.html` (nur Wurzel, absolute Pfade, `noindex`). `oldsite/` (Repo-Wurzel, nicht veröffentlicht) ist die
  Sicherung der Seite vor dem Rework.

## Harte Regeln

- **Keine personenbezogenen Daten im Klartext** (Name, Anschrift, Mail) in HTML, Repo oder Commits.
  Das Impressum ist nur `site/assets/impressum.svg` aus Glyphenpfaden (siehe unten).
  Vor jedem Commit mit `command grep -ri` nach Name/Adresse/Mail suchen.
- **Keine Cookies, kein localStorage/sessionStorage, keine externen Ressourcen**
  (keine Fonts, kein CDN, keine Embeds). Bilder liegen lokal in `site/assets/`.
- **„nichts klauen und verlinken“**: fremde Inhalte nur als Link, keine Embeds,
  keine fremden Screenshots/Thumbnails, keine Songtexte; eigener Text.
  Neben Links mit Cookies (z. B. YouTube) einen Hinweis setzen.
  Jeden neuen externen Linkzieltyp in `site/datenschutz.html` Punkt 5 ergänzen.
- **KI-Herkunft offenlegen**: Inhalte sind größtenteils KI-generiert („...for now.“).
  Footer auf allen Seiten: `88% ai (inkl. slop)`.
- **Design bleibt immer eingehalten**: geekig, Terminal-Optik, unaufdringlich.
  Neue Inhalte immer aus bestehenden Bausteinen bauen (`.sh`-Prompt-Überschrift,
  `.intro`, `.term`-Fenster, `.inc`-Karten, `.hist`-Liste, `.btw`-Badges, go-retro-Buttons)
  und in Dark, Light und Mobil per Screenshot prüfen.
- **Commits** nur mit Identität `d3m0naz` / `11614755+d3m0naz@users.noreply.github.com`.
- **Erst nach „publish“ / „veröffentlichen“ deployen.** Vorher lokal mit `open` zeigen.

## Namen

- Marke oben links und in den Titeln: `ai@oliverheld.com` (`… · ai@oliverheld.com`).
- Name im Text, neofetch (`oliverheld.com@h0me`), finger (`Login: oliverheld.com`)
  und tmux-Footer (`[oliverheld.com]`): `oliverheld.com`.

## Seiten

- `index.html`: Landing (Hero, neofetch, `#themen`-Karten, `#wie`). neofetch-Zeilen auch in
  der `aria-label`-Beschreibung des `.term` nachziehen.
- `ueber-mich.html`: finger, `#werdegang` (C116 → … → Arch-Derivat „btw“), `#damals`
  (früherer Redirect auf thewebsiteisdown.com).
- `docs.html`: `.inc`-Karten auf `doku/*`. In der Meta-Zeile nach `ki-generiert` steht
  `<span class="ok">✓ umgesetzt</span>`, wenn die Doku in echt umgesetzt wurde, sonst `<span class="draft">○ ungetestet</span>` (amber, z. B. Matrix-Stack). Neue Doku → Karte hier und Peek/Zähler
  der Docs-Karte in `index.html` anpassen.
- Startseite (Hero, `index.html` / `de/index.html`): keine Kicker-Zeile mehr, zuerst der Slogan
  in Großschreibung wie im Text (EN „We built what will replace us.“, DE „Die Schöpfung überlebt ihren Schöpfer.“).
  Nicht in Kleinbuchstaben umwandeln. Zeitgebundene Zeilen darunter stehen in „Startseiten-Inhalte“.
- `preview.html` ist eine `noindex`-Kopie von `index.html` (zum Prüfen vor dem Veröffentlichen).
  Bei jeder Änderung an `index.html` auch `preview.html` angleichen.
- `#themen`: 2×2-Karten (`.topic`, Text in `p.desc`) plus breite Karte `.topic.wide` für visuell
  (Vorschaubild `assets/thumbs/cathedral.jpg`). Zähler „5 directories“ / „5 verzeichnisse“.
- Mobil (≤ 600 px): `.pipe .nw` darf umbrechen (Pipeline-Zeile unter der Hero), sonst scrollt die Seite seitlich.
- Wording: „Incidents“ statt „Probleme“ (Startseite, Docs).
- `projekte.html`: Repo-Karten, Thumbnails lokal in `assets/thumbs/`.
  Projekt-Unterseiten liegen in `projekte/` bzw. `de/projekte/` (z. B. `haus-jetenburg.html`, Pfade `../` bzw. `../../`,
  Menü/Fuß „projects“ mit `aria-current="true"`). Die Karte verlinkt dann auf die Unterseite („details →“), der
  GitHub-Link steht nur dort. Renderings als `ul.repos.renders` mit Vorschau in `assets/thumbs/<projekt>/`
  (640 px, EXIF weg), Link aufs Original-PNG im Repo (`raw.githubusercontent.com`).
- 3D-Modelle: `.glb` als Kopie in `site/assets/models/` (nie vom Repo laden), Block `figure.term.pic.m3d` mit
  `.stage[data-model]`, Standbild und Knopf. `site.js` lädt erst beim Klick `assets/vendor/three-viewer.min.js`
  (three.js, MIT, Lizenz daneben). Quelle `tools/viewer3d/viewer.js`, bauen mit `cd tools/viewer3d && npm install && npm run build`
  (`node_modules/` ist ignoriert). Neue `.glb` vorher prüfen: keine externen `uri`, keine Metadaten. Lokal testen
  nur über `python3 -m http.server` in `site/` (fetch geht nicht über `file://`).
- `musik.html`: Playlists mit mehr als 10 Titeln zeigen nur die ersten 10 (`p.cmd` „head -n 10“ + `<ol>`),
  der Rest steckt in `<details>` („tail -n +11“, `ol.rest` zählt ab 11). Top-200-Titel mit Anker `id="tNN"`
  (NN = Platz), auf die `a.rk`-Links aus Commodore/Audiophil zeigen: beim Umsortieren Anker, Link, Text
  `#NN` und `aria-label` mitziehen, EN und DE in gleicher Reihenfolge. Bxxxxx nicht in den Top 10.
- `visuell.html`: Bild als `figure.term.pic` (großes Bild ohne `decoding="async"`, Beschreibung, Download).
- `impressum.html`, `datenschutz.html` (geht von Hosting auf GitHub Pages aus, beide `noindex`).
- Fotos des Nutzers (z. B. aus GitHub-Repos) vor dem Einbau mit `magick … -auto-orient -strip` von EXIF/GPS befreien.
- Hell/Dunkel: `site/assets/theme.js` (in jedem `<head>`, auch Dokus über `build_doku.py`) setzt
  einen Knopf ins Menü (auto → Sonne → Mond) und `data-theme` auf `<html>`. Ohne Speicher: die Wahl
  steht als `?theme=` in der Adresse und wird an interne Links gehängt (datenschutz §4), außer an `download`-Links.
  Der Tooltip folgt `<html lang>` (DE/EN).
  Neue Farbregeln für Light immer für `@media light :root:not([data-theme=dark])` und `[data-theme=light]`.
- Stil in `site/assets/style.css` (in nummerierte Abschnitte gegliedert, am Ende `prefers-reduced-motion`).
  Mobil (≤ 600 px) ist der Kopf zweizeilig: oben Marke, Flaggen, Theme, darunter die Icon-Leiste. Innere Links in `.inc`-Karten brauchen
  `position:relative; z-index:1` (die Überschrift legt einen Overlay-Link über die Karte).

## Sprachen

- Englisch ist Standard: Root `site/` (`index.html`, `doku/`, `demo/`, Seiten). Deutsch liegt
  unter `site/de/` mit derselben Struktur (`de/index.html`, `de/doku/`, `de/impressum.html` …).
- Quellen: `pool/*` ist deutsch, `pool/en/*` ist englisch. `build_doku.py` erzeugt
  `site/de/doku/` aus `pool/` und `site/doku/` aus `pool/en/`. Demos (`DEMOS`) landen englisch in
  `site/demo/` mit englischer Linkleiste.
- Umschalter: Flaggen (inline SVG, `<span class="lang">`) im Kopf jeder Seite, nach `</nav>`.
  Jede Sprache hat eine eigene URL; keine Cookies, kein Speicher. `<html lang>` setzen.
- Neue Seite: in beiden Sprachen anlegen, Flaggen-Link ergänzen, Footer anpassen
  (`88% ai (inkl. slop)` bzw. `(incl. slop)`), Links in beiden Bäumen prüfen.
- Die zwei handgeschriebenen Dokus `nas-sata-controller-ausfall` und `radius-opnsense-unifi`
  werden vom Build nicht erzeugt. Sie liegen als Kopien in `site/doku/` (EN) und `site/de/doku/` (DE).
  Änderungen in beiden Dateien nachziehen.
  Pfade dort: in `site/doku/` (EN) `../assets/` für `theme.js`, Favicon und Stil; in `site/de/doku/` (DE)
  `../../assets/`. Falsche Pfade lassen `theme.js` ins Leere laufen, dann funktioniert der Dunkel-Modus nicht
  (passiert schon einmal). Der Kopf braucht das `.vlb .lang`-CSS (Flaggen), das der Build sonst mitliefert.
- Script-Ausgaben und Konfigurationsdateien in den Dokus bleiben in der Originalsprache
  (echte Artefakte), mit einem Hinweis auf der englischen Seite.

## Dokus und Demos aus `pool/`

`python3 tools/build_doku.py` erzeugt aus `pool/`:

- `pool/*.html` → `site/doku/`, `pool/<x>/*.html` → `site/doku/<x>/` mit Site-Kopf/-Fuß.
  Farben: `THEME` in `build_doku.py` überschreibt die CSS-Variablen der Pool-Dokus (alle
  bekannten Variablennamen) mit der Palette der Startseite (`PAL`, dark/light).
  Neue Doku mit anderen Variablennamen → `theme_vars()` ergänzen. Demos behalten ihre Retro-Farben.
  localStorage-Aufrufe und Google-Fonts-Links werden entfernt (Asserts gegen Storage und
  externe `src`/`<link>`; externe `<a>`-Links sind erlaubt → datenschutz §5 prüfen).
  Pool-Dateien mit Leerzeichen im Namen bekommen über das Dict `NAMES` einen sauberen
  Ausgabenamen (z. B. `headscale-vps.html`). Dateien im Set `SKIP` werden nicht gebaut
  (z. B. `headscale-neuer-vps.html`). PDFs in `pool/` werden von Hand in eine HTML-Doku
  im Stil der Headscale-Doku übertragen (z. B. `matrix-stack-vps.html`), eigener Text,
  nur Beispielwerte. Committet wird die HTML-Fassung, nicht die PDF; ungetestete Dokus
  bekommen oben eine `.note.warn` „Entwurf, ungetestet“.
- Vollbild-Demos (Dict `DEMOS`) → `site/demo/` ohne Doku-Kopf, mit kleiner Linkleiste
  (← über mich · ki-generiert · impressum · datenschutz). Google-Fonts-Links werden
  entfernt, Asserts gegen externe URLs und Storage. Textkorrekturen über die
  `REPLACE`-Liste; die Originale in `pool/` bleiben unverändert.
- Demos sind im Werdegang als `<a class="btw demo" href="demo/…">▶ demo</a>` verlinkt:
  - C116 → `demo/c116-rosette.html`
  - Amiga 500 → `demo/neon-raster.html`
  - Amiga 2000 → `demo/a2000-ncomm.html`
  - Arch-Derivat (Rolling Release) → `demo/aur-warnung.html`
- Neue Demo vorher komplett lesen: externe Loads, Storage, echte Namen/Nummern, Schadcode.

## Impressum

`tools/impressum/make_svg.py` (fontTools, JetBrains Mono) rendert
`tools/impressum/impressum.txt` (**gitignored**, enthält die Klardaten; Vorlage
`impressum.example.txt`) nach `site/assets/impressum.svg`, nur `<path>`, kein Text.
fontTools braucht eine venv (`python3 -m venv … && pip install fonttools`).
Nach Änderung `width`/`height` des `<img>` in `site/impressum.html` prüfen.
Das SVG hat feste helle Farben, die `.imprint`-Box ist in beiden Themes dunkel.

## Startseiten-Inhalte (zeitgebunden, Stand 2026-12)

Diese Zeilen sind Inhalt, keine Regeln, und veralten. Vor Änderungen prüfen, ob das Datum schon vorbei ist.

- Zähler: `Human is using ai since <span id="since" data-start="2026-09-22T00:00:00Z">`, Start des Zählers ist der
  Release von Opus 5.5 (laut Claude-Docs 22. September 2026, Uhrzeit unbekannt, deshalb 00:00 UTC).
  Der Zähler läuft über `assets/site.js` jede Sekunde, ohne Speicher.
  DE (`de/index.html`): Zeile `Mensch nutzt ki seit …` mit gleichem Zähler.
- Jahrestag: Zeile „25 years of oliverheld.com on December 7, 2026.“ am 2026-12-09 entfernt. Die Fader-Klasse
  `p.since.fade > span` steht weiter in `style.css` für künftige Zeilen.
- Funfact Domain: registriert 2001-12-07, erste eigene Website 21.11.2026. Steht als `whois`-Block in
  `#damals` (`ueber-mich.html`) und als neofetch-Zeile `domain`. Feste Daten statt „gestern“ o. Ä.
- neofetch-Box: `nas` (Debian, OMV, IronWolf 12tb), `disks` (toshiba n300 18tb · toshiba n300 6tb),
  Kommentar `# all disks contain 80% garbage` (DE: `# alle platten bestehen zu 80% aus müll`),
  `ghostwr.` mit `claude haiku 5.5` (das Modell, das die Seiten schreibt).
  Jede neofetch-Änderung auch in der `aria-label`-Beschreibung des `.term` nachziehen.

## Deploy

Erst nach „publish“ (bzw. „pub“). Der Remote `origin` ist HTTPS (`https://github.com/d3m0naz/h0me.git`);
SSH scheitert aus der Sandbox. `gh-pages` wird aus dem committeten `site/` gebaut: live geht nur, was committet ist.

`sh tools/deploy.sh` macht den Push-Teil (Schritte 2–4 unten) ohne den Credential-Helper-Umweg. Wenn der
Push über HTTPS nach Auth verlangt, den manuellen Block nehmen. Vorher committen, das Skript committet nicht.

```sh
git add <geänderte Dateien>          # nicht tools/__pycache__/ mitcommitten
git -c user.name=d3m0naz -c user.email=11614755+d3m0naz@users.noreply.github.com commit -m "…" -m "Co-Authored-By: Claude Haiku 5.5 <noreply@anthropic.com>"
git push origin main
git branch -f gh-pages "$(git subtree split --prefix site 2>/dev/null)"
git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push -f origin gh-pages
```

Danach warten, bis `gh api repos/d3m0naz/h0me/pages/builds/latest --jq .status` `built`
liefert (baut Pages nicht, `gh api -X POST repos/d3m0naz/h0me/pages/builds`), und live mit
`curl "https://oliverheld.com/…?v=$RANDOM"` prüfen (CDN-Cache hängt nach).
Keine Action, weil dem gh-Token der `workflow`-Scope fehlt.

DNS bei All-Inkl: Apex A auf 185.199.108–111.153, `www` CNAME `d3m0naz.github.io`,
Custom Domain über `site/CNAME`, HTTPS erzwungen.

## Werkzeuge

- Screenshots: `tools/shot/shot.swift` (WKWebView, mit `swiftc` kompilieren),
  `shot <datei|url> <out.png> <w> <h> [dark]`. Zum Scrollen eine Kopie mit
  `<script>scrollTo(…)</script>` nehmen. Canvas-/rAF-Inhalte erscheinen evtl. nicht.
- `tools/deploy.sh` (Push-Teil des Deploys, siehe oben).
- `grep` ist auf `rg` aliasiert (respektiert .gitignore) → `command grep` nutzen.
- Kein nacktes `sleep 60`, stattdessen `until …; do sleep 5; done`.
