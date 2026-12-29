/* ==========================================================================
   MeteoFragen – Offlinebetrieb. index.html enthält Stylesheet, Programm und
   Fragedaten; Karten und Skizzen liegen unter bilder/. Alles wird bei der
   Installation abgelegt und danach zuerst aus dem Zwischenspeicher bedient.
   Die Versionskennung ändert sich bei jeder Änderung an den Dateien, dann
   wird der alte Bestand verworfen. Alle Pfade sind relativ (GitHub Pages).
   ========================================================================== */

const BESTAND = "meteo-b81ea0f4";

const DATEIEN = [
  "./",
  "index.html",
  "manifest.webmanifest",
  "icons/icon.svg",
  "icons/icon-192.png",
  "icons/icon-512.png",
  "icons/icon-maskable-512.png",
  "icons/apple-touch-icon.png",
  "bilder/9-3-3-winddreieck.svg",
  "bilder/9-5-4-loesung.png",
  "bilder/9-5-5-meldung.png",
  "bilder/9-6-1-seitenpeilung.jpg",
  "bilder/9-6-13-warmfront.jpg",
  "bilder/9-6-18-frage.jpg",
  "bilder/9-6-18-loesung.jpg",
  "bilder/9-6-4-rechtdrehend.png",
  "bilder/9-6-6-hoch.png",
  "bilder/9-8-3-bedeckung.jpg",
  "bilder/9-9-1-karte.jpg",
  "bilder/9-9-2-karte.jpg",
  "bilder/9-9-2-loesung.jpg",
  "bilder/9-9-3-karte.jpg",
  "bilder/9-9-3-loesung.jpg",
  "bilder/9-9-4-t48.jpg",
  "bilder/9-9-4-t72.jpg",
  "bilder/9-9-5-karte.jpg",
  "bilder/9-9-5-loesung.jpg"
];

self.addEventListener("install", (ereignis) => {
  ereignis.waitUntil(
    caches.open(BESTAND)
      .then((bestand) => bestand.addAll(DATEIEN))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (ereignis) => {
  ereignis.waitUntil(
    caches.keys()
      .then((namen) => Promise.all(namen.filter((n) => n !== BESTAND).map((n) => caches.delete(n))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (ereignis) => {
  const anfrage = ereignis.request;
  if (anfrage.method !== "GET") return;
  if (new URL(anfrage.url).origin !== self.location.origin) return;

  ereignis.respondWith(
    caches.match(anfrage, { ignoreSearch: true }).then((gefunden) => {
      if (gefunden) return gefunden;
      return fetch(anfrage)
        .then((antwort) => {
          if (antwort && antwort.ok && antwort.type === "basic") {
            const kopie = antwort.clone();
            caches.open(BESTAND).then((bestand) => bestand.put(anfrage, kopie));
          }
          return antwort;
        })
        .catch(() => {
          // Seitenaufruf ohne Netz: Startseite ausliefern
          if (anfrage.mode === "navigate") return caches.match("index.html");
          return Response.error();
        });
    })
  );
});
