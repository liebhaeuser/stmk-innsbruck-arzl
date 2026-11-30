# Webseite der Stadtmusikkapelle Innsbruck-Arzl

Statische Website auf Basis von [Bootstrap 5.3.9](https://getbootstrap.com/), ohne Build-Schritt.

## Seiten

| Datei | Inhalt |
| --- | --- |
| `index.html` | Startseite: Gruppenbild, Wer wir sind, Mach mit, Termine, Aktuelles, FAQ, Kontakt |
| `marthadoerfler.html` | Die Inntaler-Partie mit Text, Besetzung und Fotos |
| `impressum.html` | Verantwortlicher, Copyright und Haftung von der bisherigen Seite; Pflichtangaben noch offen |
| `datenschutz.html` | Verantwortlicher von der bisherigen Seite, Dienste an die neue Seite angepasst |

## Ansehen

`index.html` im Browser öffnen. Alle Schriften, Bootstrap, Bootstrap Icons und Bilder liegen im Repository (`vendor/`, `img/`), es wird kein CDN gebraucht. Nur die Google-Maps-Karte (nach Klick) und Links zu Konzertmeister und zur alten Seite gehen nach außen.

## Bilder

Alle Bilder liegen lokal in `img/`.

| Datei | Herkunft |
| --- | --- |
| `gruppenbild.jpg` | Gruppenfoto von der bisherigen Startseite, unten Rasen weg, oben Himmel ergänzt, 2400 × 1419 px |
| `logo.webp` | Vereinslogo, freigestellt mit transparentem Hintergrund |
| `marthadoerfler-weste.jpg`, `marthadoerfler-janker.jpg` | Fotos von der bisherigen Marthadörfler-Seite, 1860 px breit |
| `galerie/*.jpg`, `galerie/thumbs/*.jpg` | Gruppenbilder aus der Fotogalerie der bisherigen Seite (max. 2400 px) und Vorschaubilder 480 × 320 px |
| `chronik/*.jpg` | Fotos und Dokumente aus der gedruckten Chronik |
| `schriftzug-weiss.svg`, `schriftzug-blau.svg` | Schriftzug vom Plakat Frühjahrskonzert 2026, vektorisiert |

## Texte

Tonalität nach dem Vorbild des Notenblattl: warm und persönlich, Hochdeutsch mit Tiroler Begriffen, alle Besucherinnen und Besucher werden mit „du“ angesprochen (nur Impressum und Datenschutz mit „Sie“).

## Offen

- FAQ-Antwort zu Anfragen für die Marthadörfler
- Impressum ergänzen: Vereinsanschrift, ZVR-Zahl, vertretungsbefugte Person, Vereinszweck
- Datenschutz: Hosting-Anbieter ergänzen
- Termine aktuell halten oder aus Konzertmeister einbinden

## Fremdbibliotheken in `vendor/`

- Bootstrap 5.3.9 und Bootstrap Icons 1.11.3 (MIT-Lizenz)
- Schriften Source Serif 4 (Überschriften) und Mulish (Text) von Google Fonts (SIL Open Font License), `vendor/fonts/fonts.css`

## Termine

Auftritte und Proben stehen in `data/termine.json`. Neue Termine dort eintragen und danach

    python3 tools/termine.py

ausführen; das Skript schreibt die Listen in `index.html` (je die nächsten drei) und `termine.html` (alle kommenden) sowie die strukturierten Daten (schema.org MusicEvent) in `index.html`.

- Pflichtfelder: `datum` (JJJJ-MM-TT) und `titel`; optional `beginn` und `ende` (HH:MM), `ort`, `link`, `gemeinde` (Standard: Innsbruck).
- `"oeffentlich": true` markiert öffentliche Veranstaltungen; nur diese erscheinen in den strukturierten Daten.
- Auf der Seite blendet `js/termine.js` vergangene Termine aus und zeigt je Liste höchstens drei (`data-max`). Ohne JavaScript sind alle eingetragenen Termine sichtbar.
- Vergangene Termine können jederzeit aus der JSON-Datei gelöscht werden.
- Der pre-commit-Hook prüft mit `--check`, ob `index.html` zur JSON-Datei passt.

## Änderungen (Changelog)

`changelog.html` listet kompakt, was sich an der Webseite geändert hat (Link „Änderungen“ im Footer aller Seiten). Neue Einträge oben unter dem jeweiligen Datum einfügen, je Eintrag eine Zeile mit der Art `Neu`, `Geändert` oder `Behoben`. Die Seite ist nur für die Umsetzungsphase gedacht und auf `noindex` gesetzt.

## Dark Mode

Die Seite folgt automatisch der Systemeinstellung (hell/dunkel); im Footer lässt sich unter „Darstellung“ Hell, Dunkel oder Automatisch wählen. `js/darstellung.js` steht im `<head>` jeder Seite, setzt `data-bs-theme` auf `<html>` und merkt sich die Wahl im Local Storage.

- Farben in `css/style.css` nicht direkt als `#fff` oder `var(--smk-blau)` für Schrift setzen, sondern über die Rollen-Variablen (`--smk-grund`, `--smk-flaeche`, `--smk-titel`, `--smk-akzent`, `--smk-linie`, `--smk-hell` …). Sie werden im Block „Dark Mode“ am Ende umdefiniert.
- Logo und QR-Codes behalten im Dark Mode ihren weißen Hintergrund.
- Neue Seiten brauchen `<script src="js/darstellung.js"></script>` im `<head>` und den Darstellungs-Schalter im Footer.

## Easter Egg

Auf `jugendbanda.html`: fünfmal schnell aufs Foto tippen (es wechselt dabei wie beim Instrumentenkarussell die Bilder, `js/wechselbild.js`) → Tusch der Jugendbanda (`audio/tusch.mp3`, zugeschnitten aus der Aufnahme; falls sie nicht abspielt, ein künstlicher Tusch per Web Audio) und Notenschlüssel-Regen (`js/easteregg.js`, Stil in `css/style.css`). Bei „reduzierter Bewegung“ erscheint statt des Regens nur ein kurzer Hinweis. Bewusst nicht im Changelog.

## Navigationsmenü

Das Menü wird zentral in `tools/navigation.py` gepflegt und von dort in alle Seiten geschrieben (aktuelle Seite wird automatisch markiert):

```
python3 tools/navigation.py          # Menü in alle Seiten schreiben
python3 tools/navigation.py --check  # prüfen, ob alle Seiten gleich sind
```

Aufbau (`MENUE`): Termine · Mitmachen ▾ · Kapelle ▾ · Notenblattl · Kontakt, dazu der rote Button und Facebook/Instagram. Ab 992 px steht das Menü nebeneinander, darunter als Hamburger-Menü.

Der rote Button (`CTA`) zeigt standardmäßig „Mitspielen“. Im Zeitraum `SAISON` (von–bis, einschließlich) tauscht `js/main.js` Text und Ziel aus, derzeit bis 22. Februar 2027 auf „Instrumentenkarussell“. Für die nächste Saison nur `SAISON` anpassen und das Skript ausführen.

Neue Seiten in `SEITEN` eintragen. Ein lokaler Git-Hook (`.git/hooks/pre-commit`) bricht einen Commit ab, wenn eine Seite abweicht.

## Vor dem Go-live zurückstellen

- `changelog.html` und den Footer-Link „Änderungen“ entfernen (Seite auch aus `SEITEN` in `tools/navigation.py` streichen), falls das Changelog nicht öffentlich bleiben soll.
- E-Mail-Links (`mailto:`) und die Ziele der Formulare (`js/karussell.js` und `js/mitspielen.js`, jeweils `var ziel`) zeigen vorläufig auf die Testadresse liebhaeuser@mailbox.org. Sichtbar stehen die echten Vereinsadressen. Vor dem Livegang wieder auf obmann@ bzw. jugend@musik-innsbruck-arzl.at stellen.
- Mitspielen-Formular (`js/mitspielen.js`): Zieladresse für Anfragen zum Mitspielen steht noch nicht fest – vor dem Livegang eintragen.
- Notenblattl: Die PDFs aller Ausgaben liegen noch auf dem Jimdo-Server (`/app/download/…`). Wenn die neue Seite Jimdo ablöst, brechen diese Links – PDFs vorher herunterladen, z. B. nach `downloads/notenblattl/` legen und die Links in `notenblattl.html` umstellen.
- Vorschauseiten nicht mit hochladen bzw. löschen: `vorschau-hero.html`, `vorschau-mitglieder.html`, `chronik-vorschau.html` (haben `noindex`) und `index-new.html` (ohne `noindex`).
- Fehlerseite `404.html`, `robots.txt` und `sitemap.xml` anlegen – was davon nötig ist und wie die Fehlerseite eingebunden wird, hängt vom Hosting ab.
- Menü „Kapelle › Über uns“ führt als einziger Kapelle-Punkt auf einen Abschnitt der Startseite: entscheiden, ob die Mitglieder-Seite (Vorschau `vorschau-mitglieder.html`) live geht und dort einen eigenen Menüpunkt bekommt.
- Impressum: Platzhalter „[ToDo: Vereinszweck laut Statuten ergänzen]“ durch den Vereinszweck aus den Statuten ersetzen (auch auf Jimdo, siehe Repo stmk-innsbruck-arzl-jimdo).
- Marthadörfler hat als einzige Unterseite ein Foto als Kopfbereich statt des blauen Seitenkopfs – bewusst so gelassen, bei Bedarf angleichen.
