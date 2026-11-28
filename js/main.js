(function () {
  var nav = document.getElementById('hauptnavigation');
  if (nav && !nav.classList.contains('solid')) {
    var onScroll = function () {
      nav.classList.toggle('scrolled', window.scrollY > 40);
      var hero = document.getElementById('hero-header');
      if (hero) {
        hero.classList.toggle('scrolled', window.scrollY > 100);
      }
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  var menue = document.getElementById('menue');
  if (nav && menue) {
    menue.addEventListener('show.bs.collapse', function () { nav.classList.add('menu-open'); });
    menue.addEventListener('hidden.bs.collapse', function () { nav.classList.remove('menu-open'); });
    menue.querySelectorAll('a.nav-link:not(.dropdown-toggle), a.dropdown-item').forEach(function (link) {
      link.addEventListener('click', function () {
        if (menue.classList.contains('show') && window.bootstrap) {
          window.bootstrap.Collapse.getOrCreateInstance(menue).hide();
        }
      });
    });
  }

  // Google Maps erst nach Klick laden (Datenschutz)
  var knopf = document.getElementById('karteLaden');
  if (knopf) {
    knopf.addEventListener('click', function () {
      var karte = document.getElementById('karte');
      var iframe = document.createElement('iframe');
      iframe.className = 'map-frame';
      iframe.title = 'Karte: Schusterbergweg 15, 6020 Innsbruck';
      iframe.loading = 'lazy';
      iframe.referrerPolicy = 'no-referrer-when-downgrade';
      iframe.src = 'https://www.google.com/maps?q=Schusterbergweg+15,+6020+Innsbruck&output=embed';
      karte.replaceWith(iframe);
    });
  }
})();

// IBAN in die Zwischenablage kopieren (Knöpfe mit data-kopieren)
document.querySelectorAll('[data-kopieren]').forEach(function (knopf) {
  knopf.addEventListener('click', function () {
    var text = knopf.getAttribute('data-kopieren');
    var fertig = function () {
      var alt = knopf.innerHTML;
      knopf.textContent = 'IBAN kopiert ✓';
      setTimeout(function () { knopf.innerHTML = alt; }, 2000);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(fertig, function () { window.prompt('IBAN:', text); });
    } else { window.prompt('IBAN:', text); }
  });
});
