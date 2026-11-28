// Anmeldung Instrumentenkarussell: Formular wird als E-Mail im Mailprogramm geöffnet
(function () {
  var form = document.getElementById('karussell-formular');
  if (!form) return;
  var fehler = document.getElementById('karussell-fehler');
  // Vorläufig: Testadresse statt jugend@musik-innsbruck-arzl.at (vor Go-live zurückstellen)
  var ziel = 'liebhaeuser@mailbox.org';

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!form.checkValidity()) {
      form.classList.add('was-validated');
      fehler.hidden = false;
      var erstes = form.querySelector(':invalid');
      if (erstes) erstes.focus();
      return;
    }
    fehler.hidden = true;
    var d = new FormData(form);
    var zeilen = ['Anmeldung zum Instrumentenkarussell', ''];
    var abschnitt = function (titel) { zeilen.push('', titel.toUpperCase()); };
    var feld = function (name) { zeilen.push(name + ': ' + (d.get(name) || '–')); };
    abschnitt('Kind');
    feld('Name des Kindes'); feld('Geburtsdatum'); feld('Adresse');
    abschnitt('Erziehungsberechtigte');
    feld('Erziehungsberechtigte/r'); feld('Telefon'); feld('E-Mail');
    abschnitt('Musikalische Interessen');
    feld('Musikalische Erfahrung');
    var wunsch = d.get('Instrumentenwunsch');
    if (wunsch === 'Ja') wunsch = 'Ja: ' + (d.get('Gewünschte Instrumente') || '–');
    zeilen.push('Instrumentenwunsch: ' + wunsch);
    abschnitt('Hinweise');
    zeilen.push(d.get('Besondere Hinweise') || '–');
    abschnitt('Einverständnis');
    feld('Fotoeinverständnis');
    zeilen.push('Verbindliche Anmeldung und Einverständnis: Ja');
    var betreff = 'Anmeldung Instrumentenkarussell: ' + d.get('Name des Kindes');
    window.location.href = 'mailto:' + ziel + '?subject=' + encodeURIComponent(betreff) + '&body=' + encodeURIComponent(zeilen.join('\n'));
  });

  var welche = document.getElementById('ins-welche');
  if (welche) welche.addEventListener('input', function () { if (welche.value) document.getElementById('ins-ja').checked = true; });
})();

// Foto der Jugendbanda: zuerst das brave Bild, beim Darüberfahren eine lustige Variante,
// jeder Klick (oder Enter/Leertaste) schaltet zum nächsten Bild weiter
(function () {
  document.querySelectorAll('.wechselbild').forEach(function (box) {
    var lustig = box.querySelectorAll('.wechselbild-lustig');
    var stand = 0; // 0 = brav, 1..n = lustige Varianten
    var zeige = function (n) {
      stand = n;
      lustig.forEach(function (img, i) { img.classList.toggle('sichtbar', i === n - 1); });
      box.classList.toggle('lustig', n > 0);
    };
    var weiter = function () { zeige((stand + 1) % (lustig.length + 1)); };
    box.addEventListener('click', weiter);
    box.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); weiter(); }
    });
    if (window.matchMedia('(hover: hover)').matches) {
      box.addEventListener('mouseenter', function () {
        if (stand === 0) zeige(1 + Math.floor(Math.random() * lustig.length));
      });
      box.addEventListener('mouseleave', function () { zeige(0); });
    }
  });
})();
