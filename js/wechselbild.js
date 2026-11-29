// Wechselbild (Instrumentenkarussell, Jugendbanda): zuerst das Ausgangsbild, beim Darüberfahren
// eine andere Variante, jeder Klick (oder Enter/Leertaste) schaltet zum nächsten Bild weiter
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
