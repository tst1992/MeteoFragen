/* ==========================================================================
   MeteoFragen – Offlinebetrieb. index.html enthält Stylesheet, Programm und
   Fragedaten; Karten und Skizzen liegen unter bilder/. Alles wird bei der
   Installation abgelegt und danach zuerst aus dem Zwischenspeicher bedient.
   Die Versionskennung ändert sich bei jeder Änderung an den Dateien, dann
   wird der alte Bestand verworfen. Alle Pfade sind relativ (GitHub Pages).
   ========================================================================== */

const BESTAND = "meteo-__VERSION__";

const DATEIEN = [
__DATEIEN__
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
