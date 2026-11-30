// Instrumentenkarussell: Instrumente drehen sich langsam im Kreis, beim Scrollen etwas schneller
(function () {
  const svg = document.querySelector('.karussell-bild svg');
  if (!svg) return;
  const dreh = svg.querySelector('.kb-dreh');
  const mitte = dreh.querySelector('.kb-mitte');
  const plaetze = [...dreh.querySelectorAll('.kb-platz')];
  const ruhig = window.matchMedia('(prefers-reduced-motion: reduce)');
  const N = plaetze.length, R = 200, CX = 300;
  let winkel = 0.35, letzt = null, sichtbar = true, scrollAlt = window.scrollY;

  function zeichnen(zeit) {
    const reihe = plaetze.map((p, i) => {
      const a = winkel + i * 2 * Math.PI / N;
      const tiefe = Math.cos(a);                // 1 = vorne, -1 = hinten
      const x = CX + R * Math.sin(a);
      const s = 0.85 + 0.6 * (tiefe + 1) / 2;
      const hub = ruhig.matches ? 0 : Math.sin(zeit / 650 + i * 1.7) * 9;
      p.setAttribute('transform', `translate(${x.toFixed(1)} 0)`);
      p.querySelector('.kb-ins').setAttribute('transform', `translate(0 ${(226 + 24 * tiefe + hub).toFixed(1)}) scale(${s.toFixed(3)})` + (p.dataset.dreh ? ` rotate(${p.dataset.dreh})` : ''));
      p.style.opacity = (0.7 + 0.3 * (tiefe + 1) / 2).toFixed(2);
      p.querySelector('.kb-stange').setAttribute('y2', (340 + 20 * tiefe).toFixed(1));
      return { el: p, tiefe };
    });
    reihe.push({ el: mitte, tiefe: 0 });
    reihe.sort((a, b) => a.tiefe - b.tiefe).forEach(r => dreh.appendChild(r.el));
  }

  // Querflöte behält ihre Schräglage
  plaetze.forEach(p => {
    const ins = p.querySelector('.kb-ins');
    const r = /rotate\(([-\d.]+)\)/.exec(ins.getAttribute('transform') || '');
    if (r) p.dataset.dreh = r[1];
  });

  function schritt(zeit) {
    if (letzt !== null && sichtbar && !ruhig.matches) {
      const dt = Math.min(zeit - letzt, 100);
      const scroll = window.scrollY - scrollAlt;
      winkel += dt * 0.00035 + scroll * 0.004;
    }
    scrollAlt = window.scrollY;
    letzt = zeit;
    zeichnen(zeit);
    requestAnimationFrame(schritt);
  }

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(e => { sichtbar = e[0].isIntersecting; }).observe(svg);
  }
  zeichnen(0);
  requestAnimationFrame(schritt);
})();
