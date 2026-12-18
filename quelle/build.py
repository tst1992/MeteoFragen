# Aufruf: python3 quelle/build.py .
# Baut index.html und sw.js aus index.src.html, KVR-Stylesheet, meteo.css und fragen.py
import json, os, subprocess, sys, hashlib
H = os.path.dirname(os.path.abspath(__file__))
ZIEL = sys.argv[1]
daten = subprocess.check_output([sys.executable, "-I", os.path.join(H, "fragen.py")]).decode()
css = open(os.path.join(H, "kvr-ii-style.css"), encoding="utf-8").read().replace("KVR II\n   Gestaltung übernommen aus dem SSS-Trainer Seemannschaft.", "MeteoFragen\n   Gestaltung übernommen aus KVR II.") + open(os.path.join(H, "meteo.css"), encoding="utf-8").read()
html = open(os.path.join(H, "index.src.html"), encoding="utf-8").read()
html = html.replace("/*__CSS__*/", css).replace("/*__DATEN__*/", daten.replace("</", "<\\/"))
open(os.path.join(ZIEL, "index.html"), "w", encoding="utf-8").write(html)
bilder = sorted("bilder/" + f for f in os.listdir(os.path.join(ZIEL, "bilder")))
dateien = ["./", "index.html", "manifest.webmanifest", "icons/icon.svg", "icons/icon-192.png", "icons/icon-512.png", "icons/icon-maskable-512.png", "icons/apple-touch-icon.png"] + bilder
h = hashlib.sha1()
for f in dateien[1:]:
    h.update(open(os.path.join(ZIEL, f), "rb").read())
version = h.hexdigest()[:8]
sw = open(os.path.join(H, "sw.src.js"), encoding="utf-8").read()
sw = sw.replace("__VERSION__", version).replace("__DATEIEN__", ",\n".join(f'  "{d}"' for d in dateien))
open(os.path.join(ZIEL, "sw.js"), "w", encoding="utf-8").write(sw)
print("ok", version, len(html))
