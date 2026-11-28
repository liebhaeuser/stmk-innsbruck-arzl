"""Erzeugte ursprünglich den Inhalt von chronik.html aus chronicle/*.txt.

Seit November 2026 wird chronik.html direkt gepflegt (Ergänzungen aus dem
Chronik-PDF und dem Arzler Notenblattl). Ein erneuter Lauf würde diese
Ergänzungen überschreiben, daher nur noch mit --force.
"""
import sys
if '--force' not in sys.argv:
    sys.exit('chronik.html wird direkt gepflegt – tools/chronik.py nicht mehr ausführen (oder --force).')
sys.argv.remove('--force')
import re, html, sys
root=sys.argv[1]
src=open(root+'/chronicle/Chronik der Stadtmusikkapelle Innsbruck-Arzl.txt',encoding='utf-8').read()
src=re.sub(r'\[cite:[^\]]*\]','',src)
def inl(t):
    t=html.escape(t.strip(),quote=False)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    t=re.sub(r'\*(.+?)\*',r'<em>\1</em>',t)
    return t
sec={}
for part in re.split(r'\n## ',src)[1:]:
    head,_,body=part.partition('\n'); sec[head.split('.',1)[0]]=body
# 1 Überblick
b=sec['1']
grund=re.search(r'\*\*Gründungsnachweis:\*\* (.*)',b).group(1)
quelle=re.search(r'\*\*Quellenlage:\*\* (.*)',b).group(1)
namen=re.findall(r'^  \* (.+?): \*(.+?)\*$',b,re.M)
# 2 Kapellmeister
rows=[]
for l in sec['2'].splitlines():
    if l.startswith('|') and not l.startswith('| Zeitraum') and not l.startswith('| :'):
        rows.append([c.strip() for c in l.strip('|').split('|')])
# 3 Chronik
eras=[]
for e in re.split(r'\n### ',sec['3'])[1:]:
    head,_,body=e.partition('\n')
    m=re.match(r'(.+?) \((\d{4})–(\d{4})\)',head)
    items=[]
    for l in body.splitlines():
        mm=re.match(r'^\* \*\*(.+?):\*\* (.*)',l)
        if mm:
            y=mm.group(1); ym=re.match(r'(\d{4}(?:–\d{4})?)\s*(?:\((.+)\))?',y)
            items.append((ym.group(1),ym.group(2),inl(mm.group(2))))
    eras.append((m.group(1).strip(),m.group(2),m.group(3),items))
# 4 Bilder
bilder=re.findall(r'^\* \*\*Seite (\d+):\*\* (.*)$',sec['4'],re.M)


