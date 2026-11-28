// Galerie "Wer wir sind": Klick auf ein Foto öffnet eine Vollbild-Ansicht (Bootstrap-Modal mit Karussell)
(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll('.galerie .galerie-link'));
  if (!links.length || !window.bootstrap) return;

  var slides = links.map(function (a, i) {
    var img = a.querySelector('img');
    return '<div class="carousel-item' + (i === 0 ? ' active' : '') + '">' +
      '<img src="' + a.getAttribute('href') + '" alt="' + img.getAttribute('alt').replace(/"/g, '&quot;') + '" loading="lazy">' +
      '</div>';
  }).join('');

  var modal = document.createElement('div');
  modal.className = 'modal fade lightbox';
  modal.id = 'lightbox';
  modal.tabIndex = -1;
  modal.setAttribute('aria-label', 'Fotos in Großansicht');
  modal.setAttribute('aria-hidden', 'true');
  modal.innerHTML =
    '<div class="modal-dialog modal-fullscreen"><div class="modal-content">' +
      '<div class="lightbox-kopf"><span class="lightbox-zaehler" aria-live="polite"></span>' +
      '<button type="button" class="lightbox-zu" data-bs-dismiss="modal" aria-label="Schließen"><i class="bi bi-x-lg" aria-hidden="true"></i></button></div>' +
      '<div id="lightbox-karussell" class="carousel slide" data-bs-interval="false" data-bs-touch="true" data-bs-keyboard="true">' +
        '<div class="carousel-inner">' + slides + '</div>' +
        '<button class="carousel-control-prev" type="button" data-bs-target="#lightbox-karussell" data-bs-slide="prev"><span class="carousel-control-prev-icon" aria-hidden="true"></span><span class="visually-hidden">Vorheriges Foto</span></button>' +
        '<button class="carousel-control-next" type="button" data-bs-target="#lightbox-karussell" data-bs-slide="next"><span class="carousel-control-next-icon" aria-hidden="true"></span><span class="visually-hidden">Nächstes Foto</span></button>' +
      '</div>' +
      '<p class="lightbox-text"></p>' +
    '</div></div>';
  document.body.appendChild(modal);

  var bsModal = new bootstrap.Modal(modal);
  var karussellEl = modal.querySelector('#lightbox-karussell');
  var karussell = new bootstrap.Carousel(karussellEl, { interval: false, ride: false, touch: true, keyboard: true, wrap: true });
  var zaehler = modal.querySelector('.lightbox-zaehler');
  var text = modal.querySelector('.lightbox-text');
  var items = modal.querySelectorAll('.carousel-item');

  function beschriften(i) {
    zaehler.textContent = (i + 1) + ' / ' + items.length;
    text.textContent = items[i].querySelector('img').getAttribute('alt');
  }
  karussellEl.addEventListener('slid.bs.carousel', function (e) { beschriften(e.to); });

  // Pfeiltasten auch ohne Fokus auf dem Karussell
  modal.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') karussell.prev();
    if (e.key === 'ArrowRight') karussell.next();
  });

  links.forEach(function (a, i) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      items.forEach(function (it, n) { it.classList.toggle('active', n === i); });
      beschriften(i);
      bsModal.show();
    });
  });
})();
