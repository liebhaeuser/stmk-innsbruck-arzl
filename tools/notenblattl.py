import re, os, sys
root=sys.argv[1]
D='https://www.musik-innsbruck-arzl.at/app/download/'
Y='https://www.yumpu.com/de/document/view/'
I=[('2026-herbst','Herbst 2026','Ausgabe 2/2026',D+'15109458627/Notenblattl_2026-Herbst.pdf',Y+'71312027/notenblattl-2026-herbst'),
   ('2026-fruehjahr','Frühjahr 2026','Ausgabe 1/2026',D+'15024710727/Notenblattl_2026-Fru%CC%88hjahr.pdf',None),
   ('2025-herbst','Herbst 2025','Ausgabe 2/2025',D+'14941504627/Notenblattl_2025_Herbst.pdf',Y+'71058108/notenblattl-2025-herbst'),
   ('2025-fruehjahr','Frühjahr 2025','Ausgabe 1/2025',D+'14821285227/Notenblattl_2025_Fru%CC%88hjahr.pdf',Y+'71060232/notenblattl-2025-fruhjahr'),
   ('2024-herbst','Herbst 2024','',D+'14746941827/Notenblattl_2024_Herbst.pdf',None),
   ('2024','Frühjahr 2024','',D+'14616656627/Notenblattl_2024.pdf',None),
   ('2023-herbst','Herbst 2023','',D+'14520605527/Notenblattl_2023_Herbst.pdf',None),
   ('2023','Frühjahr 2023','',D+'14413478027/Notenblattl_2023.pdf',None),
   ('2019','2019','',D+'13758640127/Notenblattl_2019.pdf',None),
   ('2018','2018','',D+'13546019927/Notenblattl_2018.pdf',None),
   ('2016','2016','',D+'12160099027/Notenblattl_2016.pdf',None),
   ('2015','2015','',D+'11745651627/Notenblattl_2015.pdf',None),
   ('2014','2014','',D+'13758661427/Notenblattl_2014.pdf',None),
   ('2013','2013','',D+'6401837480/Notenblattl_2013.pdf',None),
   ('2012','2012','',D+'14413492227/Notenblattl_2012.pdf',None),
   ('2009','2009','',D+'14413492627/Notenblattl_2009.pdf',None)]
def cover(k,t):
    if os.path.exists(f'{root}/img/notenblattl/{k}.jpg'):
        return f'<img src="img/notenblattl/{k}.jpg" alt="Titelseite Notenblattl {t}" width="420" height="560" loading="lazy">'
    return f'<span class="nb-platzhalter" aria-hidden="true"><span>Arzler<br>Notenblattl</span><strong>{t}</strong></span>'
k,t,a,pdf,yu=I[0]
o=[f'''<header class="page-header">
  <div class="container" style="max-width: 960px">
    <p class="eyebrow mb-2" style="color:#f0c2c8">Unsere Vereinszeitung</p>
    <h1 class="display-5 mb-3">Arzler Notenblattl</h1>
    <p class="lead mb-0" style="max-width:40rem">Zweimal im Jahr, im Frühjahr und im Herbst, erzählt das Notenblattl, was sich bei uns tut: Konzerte und Ausrückungen, Jubiläen, Jugend und Geschichten aus dem Vereinsleben.</p>
  </div>
</header>

<main id="inhalt" tabindex="-1">
  <section>
    <div class="container" style="max-width: 960px">
      <div class="row g-5 align-items-center">
        <div class="col-sm-5 col-md-4">
          <a class="nb-cover nb-cover-gross" href="{yu or pdf}" target="_blank" rel="noopener">{cover(k,t)}</a>
        </div>
        <div class="col-sm-7 col-md-8">
          <p class="eyebrow mb-2">Aktuelle Ausgabe</p>
          <h2 class="display-6 mb-2">Notenblattl {t}</h2>
          <p class="text-body-secondary mb-4">{a}</p>
          <p class="mb-4">Das Notenblattl wird von unserem Redaktionsteam rund um Josef Putz und Wolfgang Fasser gestaltet. Hier können Sie jede Ausgabe online lesen.</p>
          <div class="d-flex flex-wrap gap-3">
            {f'<a class="btn btn-smk" href="{yu}" target="_blank" rel="noopener">Online blättern<span class="visually-hidden"> (öffnet yumpu.com)</span></a>' if yu else ''}
            <a class="btn btn-smk-outline" href="{pdf}" target="_blank" rel="noopener"><i class="bi bi-file-earmark-pdf me-1" aria-hidden="true"></i>PDF herunterladen</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-alt" id="archiv">
    <div class="container" style="max-width: 960px">
      <h2 class="display-6 mb-4">Alle Ausgaben</h2>
      <div class="row g-4">''']
for k,t,a,pdf,yu in I[1:]:
    links=f'<a href="{pdf}" target="_blank" rel="noopener">PDF<span class="visually-hidden"> Notenblattl {t}</span></a>'
    if yu: links=f'<a href="{yu}" target="_blank" rel="noopener">Online<span class="visually-hidden"> Notenblattl {t}</span></a> · '+links
    o.append(f'''        <div class="col-6 col-md-4 col-lg-3">
          <a class="nb-cover" href="{yu or pdf}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">{cover(k,t)}</a>
          <p class="nb-titel mt-2 mb-0">{t}</p>
          <p class="small mb-0">{links}</p>
        </div>''')
o.append('''      </div>
      <p class="small text-body-secondary mt-4 mb-0">Die PDF-Dateien liegen derzeit auf der bisherigen Vereinsseite. Die Ausgabe 2014 ist rund 100 MB groß.</p>
    </div>
  </section>
</main>''')
body='\n'.join(o)
tpl=open(root+'/impressum.html',encoding='utf-8').read()
pre=tpl[:tpl.index('<main id="inhalt"')]; post=tpl[tpl.index('</main>')+len('</main>'):]
pre=pre.replace('<title>Impressum – ','<title>Notenblattl – ')
pre=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Das Arzler Notenblattl, die Vereinszeitung der Stadtmusikkapelle Innsbruck-Arzl: aktuelle Ausgabe und Archiv seit 2009.">',pre)
pre=pre.replace('  <meta name="robots" content="noindex">\n','').replace('fixed-top solid"','fixed-top"')
open(root+'/notenblattl.html','w',encoding='utf-8').write(pre+body+post)
