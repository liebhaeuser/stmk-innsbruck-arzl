#!/usr/bin/env python3
"""Erzeugt chronik-vorschau.html: chronik.html plus hervorgehobene Ergänzungen.

Quellen der Ergänzungen:
  - OCR des Chronik-PDFs (chronicle/Chronik der Stadtmusikkapelle Innsbruck-Arzl.pdf),
    Inhalte, die in der Text-Zusammenfassung (chronicle/*.txt) fehlen
  - Arzler Notenblattl 2009–2026 (Kapellmeister, Obmänner, Ehrenmitglieder, Ereignisse ab 2008)

Alles Neue trägt die Klasse "neu". Aufruf aus dem Repo-Stamm:
    python3 tools/chronik_vorschau.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "chronik.html"
DST = ROOT / "chronik-vorschau.html"

BADGE = '<span class="neu-badge">neu</span>'


def q(text):
    """Quellenhinweis."""
    return f'<span class="neu-quelle">{text}</span>'


def neu(text, quelle):
    return f' <span class="neu">{text} {q(quelle)}</span>'


# --- Ergänzungen zu bestehenden Einträgen (Jahr-Marker -> Text, Quelle) ---------
ANHAENGEN = [
    ("1908 <span", "Die Gemeinde schenkt der Musikkapelle einen Kirschbaum in der „Fill“.", "Chronik-PDF"),
    ("1928</p>", "Die Festrede hält Hans Gräßle; die Original-Einladung zum Fest gilt als Beleg für den Bestand der Kapelle schon 1803. "
                 "Weiters: Bundesmusikfest in Amras (22.07.) und Wertungsspiel in Hall; Obmann ist Albert Hosp.", "Chronik-PDF"),
    ("1933</p>", "Der Wien-Reise widmet die Original-Chronik elf Seiten.", "Chronik-PDF"),
    ("1939–1946", "Obmann ist 1939 Albert Tusch, Kapellmeister Toni Pfeifhofer.", "Chronik-PDF, Bildlegende"),
    ("1947 <span", "Weiterer Ausschuss: Obmann-Stellvertreter Gottfried Gritscher, Schriftführer Albin Pernlochner, "
                   "Kassier Josef Gritscher, Noten- und Zeugwarte Emmerich Wach und Max Heiß, Beiräte Albert Tusch und Franz Wach.",
     "Chronik-PDF; Notenblattl 2023"),
    ("1953</p>", "Warum gerade ein bayerischer Hut? Den könne man in der Freizeit nicht tragen, lautete damals das Argument.", "Chronik-PDF"),
    ("1966</p>", "Ein verregnetes Jahr: Fast alle Ausrückungen fielen ins Wasser.", "Chronik-PDF"),
    ("1969</p>", "Richard Stern wird Obmann.", "Chronik-PDF"),
    ("1970</p>", "Tod von Altkapellmeister Walter Riedl, der 1932 auch die Musikkapelle Schwendt gegründet hatte.", "Chronik-PDF"),
    ("1979</p>", "Ausrückung beim Besuch von Bischof Paulus Rusch zur Einweihung des Pfarrhauses.", "Chronik-PDF"),
    ("1980</p>", "Anekdote: Vizekanzler Hannes Androsch gibt Marketenderin Edith Felderer ein Bussl.", "Chronik-PDF"),
    ("1985</p>", "Tod von Altkapellmeister Hans Gräßle (Dezember); Einweihung eines Wegkreuzes.", "Chronik-PDF"),
    ("1990</p>", "Empfänge für Ringer-Delegationen und Umrahmung eines Seniorenkongresses.", "Chronik-PDF"),
    ("1991</p>", "Albert Löffler wird Ehrenmitglied; Tod von Ehrenobmann Albert Tusch und von Richard Stern.", "Chronik-PDF"),
    ("1992</p>", "Auftritt beim Hubertusmarkt; Empfang für Bundespräsident Klestil.", "Chronik-PDF"),
    ("1993</p>", "Das renovierte Kalvarienbergkirchlein wird gesegnet. Beim Zeltfest spielen auch Combo Delago und das Grenzland Sextett, rund 3.000 Besucher kommen.", "Chronik-PDF"),
    ("1994</p>", "Zur neuen Uniform meint Kommerzialrat Niescher: „Der Schneider habe Mut bewiesen!“ – und zahlt die Hüte. "
                 "Weil Kapellmeister Schnitzer erkrankt, dirigiert Herbert Ebenbichler schon drei Tage nach seiner Wahl.", "Chronik-PDF"),
    ("1995</p>", "Firstfeier des Feuerwehrhauses; Pfarrer Hans Posch (seit 1962) wird verabschiedet, Pfarrer Eppacher begrüßt. "
                 "Das erste <em>Notenblattl</em> gestalten Jörg Trenkwalder, Herbert Ebenbichler, Wolfgang Fasser, Hans Beck und Manfred Putz.", "Chronik-PDF"),
    ("1996</p>", "Die Wahl von Hans Beck zum Obmann erfolgt am 11.12.; Auftritte u. a. in Kössen, bei 150 Jahre Landestheater und 150 Jahre Mühlau.", "Chronik-PDF"),
    ("1999</p>", "Ständchen zu 25 Jahre Gleirschtaler; Adventsingen unter der Leitung von Manfred Putz.", "Chronik-PDF"),
    ("2002</p>", "Zum Ausschuss gehören u. a. Max Stern, Bernhard und Günther Thurner, Toni und Andreas Löffler, Alois Weger, Herbert Slamik und Martin Egg; "
                 "Beiräte sind Jörg Trenkwalder, Manfred Putz und Wolfgang Fasser.", "Chronik-PDF"),
    ("2004</p>", "Ehrenkapellmeister Alois Larcher feiert seinen 70er; Maria Wach und Altkapellmeister Josef Schimon werden verabschiedet.", "Chronik-PDF"),
    ("2005</p>", "Aufzeichnungen, die Dieter Feil findet, reichen bis 1767 zurück: Die Kapelle könnte älter sein als angenommen.", "Chronik-PDF"),
]

# --- Neue Einträge in bestehenden Zeitleisten (vor Jahr-Marker einfügen) ----------
def li(jahr, text, quelle):
    return (f'<li class="neu"><p class="chronik-jahr">{jahr} {BADGE}</p>'
            f'<p class="mb-0">{text} {q(quelle)}</p></li>\n        ')


EINFUEGEN = [
    ("1843 <span", li("1840", "Pfarrer Franz Hofer beginnt die Pfarrchronik, eine der wichtigsten Quellen zur frühen Musikgeschichte Arzls.", "Chronik-PDF")),
    ("1921 <span", li("1919", "Lehrer Walter Riedl aus Südtirol übernimmt die Kapelle.", "Chronik-PDF")),
    ("1939–1946", li("1937", "Ehrenurkunden-Übergabe an die Gemeinde Arzl durch Erzherzog Eugen und Prinzessin Adelheid; "
                             "Begräbnis von Landeshauptmann Dr. Stumpf; Aufmarsch beim Besuch von Bundeskanzler Dr. Schuschnigg.", "Chronik-PDF")),
    ("1963</p>", li("1962", "Pfarrer Hans Posch kommt nach Arzl und bleibt bis 1995.", "Chronik-PDF")),
]

# --- Kapellmeister-Tabelle --------------------------------------------------------
def tr(zeit, name, rolle, quelle):
    return (f'<tr class="neu"><td class="text-nowrap">{zeit}</td><td><strong>{name}</strong> {BADGE}</td>'
            f'<td>{rolle} {q(quelle)}</td></tr>\n            ')


KM_NEU = (
    tr("2009–2012/13", "Martin Rainer", "Kapellmeister, Klarinettist und Komponist (<em>Stroke of Fate</em> für die Arzler), danach bei den Wiener Symphonikern. "
       "Startjahr widersprüchlich: 2009 bzw. 2011", "Notenblattl 2015, 2025")
    + tr("2013–2014", "Stephan Moosmann", "Interimistischer Kapellmeister, Jugendreferent seit 2012", "Notenblattl 2015")
    + tr("2014–2024", "Mag. Josef (Joe) Laube", "Kapellmeister, heute Jugendkapellmeister", "Notenblattl 2015, 2024, 2025")
    + tr("seit 2025", "Maximilian Pfülb", "Kapellmeister (aus Roth bei Nürnberg)", "Notenblattl 2024 Herbst, 2025")
)

# --- Neue Abschnitte --------------------------------------------------------------
def orow(zeit, name, notiz, quelle):
    return (f'<tr><td class="text-nowrap">{zeit}</td><td><strong>{name}</strong></td>'
            f'<td>{notiz} {q(quelle)}</td></tr>\n')


OBMAENNER = f'''  <section id="obmaenner" class="neu-abschnitt">
    <div class="container" style="max-width: 960px">
      <p class="eyebrow mb-2">Vereinsführung {BADGE}</p>
      <h2 class="display-6 mb-3">Obmänner</h2>
      <p class="mb-4">Aus Chronik und Notenblattl zusammengetragen. Die Lücken und manche Jahreszahlen sind noch zu prüfen.</p>
      <div class="table-responsive">
        <table class="table chronik-tabelle align-middle mb-0">
          <caption class="visually-hidden">Obmänner der Musikkapelle Arzl</caption>
          <thead><tr><th scope="col">Zeitraum</th><th scope="col">Name</th><th scope="col">Anmerkung</th></tr></thead>
          <tbody>
{orow("um 1928", "Albert Hosp", "laut Bildlegende Jubiläumsfoto 1928", "Chronik-PDF")}{orow("um 1931", "Franz Wach", "zugleich Bürgermeister; erstes Vereinsstatut", "Notenblattl 2023")}{orow("um 1939", "Albert Tusch", "später Ehrenobmann († 1991)", "Chronik-PDF")}{orow("ab 1947", "Adalbert Vogler", "Wiedergründung nach dem Krieg", "Chronik-PDF")}{orow("ab 1969", "Richard Stern", "† 1991", "Chronik-PDF")}{orow("1971–1976, 2002–2003", "Reinhold Albert Tusch", "seit 2012 Ehrenobmann", "Notenblattl 2012, 2026")}{orow("bis 1996", "Jörg Trenkwalder", "", "Chronik-PDF")}{orow("1996–2001", "Hans Beck", "gewählt am 11.12.1996, Rücktritt 2001", "Chronik-PDF")}{orow("ab 2003", "Dietmar Löffler", "", "Chronik-PDF; Notenblattl 2009")}{orow("etwa 2007–2015", "Manfred Putz", "37 Jahre im Ausschuss; Beginn der Amtszeit unsicher", "Notenblattl 2012, 2016")}{orow("2015–2022", "DI (FH) Johann Egg jun.", "sieben Jahre Obmann", "Notenblattl 2016, 2023")}{orow("2022–2026", "Josef Putz", "Stellvertreter Clemens Trenkwalder; Übergabe am 20.01.2026", "Notenblattl 2023, 2026")}{orow("seit 2026", "– (TBVM)", "Team-basiertes Vereinsmanagement statt Obmann", "Notenblattl Frühjahr 2026")}{orow("Ehrenobmann 1960", "Dr. Heinrich Drimmel", "Unterrichtsminister († 1992)", "Chronik")}          </tbody>
        </table>
      </div>
    </div>
  </section>

'''

def eh(name, notiz, quelle):
    return f'<li><strong>{name}</strong> – {notiz} {q(quelle)}</li>\n'


EHREN = f'''  <section id="ehrenmitglieder" class="section-alt neu-abschnitt">
    <div class="container" style="max-width: 960px">
      <p class="eyebrow mb-2">Auszeichnungen {BADGE}</p>
      <h2 class="display-6 mb-3">Ehrenmitglieder</h2>
      <p class="mb-4">Genannt in Chronik und Notenblattl, ohne Anspruch auf Vollständigkeit.</p>
      <ul class="ehren-liste list-unstyled mb-0">
{eh("Prof. Fritz Prior", "LH-Stellvertreter, 1975", "Chronik")}{eh("Albert Löffler", "1991", "Chronik-PDF")}{eh("Wendelin Weingartner", "Landeshauptmann, 1995", "Chronik")}{eh("Ing. Hansjörg (Jörg) Trenkwalder", "langjähriger Obmann", "Notenblattl 2012")}{eh("Wolfgang Schöpf", "", "Notenblattl 2012, 2013")}{eh("Manfred Hofer", "2011", "Notenblattl 2013")}{eh("Günther Löffler", "2011", "Notenblattl 2016")}{eh("Herbert Slamik", "ehemaliger Notenarchivar, 2011/12", "Notenblattl 2012, 2018")}{eh("Ing. Hans (Johann) Stern", "2012; 2026 seit 70 Jahren Mitglied", "Notenblattl 2012, 2026")}{eh("Hans Egg sen.", "nach über 60 Jahren 2023 verabschiedet", "Notenblattl 2018, 2023")}{eh("Gottfried Gritscher", "67,5 Jahre Mitglied, † vor 2018", "Notenblattl 2018")}{eh("Wolfgang Fasser", "November 2023", "Notenblattl 2024")}      </ul>
    </div>
  </section>

'''

def zli(jahr, text, quelle):
    return f'        <li><p class="chronik-jahr">{jahr}</p><p class="mb-0">{text} {q(quelle)}</p></li>\n'


HEUTE = f'''  <section id="zeit-2008" class="neu-abschnitt">
    <div class="container" style="max-width: 960px">
      <p class="eyebrow mb-2">2008 bis heute {BADGE}</p>
      <h2 class="display-6 mb-4">Die jüngste Vergangenheit</h2>
      <ol class="chronik-zeitleiste list-unstyled mb-0">
{zli("2009", "Martin Rainer übernimmt als Kapellmeister.", "Notenblattl 2025")}{zli("2010", "Konzertwertungsspiel in Absam mit <em>Stroke of Fate</em>, das Martin Rainer für die Arzler komponiert hat.", "Notenblattl 2015, 2025")}{zli("2011–2012", "Neue Ehrenmitglieder: Manfred Hofer, Günther Löffler, Herbert Slamik und Hans Stern; Reinhold Tusch wird Ehrenobmann. Stephan Moosmann wird Jugendreferent.", "Notenblattl 2012, 2013, 2015")}{zli("2013", "Martin Rainer wechselt zu den Wiener Symphonikern, Stephan Moosmann leitet die Kapelle interimistisch. Im Herbst entstehen Aufnahmen für eine CD.", "Notenblattl 2015")}{zli("2014", "Mag. Joe Laube wird Kapellmeister.", "Notenblattl 2015")}{zli("2015", "Nach 37 Jahren im Ausschuss legt Obmann Manfred Putz sein Amt zurück, Johann Egg jun. folgt ihm nach.", "Notenblattl 2016")}{zli("2022", "Im Dezember übergibt Johann Egg jun. nach sieben Jahren an Josef Putz; Obmann-Stellvertreter wird Clemens Trenkwalder. Reinhold Tusch erhält für 70 Jahre Mitgliedschaft das Verdienstzeichen in Gold.", "Notenblattl 2023")}{zli("2023", "Goldmedaille (1. Preis) in Leistungsstufe C beim Konzertwertungsspiel des Musikbezirks Innsbruck-Stadt, Sonderpreis für das Trompetenregister. Wolfgang Fasser wird Ehrenmitglied.", "Notenblattl Herbst 2023, 2024")}{zli("2024", "Tiroler Uraufführung von <em>Bungert – Die Streuobstwiese</em> (Stefan Unterberger) beim Frühjahrskonzert. Joe Laube feiert zehn Jahre als Kapellmeister, die Nachfolge ist geregelt. Die Probenplanung läuft jetzt über die App Konzertmeister.", "Notenblattl 2024, Herbst 2024")}{zli("2025", "Maximilian Pfülb aus Roth bei Nürnberg wird Kapellmeister. Die Kapelle startet einen eigenen Instagram-Kanal.", "Notenblattl 2025")}{zli("2026", "Am 20. Jänner gibt Josef Putz die Obmannfunktion ab: Seither führt ein Team-basiertes Vereinsmanagement (TBVM) die Kapelle. Frühjahrskonzert mit Gitarrensolist Jacob Geier; Konzert beim Josef-Klier-Blasmusikfestival in Roth (25.05.). Hans Stern ist seit 70 Jahren Mitglied.", "Notenblattl 2025 Herbst, 2026")}      </ol>
    </div>
  </section>

'''

LEGENDE = f'''
  <div class="neu-legende">
    <div class="container" style="max-width: 960px">
      <p class="mb-1"><strong>Vorschau:</strong> Gelb markiert ist alles, was gegenüber der aktuellen Chronik neu ist {BADGE}.</p>
      <p class="small mb-0">Quellen: Texterkennung des Chronik-PDFs (Inhalte, die in der Zusammenfassung fehlen) und die Ausgaben des <em>Arzler Notenblattl</em> 2009–2026.
      Namen aus der Texterkennung und erschlossene Jahreszahlen bitte noch gegenlesen. <a href="chronik.html">Zur aktuellen Chronik</a></p>
    </div>
  </div>
'''

STYLE = '''  <style>
    .neu-legende { background: #fff3b0; border-bottom: 1px solid #e6d27a; padding: 1rem 0; }
    .neu { background: #fff3b0; box-decoration-break: clone; -webkit-box-decoration-break: clone; padding: 0 .15em; }
    li.neu, tr.neu > td { background: #fff6c7; }
    .chronik-zeitleiste li.neu { padding-top: .6rem; padding-right: .8rem; margin-bottom: 1rem; border-radius: 2px; }
    .neu-abschnitt { background-image: linear-gradient(90deg, #f2d64b 0 6px, transparent 6px); }
    .neu-badge { display: inline-block; font-family: Mulish, system-ui, sans-serif; font-size: .7rem; font-weight: 700;
      text-transform: uppercase; letter-spacing: .05em; background: #f2d64b; color: #1f2f4f; padding: .1rem .4rem;
      border-radius: 2px; vertical-align: middle; }
    .neu-quelle { display: inline-block; font-size: .75rem; color: #6b6b6b; font-style: italic; }
    .neu-quelle::before { content: "("; } .neu-quelle::after { content: ")"; }
    .chronik-sprung a.neu-sprung { background: #fff3b0; color: #1f2f4f; }
    .ehren-liste li { padding: .45rem 0; border-bottom: 1px solid rgba(31,47,79,.12); }
  </style>
'''


def ersetze(html, alt, neu_text, anzahl=1):
    if html.count(alt) < 1:
        raise SystemExit(f"Marker nicht gefunden: {alt!r}")
    return html.replace(alt, neu_text, anzahl)


def main():
    html = SRC.read_text(encoding="utf-8")

    html = ersetze(html, '<link href="css/style.css" rel="stylesheet">',
                   '<link href="css/style.css" rel="stylesheet">\n' + STYLE.rstrip())
    html = ersetze(html, '<meta charset="utf-8">', '<meta charset="utf-8">\n  <meta name="robots" content="noindex, nofollow">')
    if "<title>" in html:
        start = html.index("<title>") + 7
        ende = html.index("</title>")
        html = html[:start] + "Vorschau: Ergänzungen zur Chronik – Stadtmusikkapelle Innsbruck-Arzl" + html[ende:]

    for marker, text, quelle in ANHAENGEN:
        pos = html.find(f'<p class="chronik-jahr">{marker}')
        if pos < 0:
            raise SystemExit(f"Jahr nicht gefunden: {marker}")
        p = html.index('<p class="mb-0">', pos)
        ende = html.index("</p>", p)
        html = html[:ende] + neu(text, quelle) + html[ende:]

    for marker, block in EINFUEGEN:
        ziel = f'<li><p class="chronik-jahr">{marker}'
        html = ersetze(html, ziel, block + ziel)

    huber = "am 15.08.1883 vom Gemeinderat abberufen"
    html = ersetze(html, huber, huber + neu("wegen „Rohheit und Pflichtversäumnis“", "Chronik-PDF"))
    walch = "<td><strong>Bernhard Walchensteiner</strong></td><td>Kapellmeister"
    html = ersetze(html, walch, walch + neu("bis 2009", "erschlossen aus Notenblattl"))
    alt = '<tr><td class="text-nowrap"><em>o. J.</em></td><td><strong>Alois Larcher'
    html = ersetze(html, alt, KM_NEU + alt)

    sprung_alt = '<li><a href="#zeit-1990">1990–2007</a></li>'
    html = ersetze(html, sprung_alt, sprung_alt
                   + '\n        <li><a class="neu-sprung" href="#zeit-2008">2008–heute</a></li>'
                   + '\n        <li><a class="neu-sprung" href="#obmaenner">Obmänner</a></li>'
                   + '\n        <li><a class="neu-sprung" href="#ehrenmitglieder">Ehrenmitglieder</a></li>')

    html = ersetze(html, '<main id="inhalt" tabindex="-1">', '<main id="inhalt" tabindex="-1">' + LEGENDE)
    html = ersetze(html, '  <section id="quelle"', HEUTE + OBMAENNER + EHREN + '  <section id="quelle"')
    html = ersetze(html, "Fotos und Dokumente aus der Chronik.</p>",
                   "Fotos und Dokumente aus der Chronik." + neu("Ergänzungen ab 2008: Arzler Notenblattl 2009–2026.", "Vorschau") + "</p>")

    DST.write_text(html, encoding="utf-8")
    anzahl = html.count('class="neu')
    print(f"{DST.name}: {anzahl} Markierungen")


if __name__ == "__main__":
    main()
