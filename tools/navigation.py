#!/usr/bin/env python3
"""Navigationsmenü zentral pflegen.

Das Menü steht hier genau einmal (MENUE) und wird in alle Seiten geschrieben.
Pro Seite werden nur die Linkpräfixe (index.html#…) und die Markierung der
aktuellen Seite angepasst.

  python3 tools/navigation.py          # Menü in alle Seiten schreiben
  python3 tools/navigation.py --check  # nur prüfen (Exit-Code 1 bei Abweichung)
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SEITEN = ['index.html', 'chronik.html', 'instrumentenkarussell.html', 'tbvm.html',
          'marthadoerfler.html', 'notenblattl.html', 'impressum.html', 'datenschutz.html',
          'changelog.html', 'termine.html', 'jugendbanda.html', 'mitspielen.html']
SOLID = {'impressum.html', 'datenschutz.html', 'changelog.html'}  # Seiten ohne Kopf-Foto

# Hauptmenü: Einträge sind (Text, Ziel) oder (Text, [Untermenü]) für ein Dropdown
MENUE = [
    ('Termine', 'termine.html'),
    ('Mitmachen', [('Mitspielen', 'mitspielen.html'), ('Jugendbanda', 'jugendbanda.html'),
                   ('Instrumentenkarussell', 'instrumentenkarussell.html')]),
    ('Kapelle', [('Über uns', '#wer-wir-sind'), ('Organisation (TBVM)', 'tbvm.html'),
                 ('Marthadörfler', 'marthadoerfler.html'), ('Chronik', 'chronik.html')]),
    ('Notenblattl', 'notenblattl.html'),
    ('Kontakt', '#kontakt'),
]
# Roter Button: Standard und saisonale Variante. js/main.js tauscht Text und Ziel im
# Zeitraum von–bis (jeweils einschließlich) aus; ohne JavaScript bleibt der Standard.
CTA = ('Mitspielen', 'mitspielen.html')
SAISON = {'von': '2026-11-01', 'bis': '2027-02-22',
          'text': 'Instrumentenkarussell', 'ziel': 'instrumentenkarussell.html'}
SOCIAL = [('Facebook', 'https://www.facebook.com/stadtmusikkapelleinnsbruckarzl', 'bi-facebook'),
          ('Instagram', 'https://www.instagram.com/musikkapelle_arzl/', 'bi-instagram')]


def href(ziel, seite):
    return ('index.html' + ziel) if ziel.startswith('#') and seite != 'index.html' else ziel


def menue(seite):
    aktiv = lambda ziel: (not ziel.startswith('#')) and ziel == seite
    z = []
    z.append(f'<nav class="navbar navbar-expand-lg navbar-smk fixed-top{" solid" if seite in SOLID else ""}" id="hauptnavigation">')
    z.append('  <div class="container">')
    z.append('    <a class="navbar-brand" href="index.html" aria-label="Stadtmusikkapelle Innsbruck-Arzl – zur Startseite">')
    z.append('      <img class="logo-hell" src="img/logo.webp" alt="Logo der Stadtmusikkapelle Innsbruck-Arzl">')
    z.append('      <img class="logo-dunkel" src="img/logo-dunkel.webp" alt="Logo der Stadtmusikkapelle Innsbruck-Arzl" loading="lazy">')
    z.append('      <span class="marke">Stadtmusikkapelle<strong>Innsbruck-Arzl</strong></span>')
    z.append('      <span class="marke-kurz" aria-hidden="true">STMK <strong>Innsbruck-Arzl</strong></span>')
    z.append('    </a>')
    z.append('    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#menue" aria-controls="menue" aria-expanded="false" aria-label="Menü öffnen">')
    z.append('      <span class="navbar-toggler-icon"></span>')
    z.append('    </button>')
    z.append('    <div class="collapse navbar-collapse justify-content-end" id="menue">')
    z.append('      <ul class="navbar-nav">')
    for text, ziel in MENUE:
        if isinstance(ziel, list):
            gruppe_aktiv = any(aktiv(u) for _, u in ziel)
            z.append('        <li class="nav-item dropdown">')
            z.append(f'          <a class="nav-link dropdown-toggle{" active" if gruppe_aktiv else ""}" href="#" role="button" data-bs-toggle="dropdown" aria-expanded="false">{text}</a>')
            z.append('          <ul class="dropdown-menu">')
            for utext, uziel in ziel:
                a = ' active" aria-current="page"' if aktiv(uziel) else '"'
                z.append(f'            <li><a class="dropdown-item{a} href="{href(uziel, seite)}">{utext}</a></li>')
            z.append('          </ul>')
            z.append('        </li>')
        else:
            a = ' active" aria-current="page"' if aktiv(ziel) else '"'
            z.append(f'        <li class="nav-item"><a class="nav-link{a} href="{href(ziel, seite)}">{text}</a></li>')
    saison = (f' data-saison-von="{SAISON["von"]}" data-saison-bis="{SAISON["bis"]}"'
              f' data-saison-text="{SAISON["text"]}" data-saison-ziel="{href(SAISON["ziel"], seite)}"')
    z.append(f'        <li class="nav-item"><a class="nav-link btn-nav" href="{href(CTA[1], seite)}"{saison}>{CTA[0]}</a></li>')
    for i, (name, url, icon) in enumerate(SOCIAL):
        klasse = 'nav-item nav-social' + (' nav-social-folge' if i else '')
        z.append(f'        <li class="{klasse}"><a class="nav-link nav-icon" href="{url}" target="_blank" rel="noopener" aria-label="{name} (öffnet in neuem Fenster)"><i class="bi {icon}" aria-hidden="true"></i><span class="nav-icon-text">{name}</span></a></li>')
    z.append('      </ul>')
    z.append('    </div>')
    z.append('  </div>')
    z.append('</nav>')
    return '\n'.join(z)


def main():
    pruefen = '--check' in sys.argv
    abweichend = []
    for seite in SEITEN:
        pfad = ROOT / seite
        alt = pfad.read_text(encoding='utf-8')
        neu, n = re.subn(r'<nav class="navbar[^"]*" id="hauptnavigation">.*?</nav>', lambda m: menue(seite), alt, count=1, flags=re.S)
        if n != 1:
            sys.exit(f'{seite}: Navigation nicht gefunden')
        if neu != alt:
            abweichend.append(seite)
            if not pruefen:
                pfad.write_text(neu, encoding='utf-8')
    if pruefen and abweichend:
        print('Navigation weicht ab in: ' + ', '.join(abweichend) + '\n→ python3 tools/navigation.py ausführen')
        sys.exit(1)
    print(('Geprüft' if pruefen else 'Aktualisiert') + f': {len(SEITEN)} Seiten' + (f', geändert: {", ".join(abweichend)}' if abweichend and not pruefen else ''))


if __name__ == '__main__':
    main()