FIG={
 '1863':[('1863-verkuendbuch','Verkündbuch von Pfarrer Heinrich Bartinger, Mai 1863','Handschriftliches Verkündbuch von Pfarrer Heinrich Bartinger (Mai 1863)',None)],
 '1895':[('1895-musikkapelle','Gruppenfoto der Musikkapelle Arzl 1895','Die Musikkapelle Arzl im Jahr 1895 – in der Mitte Kapellmeister Alois Kühlwein und Pfarrer Johann Maurer.',None)],
 '1922':[('1922-musikkapelle','Gruppenfoto der Musikkapelle Arzl 1922','Die Musikkapelle Arzl 1922.','Vorne liegend v. l. n. r.: Wach Franz, Tusch Albert. 1. Reihe sitzend v. l. n. r.: Vogler Adalbert, Wach Hans sen., Ploner Josef, Riedl Walter, Purner Rudl, Gritscher Alois, Gritscher Konrad. 2. Reihe kniend v. l. n. r.: Kampl Paul sen., Stern Alois, Maurer Peter, Maurer Luis, Maurer Johann, Krismer Pepi, Stolz Max, Huber Toni. 3. Reihe stehend v. l. n. r.: Ferdinand Unterlechner, Hosp Albert, Löffler Karl, Wach Josef, Fischler Luis, Kircher Toni sen., Stern Peter, Hochenburger Franz, Löffler Johann sen., Müller Sepp sen., Löffler Josef, Schlögl Hans.')],
 '1928':[('1928-plakat-musikfest','Einladungsplakat zum Musikfest am 1. Juli 1928','Einladung zum Musikfest am 1. Juli 1928 anlässlich des 125-jährigen Bestehens.',None),
         ('1928-jubilaeum','Jubiläumsfoto der Musikkapelle vor der Kalvarienbergkirche 1928','Die Musikkapelle Arzl anlässlich ihres 125-jährigen Bestandsjubiläums 1928.','1. Reihe liegend v. l. n. r.: Wach Alfons, Liedmair Romed, Müller Josef, Unterlechner Walter, Tusch Albert. 2. Reihe sitzend v. l. n. r.: Vogler Adalbert, Wach Johann sen., Gritscher Alois, Hosp Albert (Obmann), Wach Juli, Ebenbichler Johann (Kapellmeister), Ploner Josef, Purner Rudolf, Kircher Anton, Wach Josef, Kampl Paul. 3. Reihe stehend v. l. n. r.: Lindenthaler Franz, Mark Serafin, Wach Franz jun., Gritscher Josef, Huber Anton, Wach Franz, Giner Franz, Pfeifhofer Anton, Gritscher Gottfried, Wach Hans, Lazinger Max, Pirchl Alois, Stern Peter, Wach Franz sen., Tusch Otto. Letzte Reihe v. l. n. r.: Fischler Alois, Kircher Alfons, Wach Hans, Kiebacher Ludwig, Löffler Franz, Stock Josef, Ebenbichler Anton, Stuefer Franz, Schreiner Josef, Lanzinger Josef, Hochenburger Franz.')],
 '1939–1946':[('1939-musikkapelle','Gruppenfoto der Musikkapelle Arzl 1939','Die Musikkapelle Arzl kurz vor Beginn des Krieges 1939.','1. Reihe sitzend v. l. n. r.: Gritscher Konrad, Eller Ferdl, Gritscher Josef, Friebe Hans, Gritscher Gottfried, Sopelsa Franz, Wach Emmerich, Schreiner Josef. 2. Reihe kniend v. l. n. r.: Hell Toni, Holzer Josef, Tusch Albert (Obmann), Pfeifhofer Toni (Kapellmeister), Stock Josef, Vogler Willi, Gruber Karl, Rundl Hermann. 3. Reihe stehend v. l. n. r.: Giner Franz, Hosp Johann, Lanzinger Josef, Holzmann Georg, Garber Franz, Petter Josef, Lochner Johann, Müller Josef, Vogler Adalbert, Wach Franz, Stern Peter, Löffler Franz.')],
 '1993':[('1993-damenkapelle','Die Musikkapelle als Damenkapelle beim Rumer Faschingsumzug 1993','Die Musikkapelle beim Rumer Faschingsumzug, adjustiert als „Damenkapelle“.',None)],
 '1994':[('1994-graue-uniform','Ausrückung in der neuen grauen Uniform 1994','Die neue „Graue Uniform“.',None)],
}
EXTRA={'1947':[('1960er',None,'<em>Bild aus der Chronik</em>',[('1960er-stabfuehrung','Marschausrückung der Musikkapelle in einer Stadtstraße','Die Musikkapelle unter der Stabführung von Albert Tusch (um die 1960er-Jahre).',None)])]}
from PIL import Image as _I
def figure(f):
    n,alt,cap,names=f
    w,h=_I.open(f'{root}/img/chronik/{n}.jpg').size
    nm=(f'<details class="chronik-namen-liste"><summary>Wer ist auf dem Bild?</summary><p class="mb-0">{html.escape(names)}</p></details>') if names else ''
    return (f'<figure class="chronik-bild"><a href="img/chronik/{n}.jpg"><img src="img/chronik/{n}.jpg" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy"></a>'
            f'<figcaption>{html.escape(cap)}{nm}</figcaption></figure>')

short={'19. Jahrhundert':'19. Jh.','Frühes 20. Jahrhundert & Zwischenkriegszeit':'1900–1939','Nachkriegszeit & Wirtschaftswunder':'1947–1969','1970er & 1980er Jahre':'70er & 80er','1990er Jahre bis 2007':'1990–2007'}
o=[]
o.append('''<header class="page-header chronik-kopf">
  <div class="container" style="max-width: 960px">
    <p class="eyebrow mb-2" style="color:#f0c2c8">Seit 1803</p>
    <h1 class="display-5 mb-3">Chronik</h1>
    <p class="lead mb-4" style="max-width:40rem">Über 200 Jahre Blasmusik in Arzl – von den ersten Musikanten am Nepomuktag bis zum Tiroler Zapfenstreich. Zusammengetragen von Manfred Putz.</p>
    <nav aria-label="Abschnitte der Chronik">
      <ul class="chronik-sprung list-unstyled d-flex flex-wrap gap-2 mb-0">
        <li><a href="#anfaenge">Anfänge</a></li>
        <li><a href="#kapellmeister">Kapellmeister</a></li>''')
