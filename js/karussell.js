// Anmeldung Instrumentenkarussell: Formular wird als E-Mail im Mailprogramm geöffnet
(function () {
  var form = document.getElementById('karussell-formular');
  if (!form) return;
  var fehler = document.getElementById('karussell-fehler');
  var ziel = 'jugend@musik-innsbruck-arzl.at';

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

// Foto der Jugendbanda: zuerst das brave Bild, beim Darüberfahren zufällig eine lustige Variante
(function () {
  document.querySelectorAll('.wechselbild').forEach(function (box) {
    var lustig = box.querySelectorAll('.wechselbild-lustig');
    var letzte = -1;
    var zeigen = function () {
      var i = Math.floor(Math.random() * lustig.length);
      if (lustig.length > 1 && i === letzte) i = (i + 1) % lustig.length;
      letzte = i;
      lustig.forEach(function (img, n) { img.classList.toggle('sichtbar', n === i); });
      box.classList.add('lustig');
    };
    var zurueck = function () { box.classList.remove('lustig'); };
    if (window.matchMedia('(hover: hover)').matches) {
      box.addEventListener('mouseenter', zeigen);
      box.addEventListener('mouseleave', zurueck);
      box.addEventListener('focus', zeigen);
      box.addEventListener('blur', zurueck);
    } else {
      // Touch-Geräte: Antippen wechselt hin und her (Scrollen bleibt möglich)
      box.addEventListener('click', function () {
        if (box.classList.contains('lustig')) zurueck(); else zeigen();
      });
    }
  });
})();
