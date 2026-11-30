// Mitspielen: Formular wird als E-Mail im Mailprogramm geöffnet
(function () {
  var form = document.getElementById('mitspielen-formular');
  if (!form) return;
  var fehler = document.getElementById('mitspielen-fehler');
  // Vorläufig: Testadresse (vor Go-live auf die Vereinsadresse umstellen)
  var ziel = 'liebhaeuser@mailbox.org';

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!form.checkValidity()) {
      form.classList.add('was-validated');
      fehler.hidden = false;
      var erstes = form.querySelector('input:invalid, select:invalid, textarea:invalid');
      if (erstes) erstes.focus();
      return;
    }
    fehler.hidden = true;
    var d = new FormData(form);
    var feld = function (name) { return name + ': ' + (d.get(name) || '–'); };
    var zeilen = [
      'Hallo!', '',
      'Ich interessiere mich dafür, bei der Stadtmusikkapelle Innsbruck-Arzl mitzuspielen.', '',
      feld('Name'), feld('Instrument'), feld('Erfahrung'), feld('E-Mail'), feld('Telefon')
    ];
    var nachricht = (d.get('Nachricht') || '').trim();
    if (nachricht) zeilen.push('', nachricht);
    zeilen.push('', 'Viele Grüße', d.get('Name'));
    var betreff = 'Mitspielen: ' + d.get('Name') + ' (' + d.get('Instrument') + ')';
    window.location.href = 'mailto:' + ziel + '?subject=' + encodeURIComponent(betreff) + '&body=' + encodeURIComponent(zeilen.join('\n'));
  });
})();
