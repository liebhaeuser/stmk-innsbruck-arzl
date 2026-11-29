"""Erzeugte ursprünglich tbvm.html. Seit November 2026 wird tbvm.html direkt gepflegt
(Namensänderungen, Grafik „Wer macht was?“). Ein erneuter Lauf würde das überschreiben, daher nur mit --force.
"""
import sys
if '--force' not in sys.argv:
    sys.exit('tbvm.html wird direkt gepflegt – tools/tbvm.py nicht mehr ausführen (oder --force).')
sys.argv.remove('--force')
import re, html, sys
root=sys.argv[1]
E=lambda t: html.escape(t, quote=False)
T=[
 ('organisation','Organisation','#1f1f1f','Christian Löffler','Bereichsleiter',
  'In diesem Bereich dreht sich alles um die Planung und Organisation unserer Vereinsaktivitäten. Ein engagiertes Organisationsteam betreut Veranstaltungen wie Frühjahrs- und Kirchenkonzert und weitere besondere Auftritte und sorgt dafür, dass im Hintergrund alles reibungslos läuft.',
  [('Administrator','Christian Löffler','Vertretung des Vereins nach außen, Vorsitz bei den Sitzungen der Teamleitungen, Konfliktmanagement, Vereinsgemeinschaft, Jubiläumsfest 2028'),
   ('Organisationsteam','Johann Egg, Tobias Gruber, Tobias Traxl, Alexander Muigg, Clemens Zecha, Hannes Stern (Bläsergruppen/Polybrass)','Veranstaltungen und Ausflüge organisieren, Kontakt zur Gemeinde und zu anderen Vereinen, Festausschuss 2028, Jahresplanung gemeinsam mit dem Bereich Musik')]),
 ('musik','Musik','#e0a800','Maximilian Pfülb','Bereichsleiter',
  'Der Bereich Musik ist das Kernstück unseres Vereins. Dazu zählen die Unterstützung des Kapellmeisters bei der Umsetzung unserer musikalischen Ziele und die Zusammenstellung kleiner Gruppen für verschiedene Anlässe.',
  [('Kapellmeister','Maximilian Pfülb','musikalische Leitung, Probenplan, Programmauswahl'),
   ('Kapellmeister-Stellvertreter','Stephan Moosmann','Vertretung des Kapellmeisters'),
   ('Stabführer','Hannes Stern','leitet die Auftritte mit Musik in Bewegung'),
   ('Registerführer','je ein Musikant aus jedem Register','Organisation des Registers, Ansprechperson für den Kapellmeister bei Fragen und Anregungen')]),
 ('marketing','Marketing','#6aa84f','Manfred Putz','Bereichsleiter',
  'Im Bereich Marketing wird unser Verein ansprechend und professionell nach außen präsentiert. Ziel ist es, Veranstaltungen, Aktivitäten, Öffentlichkeitsarbeit und die Gemeinschaft hinter der Musikkapelle vorzustellen.',
  [('Marketing','Manfred Putz','Öffentlichkeitsarbeit, Marketing und Teambildung, Fundraising und Sponsoren'),
   ('Schriftführerin','Alexandra Hitzl','Sitzungsprotokolle, Schriftverkehr des Vereins'),
   ('Redaktion Notenblattl','Josef Putz, Wolfgang Fasser','„Arzler Notenblattl“ mit zwei Ausgaben im Frühjahr und Herbst, Redaktionsteam'),
   ('Webmaster','Herbert Slamik','Betreuung und Aktualisierung der Homepage'),
   ('Webmaster-Stellvertreter','Andreas Liebhäuser','Unterstützung des Webmasters, technische Gestaltung'),
   ('Social Media','Marina Pancheri','Beiträge und Auftritt des Vereins in den sozialen Netzwerken'),
   ('Chronist','Manfred Putz','hält alle wichtigen Ereignisse in Wort und Bild fest, führt das Archiv')]),
 ('verwaltung','Verwaltung','#0096d6','Alexander Zecha','Bereichsleiter',
  'Der Bereich Verwaltung sorgt für Übersicht, Ordnung und einen reibungslosen Ablauf im Verein. Hier laufen viele Aufgaben im Hintergrund zusammen: Instrumente, Trachten und Uniformen, Noten und die Mitgliederverwaltung.',
  [('Zeugwart','Alexander Muigg','Trachten samt Zubehör, Inventar, Leihvereinbarungen, Reparaturen'),
   ('Instrumentenwart','Klaus Kager','Instrumente samt Zubehör, Inventar, Leihvereinbarungen, Pflege und Reparaturen'),
   ('Notenwart','Alexander Zecha','Notenmaterial in digitaler und analoger Form, Vorbereitung der aktuellen Noten'),
   ('Probelokal','Josef Putz','Betreuung des Probelokals, Schlüsselverwaltung'),
   ('Getränkewart','Klaus Kager','Getränke und Leergut'),
   ('Kapellmeister-App','Clemens Zecha','Termine, Mitgliederverwaltung, Anwesenheiten')]),
 ('finanzen','Finanzen','#d62f2f','Kathrin Wannenmacher','Bereichsleiterin',
  'Der Bereich Finanzen bildet das finanzielle Rückgrat unseres Vereins. Hier geht es um eine verantwortungsvolle Kassaführung und einen transparenten Umgang mit allen Einnahmen und Ausgaben. So ist der Verein finanziell gut aufgestellt und hat eine gute Basis für alle Aktivitäten.',
  [('Kassierin','Kathrin Wannenmacher','Vereinskonten und Buchführung, jährlicher Kassabericht, Budget- und Finanzplanung, Spenden und Förderungen, Kassa bei Konzerten und Festen'),
   ('Kassier-Stellvertreter','Raphael Ellmerer','Vertretung der Kassierin'),
   ('Finanzberater','Wolfgang Fasser, Anton Löffler','Beratung in finanziellen Angelegenheiten, Budgetplanung, Förderungen und Subventionen')]),
 ('jugend','Jugend','#7b3fa0','Marianne Gassner','Bereichsleiterin',
  'Die Jugendarbeit ist ein wesentlicher Bestandteil unserer Kapelle und der Grundstein für den Weiterbestand des Vereins. Der Jugendbereich verbindet Jungmusikant:innen, Musikschule und Eltern und sorgt für die Einbindung in das Vereinsleben.',
  [('Jugendorganisatorin','Marianne Gassner','Jugendausrückungen, neue junge Mitglieder, Kontakt zu den Eltern'),
   ('Jugendberater','Stephan Moosmann','Beratung, Ansprechperson bei musikschulischen Fragen'),
   ('Jugendkapellmeister','Maximilian Pfülb','musikalische Leitung, Probenplan, Programmauswahl'),
   ('Jugendkapellmeister-Stellvertreter','Simon Schmölzer','Vertretung des Jugendkapellmeisters'),
   ('Jugendbetreuerin','Carolin Zecha','Unterstützung der Jugendorganisation, Kameradschaft durch Ausflüge, Konzerte und mehr')]),
]
o=[]
o.append('''<main id="inhalt" tabindex="-1">
  <section>
    <div class="container">
      <div class="row g-5 align-items-center">
        <div class="col-lg-6">
          <p class="eyebrow mb-2">Was ist TBVM?</p>
          <h2 class="display-6 mb-4">Ohne Obmann, mit sechs Teams</h2>
          <p>In unserer neuen Vereinsstruktur gibt es keinen klassischen Obmann mehr. Die Verantwortung wird auf mehrere gleichberechtigte Aufgabenbereiche verteilt, die von engagierten Teams betreut werden.</p>
          <p>Jedes Team wird von einer Bereichsleiterin oder einem Bereichsleiter koordiniert. Gemeinsam bilden diese sechs Bereichsleiter:innen den Vorstand des Vereins und sind gleichermaßen seine gesetzlichen Vertreter:innen.</p>
          <p class="mb-0">Entscheidungen treffen wir gemeinsam. Sie richten sich nach den jeweiligen Kompetenzen statt nach festen Hierarchien. So entsteht eine moderne Vereinsstruktur, in der sich viele einbringen können und die unseren Verein langfristig trägt.</p>
        </div>
        <div class="col-lg-6">
          <figure class="mb-0"><a href="img/tbvm/vorstand.jpg"><img class="img-fluid tbvm-vorstand" src="img/tbvm/vorstand.jpg" alt="Die sechs Bereichsleiter:innen des Vorstands in Tracht" width="2000" height="1334"></a>
          <figcaption class="small text-body-secondary mt-2">Der Vorstand: die sechs Bereichsleiter:innen</figcaption></figure>
        </div>
      </div>
    </div>
  </section>

  <section class="section-alt" id="struktur">
    <div class="container">
      <p class="eyebrow mb-2">Aufgabenstruktur</p>
      <h2 class="display-6 mb-4">Wer macht was?</h2>
      <div class="tbvm-struktur">''')
