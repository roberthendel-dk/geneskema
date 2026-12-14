// Fælles venstremenu til mockups. Aktivt punkt angives med <body data-aktiv="…">.
(function () {
  const ikon = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
  const punkter = [
    ["Overblik", "01-overblik.html", '<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>'],
    ["Arbejdstid", "02-registrering.html", '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'],
    ["Kalender", "06-kalender-mobil.html", '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>'],
    ["Genetillæg", "04-genetillaeg.html", '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/>'],
    ["Konstitutionstillæg", "#", '<path d="M12 15l-3.5 2 1-4-3-2.7 4-.3L12 6l1.5 4 4 .3-3 2.7 1 4z"/>'],
    ["Indberetning", "05-loenbilag.html", '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>'],
    ["Import", "#", '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>'],
    ["Historik", "#", '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 8v4l3 2"/>'],
    ["Statistik", "#", '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'],
    ["Indstillinger", "#", '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>']
  ];
  const aktiv = document.body.dataset.aktiv;
  const nav = document.querySelector("nav.menu");
  if (!nav) return;
  nav.innerHTML = '<div class="logo">Arbejdstid &amp; Genetillæg<small>Demo Medarbejder · 1234</small></div>' +
    punkter.map(([navn, href, d]) => `<a href="${href}"${navn === aktiv ? ' class="aktiv"' : ""}>${ikon(d)}${navn}</a>`).join("") +
    '<div class="bund">Udviklet af RH · version 1.0</div>';
})();
