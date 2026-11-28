/* Darstellung hell / dunkel / automatisch (Systemeinstellung).
   Wird im <head> geladen, damit die Seite gleich in der richtigen Darstellung erscheint.
   Die Wahl wird nur im Browser gespeichert (localStorage), nicht an einen Server übertragen. */
(function () {
  var SCHLUESSEL = 'darstellung';
  var gewaehlt = 'auto';
  try { gewaehlt = localStorage.getItem(SCHLUESSEL) || 'auto'; } catch (e) { /* kein Speicher verfügbar */ }
  var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

  function anwenden() {
    var dunkel = gewaehlt === 'dunkel' || (gewaehlt === 'auto' && mq && mq.matches);
    document.documentElement.setAttribute('data-bs-theme', dunkel ? 'dark' : 'light');
  }
  anwenden();
  if (mq) {
    var aendern = function () { if (gewaehlt === 'auto') anwenden(); };
    if (mq.addEventListener) mq.addEventListener('change', aendern); else if (mq.addListener) mq.addListener(aendern);
  }

  document.addEventListener('DOMContentLoaded', function () {
    var gruppe = document.querySelector('.darstellung');
    if (!gruppe) return;
    var knoepfe = gruppe.querySelectorAll('[data-darstellung]');
    function markieren() {
      knoepfe.forEach(function (k) { k.setAttribute('aria-pressed', String(k.getAttribute('data-darstellung') === gewaehlt)); });
    }
    knoepfe.forEach(function (k) {
      k.addEventListener('click', function () {
        gewaehlt = k.getAttribute('data-darstellung');
        try { localStorage.setItem(SCHLUESSEL, gewaehlt); } catch (e) { /* nur für diesen Besuch */ }
        anwenden();
        markieren();
      });
    });
    markieren();
    gruppe.hidden = false;
  });
})();
