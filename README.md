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
- Schriften Cormorant Garamond und Mulish von Google Fonts (SIL Open Font License), `vendor/fonts/fonts.css`

## Navigationsmenü

Das Menü wird zentral in `tools/navigation.py` gepflegt und von dort in alle Seiten geschrieben (aktuelle Seite wird automatisch markiert):

```
python3 tools/navigation.py          # Menü in alle Seiten schreiben
python3 tools/navigation.py --check  # prüfen, ob alle Seiten gleich sind
```

Neue Seiten in `SEITEN` eintragen. Ein lokaler Git-Hook (`.git/hooks/pre-commit`) bricht einen Commit ab, wenn eine Seite abweicht.

## Vor dem Go-live zurückstellen

- E-Mail-Links (`mailto:`) und das Ziel des Anmeldeformulars (`js/karussell.js`, `var ziel`) zeigen vorläufig auf die Testadresse liebhaeuser@mailbox.org. Sichtbar stehen die echten Vereinsadressen. Vor dem Livegang wieder auf obmann@ bzw. jugend@musik-innsbruck-arzl.at stellen.