for k,n,c,lead,lt,txt,roles in T:
    chips=''.join(f'<li>{E(r)}</li>' for r,_,_ in roles)
    o.append(f'        <div class="tbvm-spalte" style="--team:{c}"><a class="tbvm-kopf" href="#{k}">{n}</a><ul>{chips}</ul></div>')
o.append('''      </div>
    </div>
  </section>
''')
for i,(k,n,c,lead,lt,txt,roles) in enumerate(T):
    cls=' class="section-alt"' if i%2 else ''
    dl='\n'.join(f'            <div class="tbvm-rolle"><dt>{E(r)}</dt><dd><strong>{E(p)}</strong><br>{E(d)}</dd></div>' for r,p,d in roles)
    o.append(f'''  <section id="{k}"{cls} style="--team:{c}">
    <div class="container">
      <div class="row g-5">
        <div class="col-md-4 col-lg-3">
          <img class="img-fluid tbvm-portrait" src="img/tbvm/kopf/{k}.jpg" alt="Porträt von {lead}" width="600" height="600" loading="lazy">
        </div>
        <div class="col-md-8 col-lg-9">
          <p class="eyebrow tbvm-eyebrow mb-2">Team</p>
          <h2 class="display-6 mb-1">{n}</h2>
          <p class="mb-4">{lt}: <strong>{lead}</strong></p>
          <p class="mb-4" style="max-width:44rem">{E(txt)}</p>
          <dl class="tbvm-rollen mb-0">
{dl}
          </dl>
        </div>
      </div>
    </div>
  </section>
''')
o.append('''  <section id="weitere" class="section-alt">
    <div class="container">
      <div class="row g-5">
        <div class="col-lg-6">
          <h2 class="h3 mb-3">Aufgaben einer Teamleitung</h2>
          <ul class="mb-0">
            <li>koordiniert das Team</li>
            <li>organisiert die Sitzungen</li>
            <li>bildet bei Bedarf weitere Teams</li>
            <li>meldet Rechnungen zur Erstattung an die Kassierin</li>
          </ul>
        </div>
        <div class="col-lg-6">
          <h2 class="h3 mb-3">Funktionen außerhalb der Teams</h2>
          <dl class="tbvm-rollen tbvm-rollen-schmal mb-0">
            <div class="tbvm-rolle"><dt>Wahlleitung</dt><dd><strong>Michael Ladurner</strong><br>leitet laut Statuten die Wahl des Ausschusses</dd></div>
            <div class="tbvm-rolle"><dt>Kassaprüfer</dt><dd><strong>Hermann Wildauer, Michael Ladurner</strong><br>prüfen den Rechnungsabschluss und die statutengemäße Verwendung der Mittel und berichten bei der Hauptversammlung</dd></div>
          </dl>
        </div>
      </div>
    </div>
  </section>
</main>''')
body='\n'.join(o)
p=root+'/tbvm.html'; s=open(p,encoding='utf-8').read()
a=s.index('<main id="inhalt"'); b=s.index('</main>')+len('</main>')
s=s[:a]+body+s[b:]
s=re.sub(r'<title>[^<]*</title>','<title>TBVM – Team-basiertes Vereinsmanagement der Stadtmusikkapelle Innsbruck-Arzl</title>',s)
s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Ohne Obmann, mit sechs gleichberechtigten Teams: So organisiert sich die Stadtmusikkapelle Innsbruck-Arzl im team-basierten Vereinsmanagement.">',s)
# Kopfbereich: schlichter page-header (kein großes Hintergrundbild)
open(p,'w',encoding='utf-8').write(s)
