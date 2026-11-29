#!/usr/bin/env python3
"""Termine aus data/termine.json in index.html und termine.html übernehmen.

    python3 tools/termine.py          # index.html aktualisieren
    python3 tools/termine.py --check  # nur prüfen (pre-commit)

Geschrieben werden alle eingetragenen Termine, sortiert nach Datum, sowie die
schema.org-MusicEvents für öffentliche Auftritte. Welche Termine sichtbar sind
(keine vergangenen, höchstens drei je Liste), entscheidet js/termine.js im Browser.
"""
import html
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
DATEN = ROOT / "data" / "termine.json"
SEITE = ROOT / "index.html"
SEITEN = [ROOT / "index.html", ROOT / "termine.html"]  # Seiten mit Terminlisten
TZ = ZoneInfo("Europe/Vienna")
VEREIN = {"@id": "https://www.musik-innsbruck-arzl.at/#verein"}
MONATE = ["Jän", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
TAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
ZEIT = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


def fehler(text):
    sys.exit(f"data/termine.json: {text}")


def pruefen(liste, name):
    for i, t in enumerate(liste, 1):
        wo = f"{name} Nr. {i}"
        if not t.get("titel"):
            fehler(f"{wo}: titel fehlt")
        try:
            t["_datum"] = date.fromisoformat(t.get("datum", ""))
        except ValueError:
            fehler(f"{wo} ({t['titel']}): datum muss JJJJ-MM-TT sein")
        for feld in ("beginn", "ende"):
            if feld in t and not ZEIT.match(t[feld]):
                fehler(f"{wo} ({t['titel']}): {feld} muss HH:MM sein")
        if "ende" in t and "beginn" not in t:
            fehler(f"{wo} ({t['titel']}): ende ohne beginn")
    return sorted(liste, key=lambda t: (t["_datum"], t.get("beginn", "")))


def eintrag(t, intern):
    d = t["_datum"]
    e = html.escape
    ende = f"{d.isoformat()}T{t.get('ende', '23:59')}"
    info = TAGE[d.weekday()]
    if t.get("beginn"):
        info += f", {t['beginn']}" + (f"–{t['ende']}" if t.get("ende") else "") + " Uhr"
    if t.get("ort"):
        info += f" · {e(t['ort'])}"
    klasse = "termin termin-intern" if intern else "termin"
    datum = (f'<time class="termin-datum" datetime="{d.isoformat()}"><span class="tag">{d.day}</span>'
             f'<span class="monat">{MONATE[d.month - 1]} {d.year}</span></time>')
    if t.get("link"):
        titel = (f'<div class="termin-titel">{e(t["titel"])}<i class="bi bi-box-arrow-up-right ms-1" aria-hidden="true"></i>'
                 f'<span class="visually-hidden"> (öffnet Konzertmeister)</span></div>'
                 if "konzertmeister" in t["link"] else
                 f'<div class="termin-titel">{e(t["titel"])}<i class="bi bi-box-arrow-up-right ms-1" aria-hidden="true"></i>'
                 f'<span class="visually-hidden"> (öffnet in neuem Fenster)</span></div>')
        kopf = f'<a class="{klasse}" href="{e(t["link"])}" target="_blank" rel="noopener" data-ende="{ende}">'
        fuss = "</a>"
    else:
        titel = f'<div class="termin-titel">{e(t["titel"])}</div>'
        kopf = f'<div class="{klasse}" data-ende="{ende}">'
        fuss = "</div>"
    return (f'            {kopf}\n              {datum}\n'
            f'              <div>{titel}<div class="small">{info}</div></div>\n            {fuss}\n')


def liste(eintraege, intern, leer):
    teile = "".join(eintrag(t, intern) for t in eintraege)
    return (f'\n{teile}            <p class="termine-leer small mb-0" hidden>{leer}</p>\n          ')


def zeitpunkt(t, feld):
    h, m = map(int, t[feld].split(":"))
    d = t["_datum"]
    return datetime(d.year, d.month, d.day, h, m, tzinfo=TZ).isoformat()


def event(t):
    gemeinde = t.get("gemeinde", "Innsbruck")
    adresse = {"@type": "PostalAddress", "addressLocality": gemeinde}
    if gemeinde == "Innsbruck":
        adresse["postalCode"] = "6020"
    adresse["addressCountry"] = "AT"
    ev = {
        "@type": "MusicEvent",
        "name": t["titel"],
        "startDate": zeitpunkt(t, "beginn") if t.get("beginn") else t["_datum"].isoformat(),
        "eventStatus": "https://schema.org/EventScheduled",
        "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
        "location": {"@type": "Place",
                     "name": t.get("ort") or ("Innsbruck-Arzl" if gemeinde == "Innsbruck" else gemeinde),
                     "address": adresse},
        "organizer": VEREIN,
        "performer": VEREIN,
    }
    if t.get("ende"):
        ev["endDate"] = zeitpunkt(t, "ende")
    if t.get("link"):
        ev["url"] = t["link"]
    return ev


def bereich(text, name, inhalt):
    muster = re.compile(rf"(<div class=\"termine-liste\" data-termine=\"{name}\"[^>]*>).*?(</div><!-- /termine:{name} -->)", re.S)
    if not muster.search(text):
        sys.exit(f"index.html: Bereich termine:{name} nicht gefunden")
    return muster.sub(lambda m: m.group(1) + inhalt + m.group(2), text, count=1)


def main():
    daten = json.loads(DATEN.read_text(encoding="utf-8"))
    auftritte = pruefen(daten.get("auftritte", []), "auftritte")
    proben = pruefen(daten.get("proben", []), "proben")

    leer_a = "Derzeit sind keine Auftritte eingetragen."
    leer_p = "Derzeit sind keine Proben eingetragen."
    geaendert = []
    for seite in SEITEN:
        alt = seite.read_text(encoding="utf-8")
        neu = bereich(alt, "auftritte", liste(auftritte, False, leer_a))
        neu = bereich(neu, "proben", liste(proben, True, leer_p))
        if seite == SEITE:
            m = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', neu, re.S)
            ld = json.loads(m.group(2))
            graph = [g for g in ld["@graph"] if g.get("@type") != "MusicEvent"]
            graph += [event(t) for t in auftritte if t.get("oeffentlich")]
            ld["@graph"] = graph
            neu = neu[:m.start(2)] + json.dumps(ld, ensure_ascii=False, indent=2) + neu[m.end(2):]
        if neu != alt:
            geaendert.append(seite.name)
            if "--check" not in sys.argv:
                seite.write_text(neu, encoding="utf-8")
    if "--check" in sys.argv:
        if geaendert:
            sys.exit(f"{', '.join(geaendert)} passt nicht zu data/termine.json – bitte python3 tools/termine.py ausführen")
        print(f"Termine geprüft: {len(auftritte)} Auftritte, {len(proben)} Proben")
        return
    print(f"{', '.join(s.name for s in SEITEN)}: {len(auftritte)} Auftritte, {len(proben)} Proben")


if __name__ == "__main__":
    main()
