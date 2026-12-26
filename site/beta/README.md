# oliverheld.com: Redesign (Beta)

Statische Seiten, HTML und CSS, kein Build, kein JavaScript. Der Projektfilter läuft über `:has()`;
ältere Browser zeigen immer alle Projekte.

- `index.html`, `projekte.html`: Englisch
- `de/index.html`, `de/projekte.html`: Deutsch
- `assets/css/`: `base.css` (Farben, Schrift), `layout.css` (Raster), `components.css` (Bausteine)
- `assets/images/projects/`: Bilder als AVIF mit JPEG-Ersatz. Herkunft und Lizenzen: `CREDITS.md`

## Lokal ansehen

`index.html` im Browser öffnen. Eine Installation ist nicht nötig.
Anleitungen, Musik, Bilder, Über mich, Impressum und Datenschutz verweisen auf die bestehenden Seiten
eine Ebene höher. Im ZIP sind sie enthalten.

## Veröffentlichen

Der Ordner liegt unter `site/beta/` und geht mit dem nächsten Deploy der Website unter `/beta/` online
(siehe `CLAUDE.md` im Repository). Die Seiten tragen `noindex`.

Beim Umzug in die Wurzel:

1. `noindex` entfernen, `canonical` und `hreflang` (en, de, x-default) ergänzen.
2. Verweise `../` (Englisch) und `../../de/` (Deutsch) auf die übrigen Seiten anpassen.