for t,a,z,_ in eras:
    o.append(f'        <li><a href="#zeit-{a}">{short.get(t,t)}</a></li>')
o.append('''      </ul>
    </nav>
  </div>
</header>

<main id="inhalt" tabindex="-1">
  <section id="anfaenge">
    <div class="container" style="max-width: 960px">
      <div class="row g-5">
        <div class="col-lg-7">
          <h2 class="display-6 mb-4">Wie alles begann</h2>
          <p>''' + inl(grund) + '''</p>
          <p class="mb-0">''' + inl(quelle) + '''</p>
        </div>
        <div class="col-lg-5">
          <h3 class="h4 mb-3">Wie wir hießen</h3>
          <ol class="chronik-namen list-unstyled mb-0">''')
for z,n in namen:
    o.append(f'            <li><span>{inl(z)}</span> {html.escape(n)}</li>')
o.append('''          </ol>
        </div>
      </div>
    </div>
  </section>

  <section id="kapellmeister" class="section-alt">
    <div class="container" style="max-width: 960px">
      <h2 class="display-6 mb-3">Kapellmeister</h2>
      <p class="mb-4">Lange Zeit leiteten die Lehrer und Organisten des Dorfes auch die Musikkapelle. Bei den frühen Namen ist ihre musikalische Rolle nicht immer belegt.</p>
      <div class="table-responsive">
        <table class="table chronik-tabelle align-middle mb-0">
          <caption class="visually-hidden">Kapellmeister und Lehrer der Musikkapelle Arzl</caption>
          <thead><tr><th scope="col">Zeitraum</th><th scope="col">Name</th><th scope="col">Rolle / Anmerkung</th></tr></thead>
          <tbody>''')
for z,n,r in rows:
    o.append(f'            <tr><td class="text-nowrap">{inl(z)}</td><td><strong>{inl(n)}</strong></td><td>{inl(r)}</td></tr>')
o.append('''          </tbody>
        </table>
      </div>
    </div>
  </section>''')
for i,(t,a,z,items) in enumerate(eras):
    cls=' class="section-alt"' if i%2==1 else ''
    o.append(f'''
  <section id="zeit-{a}"{cls}>
    <div class="container" style="max-width: 960px">
      <p class="eyebrow mb-2">{a}–{z}</p>
      <h2 class="display-6 mb-4">{html.escape(t)}</h2>
      <ol class="chronik-zeitleiste list-unstyled mb-0">''')
    allitems=[(y,d,txt,FIG.get(y,[])) for y,d,txt in items]+EXTRA.get(a,[])
    for y,d,txt,fl in allitems:
        dd=f' <span class="chronik-datum">{html.escape(d)}</span>' if d else ''
        fh=''.join(figure(x) for x in fl)
        o.append(f'        <li><p class="chronik-jahr">{y}{dd}</p><p class="mb-0">{txt}</p>{fh}</li>')
    o.append('''      </ol>
    </div>
  </section>''')
o.append('''
  <section id="quelle" class="py-4">
    <div class="container" style="max-width: 960px">
      <p class="small text-body-secondary mb-0">Quelle: Manfred Putz, Chronik der Stadtmusikkapelle Innsbruck-Arzl (1803–2007). Fotos und Dokumente aus der Chronik.</p>
    </div>
  </section>
</main>''')
body='\n'.join(o)
tpl=open(root+'/chronik.html',encoding='utf-8').read()
pre=tpl[:tpl.index('<header class="page-header chronik-kopf">')]
post=tpl[tpl.index('</main>')+len('</main>'):]
pre=pre.replace('<title>Impressum – ','<title>Chronik – ')
pre=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Die Geschichte der Stadtmusikkapelle Innsbruck-Arzl von 1803 bis 2007: Anfänge, Kapellmeister und die wichtigsten Ereignisse.">',pre)
pre=pre.replace('  <meta name="robots" content="noindex">\n','')
pre=pre.replace('fixed-top solid"','fixed-top"')
open(root+'/chronik.html','w',encoding='utf-8').write(pre+body+post)
print('ok', len(rows), [len(e[3]) for e in eras], len(namen), len(bilder))
