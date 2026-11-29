/* Blendet vergangene Termine aus und zeigt je Liste höchstens data-max Einträge (data-max="alle": alle).
   Die Termine selbst stehen in data/termine.json (tools/termine.py). */
(function () {
  var jetzt = new Date();
  document.querySelectorAll('[data-termine]').forEach(function (liste) {
    var maxAttr = liste.getAttribute('data-max');
    var max = maxAttr === 'alle' ? Infinity : (parseInt(maxAttr, 10) || 3);
    var sichtbar = 0;
    liste.querySelectorAll('.termin[data-ende]').forEach(function (t) {
      var ende = new Date(t.getAttribute('data-ende'));
      var zeigen = !(ende < jetzt) && sichtbar < max;
      t.hidden = !zeigen;
      if (zeigen) sichtbar++;
    });
    var leer = liste.querySelector('.termine-leer');
    if (leer) leer.hidden = sichtbar > 0;
  });
})();
