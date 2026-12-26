# oliverheld.com: Redesign (Beta)

Statische Seiten, HTML und CSS. Eigenes JavaScript gibt es nur für das 3D-Modell (`assets/js/model.js`), dazu
die Skripte in den Dokus (Kopieren, Inhaltsverzeichnis, Diagramm). Ohne JavaScript bleiben alle Inhalte außer
dem Diagramm und dem drehbaren Modell nutzbar. Der Projektfilter läuft über `:has()`, ältere Browser zeigen
immer alle Projekte.

- Englisch in der Wurzel, Deutsch in `de/`, gleiche Dateinamen wie auf der bestehenden Website
- `assets/css/`: `base.css` (Farben, Schrift), `layout.css` (Raster), `components.css` (Bausteine), `doku.css` (Dokus)
- `doku/`, `de/doku/`, `demo/`: erzeugt, nicht von Hand ändern (siehe unten)
- Bildherkunft und Lizenzen: `CREDITS.md`

## Dokus und Demos

`python3 tools/build_beta_doku.py` (im Repository) übernimmt sie aus `site/doku/`, `site/de/doku/` und `site/demo/`.
Kopf und Fuß kommen aus `docs.html`. Nach Änderungen an einer Doku oder am Menü erneut ausführen.
Die Demos behalten ihr eigenes Aussehen.

## Lokal ansehen

`index.html` im Browser öffnen. Eine Installation ist nicht nötig. Nur das 3D-Modell braucht einen Webserver,
zum Beispiel `python3 -m http.server` im Ordner `site/`.

## Veröffentlichen

Der Ordner liegt unter `site/beta/` und geht mit dem nächsten Deploy der Website unter `/beta/` online
(siehe `CLAUDE.md` im Repository). Die Seiten tragen `noindex`.

Beim Umzug in die Wurzel:

1. `noindex` entfernen (außer Impressum und Datenschutz), `canonical` und `hreflang` (en, de, x-default) ergänzen.
2. Gemeinsam genutzte Dateien außerhalb der Beta: `../assets/impressum.svg`, `../assets/models/`, `../assets/vendor/`,
   `../assets/thumbs/jetenburg/`, `../gfx/`. Pfade um eine Ebene kürzen.
3. `404.html` im neuen Design anlegen. GitHub Pages nutzt nur die in der Wurzel.
4. `build_beta_doku.py` und `build_doku.py` zusammenführen.
