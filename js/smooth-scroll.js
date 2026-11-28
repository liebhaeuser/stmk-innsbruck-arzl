(function () {
  var navLinks = document.querySelectorAll('a[href^="#"]');

  navLinks.forEach(function (link) {
    link.addEventListener('click', function (e) {
      e.preventDefault();
      var targetId = this.getAttribute('href').slice(1);

      // Schließe offenes Menü wenn offen
      var menue = document.getElementById('menue');
      if (menue && menue.classList.contains('show') && window.bootstrap) {
        window.bootstrap.Collapse.getOrCreateInstance(menue).hide();
      }

      var target = document.getElementById(targetId);
      if (target) {
        // Führe langsames Scrollen an
        var main = document.getElementById('inhalt');
        main.scrollIntoView({ behavior: 'smooth' });
      }
    });
  });
})();
