/* Easter Egg (nur Jugendbanda-Seite): Wer fünfmal kurz hintereinander aufs Foto tippt
   (das dabei wie gewohnt die Bilder wechselt), hört den von der Jugendbanda aufgenommenen
   Tusch (audio/tusch.mp3) und es regnet Notenschlüssel. */
(function () {
  var bild = document.querySelector('.wechselbild');
  if (!bild) return;
  var klicks = 0, zuletzt = 0;
  var wenigBewegung = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var ansage = document.createElement('div');
  ansage.className = 'visually-hidden';
  ansage.setAttribute('aria-live', 'polite');
  document.body.appendChild(ansage);

  // Aufgenommener Tusch der Jugendbanda; wird erst beim ersten Antippen geladen
  var aufnahme = null;
  function zaehlen() {
    if (!aufnahme && window.Audio) { aufnahme = new Audio('audio/tusch.mp3'); aufnahme.preload = 'auto'; }
    var jetzt = Date.now();
    klicks = (jetzt - zuletzt < 700) ? klicks + 1 : 1; // Pause von mehr als 0,7 s: neu zählen
    zuletzt = jetzt;
    if (klicks >= 5) { klicks = 0; abspielen(); regen(); }
  }
  bild.addEventListener('click', zaehlen);
  bild.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') zaehlen(); });

  function abspielen() {
    if (!aufnahme) { tusch(); return; }
    try {
      aufnahme.currentTime = 0;
      var p = aufnahme.play();
      if (p && p.catch) p.catch(tusch); // Abspielen blockiert oder Datei fehlt: künstlicher Tusch
    } catch (e) { tusch(); }
  }

  // Ersatz: künstlich erzeugter Tusch (Web Audio)
  function tusch() {
    var AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    var ctx = new AC();
    var gesamt = ctx.createGain();
    gesamt.gain.value = 0.18;
    gesamt.connect(ctx.destination);
    function ton(freq, start, dauer) {
      var osz = ctx.createOscillator(), filter = ctx.createBiquadFilter(), g = ctx.createGain();
      osz.type = 'sawtooth';
      osz.frequency.value = freq;
      filter.type = 'lowpass';
      filter.frequency.value = 1900;
      var t = ctx.currentTime + start;
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(1, t + 0.025);
      g.gain.setValueAtTime(1, t + dauer - 0.08);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dauer);
      osz.connect(filter); filter.connect(g); g.connect(gesamt);
      osz.start(t); osz.stop(t + dauer + 0.02);
    }
    // „Ta-ta-ta-taaa“: G – C – E, dann C-Dur-Akkord
    ton(392.0, 0.00, 0.11);
    ton(523.3, 0.12, 0.11);
    ton(659.3, 0.24, 0.11);
    [523.3, 659.3, 784.0, 1046.5, 261.6].forEach(function (f) { ton(f, 0.36, 0.75); });
    setTimeout(function () { ctx.close && ctx.close(); }, 1500);
  }

  function regen() {
    ansage.textContent = 'Tusch! Es regnet Notenschlüssel.';
    setTimeout(function () { ansage.textContent = ''; }, 3000);
    var regen = document.createElement('div');
    regen.className = 'noten-regen';
    regen.setAttribute('aria-hidden', 'true');
    var zeichen = ['𝄞', '𝄞', '𝄞', '♪', '♫'];
    var anzahl = wenigBewegung ? 0 : 40;
    for (var i = 0; i < anzahl; i++) {
      var n = document.createElement('span');
      n.textContent = zeichen[Math.floor(Math.random() * zeichen.length)];
      n.style.left = (Math.random() * 100) + '%';
      n.style.fontSize = (1.4 + Math.random() * 2) + 'rem';
      n.style.animationDuration = (2.2 + Math.random() * 1.6) + 's';
      n.style.animationDelay = (Math.random() * 0.9) + 's';
      n.style.setProperty('--dreh', (Math.random() * 360 - 180) + 'deg');
      if (i % 3 === 0) n.classList.add('noten-regen-rot');
      else if (i % 3 === 1) n.classList.add('noten-regen-gold');
      regen.appendChild(n);
    }
    if (wenigBewegung) {
      var hinweis = document.createElement('p');
      hinweis.className = 'noten-regen-hinweis';
      hinweis.textContent = 'Tusch! 𝄞';
      regen.appendChild(hinweis);
    }
    document.body.appendChild(regen);
    setTimeout(function () { regen.remove(); }, 5000);
  }
})();
