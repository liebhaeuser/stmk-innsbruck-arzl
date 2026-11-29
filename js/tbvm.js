// TBVM „Wer macht was?“: Segment im Rad und Karte gegenseitig hervorheben
(function () {
  function markieren(team, an) {
    document.querySelectorAll('[data-team="' + team + '"]').forEach(function (el) { el.classList.toggle('aktiv', an); });
  }
  document.querySelectorAll('.tbvm-grafik [data-team]').forEach(function (el) {
    var t = el.getAttribute('data-team');
    el.addEventListener('mouseenter', function () { markieren(t, true); });
    el.addEventListener('mouseleave', function () { markieren(t, false); });
    el.addEventListener('focusin', function () { markieren(t, true); });
    el.addEventListener('focusout', function () { markieren(t, false); });
  });
})();
