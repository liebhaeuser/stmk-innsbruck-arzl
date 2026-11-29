import re, sys
root=sys.argv[1]
MAIL='jugend@musik-innsbruck-arzl.at'
body=f'''<header class="page-header">
  <div class="container">
    <p class="eyebrow mb-2" style="color:#f0c2c8">Für musikinteressierte Kinder</p>
    <h1 class="display-5 mb-3">Instrumentenkarussell</h1>
    <p class="lead mb-4" style="max-width:40rem">Musik entdecken – Instrumente ausprobieren – das eigene Lieblingsinstrument finden.</p>
    <a class="btn btn-light" href="#anmeldung">Jetzt anmelden</a>
  </div>
</header>

<main id="inhalt" tabindex="-1">
  <section>
    <div class="container">
      <div class="row g-5 align-items-center">
        <div class="col-lg-6">
          <p class="eyebrow mb-2">Liebe Eltern!</p>
          <h2 class="display-6 mb-4">Ein Instrument finden – ganz ohne Druck</h2>
          <p>Wie soll sich ein Kind für ein Instrument entscheiden, das es kaum kennt? Im Instrumentenkarussell probieren die Kinder über mehrere Wochen verschiedene Instrumente einer Blaskapelle selbst aus und finden heraus, welche Klänge und Spielweisen ihnen besonders Freude machen.</p>
          <p>Musikerinnen und Musiker bzw. ausgebildete Betreuungspersonen stellen die Instrumente vor, erklären ihre Besonderheiten und zeigen, wie sie gespielt werden. Danach dürfen die Kinder altersgerecht selbst erste Töne erzeugen. Es geht nicht darum, sofort richtig spielen zu können, sondern um eine schöne erste Begegnung mit jedem Instrument.</p>
          <div class="karussell-hinweis mt-4">
            <strong>Wichtig:</strong> Am Ende des Kurses besteht keine Verpflichtung, tatsächlich ein Instrument zu erlernen. Im Mittelpunkt stehen Freude an der Musik und Orientierung.
          </div>
        </div>
        <div class="col-lg-6">
          <div class="wechselbild" tabindex="0" role="button" aria-label="Foto der Jugendbanda – Klick zeigt das nächste Bild">
            <img class="wechselbild-brav" src="img/jugend/jugendbanda-2.jpg" alt="Jugendliche der Jugendbanda Arzl in Tracht mit ihren Instrumenten" width="1600" height="1068" loading="lazy">
            <img class="wechselbild-lustig" src="img/jugend/jugendbanda-1.jpg" alt="" width="1600" height="1068" loading="lazy">
            <img class="wechselbild-lustig" src="img/jugend/jugendbanda-3.jpg" alt="" width="1600" height="1068" loading="lazy">
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-alt" id="kursdaten">
    <div class="container">
      <p class="eyebrow mb-2">Auf einen Blick</p>
      <h2 class="display-6 mb-4">Die wichtigsten Kursdaten</h2>
      <div class="row g-4">
        <div class="col-6 col-lg-2"><div class="fakt"><strong><time datetime="2027-02-22T15:00">22. Feb.</time></strong>Kursbeginn, Montag, 2027</div></div>
        <div class="col-6 col-lg-2"><div class="fakt"><strong>15:00</strong>Uhrzeit</div></div>
        <div class="col-6 col-lg-2"><div class="fakt"><strong>10 × 50</strong>wöchentliche Einheiten à 50 Minuten</div></div>
        <div class="col-6 col-lg-2"><div class="fakt"><strong>40 €</strong>Kursbeitrag pro Kind</div></div>
        <div class="col-6 col-lg-2"><div class="fakt"><strong>Arzl</strong>Vereinsheim, Schusterbergweg 15</div></div>
        <div class="col-6 col-lg-2"><div class="fakt"><strong><time datetime="2026-12-23">23. Dez.</time></strong>Anmeldeschluss 2026</div></div>
      </div>
      <p class="mt-4 mb-0">Der Kurs findet ab 10 Kindern statt, es können höchstens 20 Kinder teilnehmen. Die Plätze werden in der Reihenfolge der Anmeldungen vergeben.</p>
    </div>
  </section>

  <section id="ablauf">
    <div class="container">
      <div class="row g-5">
        <div class="col-lg-7">
          <p class="eyebrow mb-2">So läuft es ab</p>
          <h2 class="display-6 mb-4">Zehn Einheiten voller Musik</h2>
          <div class="table-responsive">
            <table class="table chronik-tabelle align-middle mb-0">
              <thead><tr><th scope="col">Einheit</th><th scope="col">Schwerpunkt</th><th scope="col">Inhalte</th></tr></thead>
              <tbody>
                <tr><td>1</td><td><strong>Willkommen</strong></td><td>Kennenlernen, musikalische Spiele, Rhythmus und Bewegung</td></tr>
                <tr><td>2–3</td><td><strong>Holzblasinstrumente</strong></td><td>zum Beispiel Querflöte, Klarinette und Saxophon</td></tr>
                <tr><td>4–6</td><td><strong>Blechblasinstrumente</strong></td><td>hohe, mittlere und tiefe Instrumente – Trompete, Flügelhorn, Horn, Tenorhorn, Bariton, Posaune und Tuba</td></tr>
                <tr><td>7</td><td><strong>Schlagwerk</strong></td><td>Schlaginstrumente kennenlernen und einfache Rhythmen gestalten</td></tr>
                <tr><td>8–9</td><td><strong>Vergleichen und nochmals ausprobieren</strong></td><td>Lieblingsklänge wiederentdecken und eigene Interessen erkunden</td></tr>
                <tr><td>10</td><td><strong>Abschluss</strong></td><td>Rückblick, gemeinsames Lied und Information über die nächsten Schritte</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        <div class="col-lg-5">
          <h3 class="h4 mb-3">Musik mit allen Sinnen</h3>
          <p>Neben den Instrumenten gehören Singen, Sprüche und Reime, Bodypercussion, Bewegungsspiele, Hörbeispiele und gemeinsames Musizieren dazu. Ein gemeinsames Lied begleitet die Kinder als roter Faden durch den Kurs.</p>
          <h3 class="h4 mt-4 mb-3">Wie geht es danach weiter?</h3>
          <p class="mb-0">Während des Kurses achten die Betreuungspersonen auf Interesse, Motivation und die Freude deines Kindes. Am Ende laden wir dich zu einem persönlichen Beratungsgespräch ins Probelokal ein. Gemeinsam mit deinem Kind sprechen wir über die nächsten Schritte und ein passendes Instrument – die Wünsche des Kindes stehen dabei im Mittelpunkt.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section-alt" id="anmeldung">
    <div class="container" style="max-width: 860px">
      <p class="eyebrow mb-2">Anmeldung</p>
      <h2 class="display-6 mb-3">Jetzt anmelden</h2>
      <p class="mb-4">Bitte melde dein Kind bis spätestens <strong><time datetime="2026-12-23">23. Dezember 2026</time></strong> an. Wenn du auf „Anmeldung senden“ klickst, öffnet sich dein E-Mail-Programm mit einer fertigen Nachricht an <a href="mailto:{MAIL}">{MAIL}</a> – du musst sie nur noch abschicken. Lieber auf Papier? Das <a href="downloads/instrumentenkarussell.pdf">Anmeldeformular mit allen Informationen (PDF)</a> kannst du ausdrucken und ausgefüllt einscannen.</p>

      <form id="karussell-formular" class="karussell-formular" novalidate>
        <fieldset>
          <legend>Angaben zum Kind</legend>
          <div class="row g-3">
            <div class="col-md-8"><label class="form-label" for="kind-name">Vor- und Nachname</label><input class="form-control" id="kind-name" name="Name des Kindes" required autocomplete="off"></div>
            <div class="col-md-4"><label class="form-label" for="kind-geburt">Geburtsdatum</label><input class="form-control" type="date" id="kind-geburt" name="Geburtsdatum" required></div>
            <div class="col-12"><label class="form-label" for="kind-adresse">Adresse</label><input class="form-control" id="kind-adresse" name="Adresse" required autocomplete="street-address"></div>
          </div>
        </fieldset>

        <fieldset>
          <legend>Angaben zu den Erziehungsberechtigten</legend>
          <div class="row g-3">
            <div class="col-md-7"><label class="form-label" for="eltern-name">Name</label><input class="form-control" id="eltern-name" name="Erziehungsberechtigte/r" required autocomplete="name"></div>
            <div class="col-md-5"><label class="form-label" for="eltern-telefon">Telefonnummer</label><input class="form-control" type="tel" id="eltern-telefon" name="Telefon" required autocomplete="tel"></div>
            <div class="col-12"><label class="form-label" for="eltern-mail">E-Mail-Adresse</label><input class="form-control" type="email" id="eltern-mail" name="E-Mail" required autocomplete="email"></div>
          </div>
        </fieldset>

        <fieldset>
          <legend>Musikalische Interessen</legend>
          <p class="mb-2">Hat dein Kind bereits musikalische Erfahrungen gesammelt?</p>
          <div class="form-check"><input class="form-check-input" type="radio" name="Musikalische Erfahrung" id="erf-nein" value="Nein, bisher noch nicht" checked><label class="form-check-label" for="erf-nein">Nein, bisher noch nicht</label></div>
          <div class="form-check"><input class="form-check-input" type="radio" name="Musikalische Erfahrung" id="erf-frueh" value="Musikalische Früherziehung"><label class="form-check-label" for="erf-frueh">Musikalische Früherziehung</label></div>
          <div class="form-check mb-3"><input class="form-check-input" type="radio" name="Musikalische Erfahrung" id="erf-andere" value="Andere musikalische Aktivitäten"><label class="form-check-label" for="erf-andere">Andere musikalische Aktivitäten</label></div>
          <p class="mb-2">Interessiert sich dein Kind bereits für bestimmte Instrumente?</p>
          <div class="form-check"><input class="form-check-input" type="radio" name="Instrumentenwunsch" id="ins-nein" value="Nein, möglichst viele Instrumente kennenlernen" checked><label class="form-check-label" for="ins-nein">Nein, es möchte möglichst viele Instrumente kennenlernen.</label></div>
          <div class="form-check"><input class="form-check-input" type="radio" name="Instrumentenwunsch" id="ins-ja" value="Ja"><label class="form-check-label" for="ins-ja">Ja, folgende:</label></div>
          <input class="form-control mt-2" id="ins-welche" name="Gewünschte Instrumente" aria-label="Gewünschte Instrumente">
        </fieldset>

        <fieldset>
          <legend>Wichtige Hinweise</legend>
          <label class="form-label" for="hinweise">Besondere Hinweise (z.&nbsp;B. gesundheitliche Besonderheiten) <span class="text-body-secondary fw-normal">– optional</span></label>
          <textarea class="form-control" id="hinweise" name="Besondere Hinweise" rows="3"></textarea>
        </fieldset>

        <fieldset>
          <legend>Fotoeinverständnis (freiwillig)</legend>
          <div class="form-check"><input class="form-check-input" type="radio" name="Fotoeinverständnis" id="foto-ja" value="Ja, einverstanden"><label class="form-check-label" for="foto-ja">Ich bin einverstanden, dass Fotos meines Kindes im Rahmen des Kurses für die Öffentlichkeitsarbeit der Stadtmusikkapelle Innsbruck-Arzl verwendet werden dürfen.</label></div>
          <div class="form-check"><input class="form-check-input" type="radio" name="Fotoeinverständnis" id="foto-nein" value="Nein, nicht einverstanden" checked><label class="form-check-label" for="foto-nein">Ich bin nicht einverstanden.</label></div>
        </fieldset>

        <fieldset>
          <legend>Anmeldung und Einverständnis</legend>
          <div class="form-check"><input class="form-check-input" type="checkbox" id="einverstanden" name="Einverständnis" value="Ja" required><label class="form-check-label" for="einverstanden">Hiermit melde ich mein Kind verbindlich zum Instrumentenkarussell der Stadtmusikkapelle Innsbruck-Arzl an. Ich nehme die Kursinformationen und den Kursbeitrag von 40&nbsp;€ zur Kenntnis und bin damit einverstanden, dass mein Kind die vorgestellten Instrumente unter fachkundiger Aufsicht ausprobieren darf.</label></div>
        </fieldset>

        <p class="karussell-fehler" id="karussell-fehler" role="alert" hidden>Bitte fülle alle Pflichtfelder aus und bestätige die Anmeldung.</p>
        <button class="btn btn-smk" type="submit">Anmeldung senden</button>
        <p class="small text-body-secondary mt-3 mb-0">Deine Angaben werden nicht auf dieser Website gespeichert, sondern nur in die E-Mail übernommen, die du selbst abschickst.</p>
      </form>

      <div class="karussell-zahlung mt-5">
        <div class="row g-4 align-items-center">
          <div class="col-md-8">
            <h3 class="h4 mb-2">Kursbeitrag und Zahlung</h3>
            <p class="mb-2">Bitte überweise den Kursbeitrag von 40&nbsp;€ bis spätestens <strong><time datetime="2027-01-15">15. Jänner 2027</time></strong> an die Stadtmusikkapelle Innsbruck/Arzl, IBAN AT59&nbsp;3631&nbsp;0000&nbsp;0022&nbsp;5888, BIC RZTIAT22310. Nach Eingang der Zahlung ist die Teilnahme fix.</p>
            <p class="small text-body-secondary mb-0">Bitte im Verwendungszweck den Namen deines Kindes ergänzen.</p>
            <button type="button" class="btn btn-smk-outline btn-sm mt-3 d-md-none" data-kopieren="AT593631000000225888"><i class="bi bi-copy" aria-hidden="true"></i> IBAN kopieren</button>
          </div>
          <div class="col-md-4 d-none d-md-block text-center">
            <img class="karussell-qr" src="img/qr-instrumentenkarussell.svg" alt="QR-Code für die Überweisung des Kursbeitrags von 40 Euro" width="160" height="160" loading="lazy">
            <p class="small text-body-secondary mt-2 mb-0">Mit der Banking-App scannen<br>(40&nbsp;€, „Instrumentenkarussell“)</p>
          </div>
        </div>
      </div>
      <p class="mt-4 mb-0">Wir freuen uns auf viele neugierige Kinder und zehn spannende Wochen voller Musik!</p>
    </div>
  </section>
</main>'''
tpl=open(root+'/impressum.html',encoding='utf-8').read()
pre=tpl[:tpl.index('<main id="inhalt"')]; post=tpl[tpl.index('</main>')+len('</main>'):]
pre=pre.replace('<title>Impressum – ','<title>Instrumentenkarussell – ')
pre=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Instrumentenkarussell der Stadtmusikkapelle Innsbruck-Arzl: zehn Einheiten, in denen Kinder die Instrumente einer Blaskapelle ausprobieren. Infos und Anmeldung.">',pre)
pre=pre.replace('  <meta name="robots" content="noindex">\n','').replace('fixed-top solid"','fixed-top"')
post=post.replace('<script src="js/main.js"></script>','<script src="js/main.js"></script>\n<script src="js/karussell.js"></script>\n<script src="js/wechselbild.js"></script>')
open(root+'/instrumentenkarussell.html','w',encoding='utf-8').write(pre+body+post)
