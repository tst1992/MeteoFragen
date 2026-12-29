# Fragedaten MeteoFragen. Textformat der Antworten:
#   Zeile "- x"   Aufzählung
#   Zeile "1. x"  nummerierte Liste
#   Zeile "## x"  Zwischentitel
#   **x**         fett
#   Leerzeile     neuer Absatz
# Felder: thema, nr, frage, antwort, lang (ausführliche Antwort, siehe KURZ), korrigiert, art ("normal" | "karte" | "skizze"),
#   frageBilder, antwortBilder, loesungBilder, legende, teile, kontext
import json, sys

THEMEN = [
    ("9.1", "Luftdruck"),
    ("9.3", "Wind"),
    ("9.4", "Messgeräte"),
    ("9.5", "Wolken, Nebel, Gewitter"),
    ("9.6", "Druckgebilde, Fronten, Trog"),
    ("9.7", "Windsysteme, Seegang"),
    ("9.8", "Seewetterberichte"),
    ("9.9", "Aufgaben mit Wetterkarten"),
]

F = []
def q(thema, nr, frage, antwort, **kw):
    d = {"id": f"{thema}-{nr}", "thema": thema, "nr": nr, "frage": frage.strip(), "antwort": antwort.strip()}
    d.update(kw)
    F.append(d)

def B(src, alt, hell=True):
    return {"src": src, "alt": alt}

# ---------------------------------------------------------------- 9.1 Luftdruck
q("9.1", 1,
"Ermitteln Sie das Druckgefälle im Warmsektor, wenn der Abstand zwischen den Isobaren 1.000 hPa und 1.005 hPa 120 sm beträgt, sowie nordwestlich des Tiefdruckkerns, wenn der Abstand 50 sm beträgt?",
"""Der Gradient wird in hPa pro 60 sm angegeben.

- Warmsektor: 5 hPa × 60 sm / 120 sm = **2,5 hPa pro 60 sm**
- Nordwestlich des Tiefdruckkerns: 5 hPa × 60 sm / 50 sm = **6 hPa pro 60 sm**""", korrigiert=True)

q("9.1", 2,
"Die Isobare 990 hPa hat von der Isobare 995 hPa einen senkrechten Abstand von 100 sm. Wie gross ist der Gradient?",
"""995 hPa − 990 hPa = 5 hPa

5 hPa × 60 sm / 100 sm = **3 hPa pro 60 sm**""", korrigiert=True)

q("9.1", 3,
"Der Luftdruck fällt in unseren Breiten (ca. 45° bis 55° N) bei sonnigem Wetter relativ stark (0,5 bis 1 hPa). Abends hört der Luftdruckfall auf, am Tage vorhandene Wolken lösen sich weitgehend auf. Welche Schlussfolgerung ist für den weiteren Wetterablauf zu ziehen?",
"""Es handelt sich bei dem Luftdruckabfall nur um die **tägliche Luftdruckwelle**, voraussichtlich dauert das schöne Wetter noch an. Solange der Tagesgang des Luftdrucks nicht gestört ist, bleibt das Wetter unverändert gut.""",
korrigiert=True, korrekturNotiz="Fragetext: Breitenangabe auf «ca. 45° bis 55° N» korrigiert.")

q("9.1", 4,
"Der Luftdruck fällt stark (über 1 hPa pro Stunde), der Druckfall vermindert sich auch abends nicht wesentlich, gleichzeitig nehmen Wind und Wolken zu. Welche Schlussfolgerung ist für den weiteren Wetterablauf zu ziehen?",
"""Ist dem normalen Tagesgang des Luftdrucks ein zusätzlicher Druckabfall überlagert, deutet dies auf eine **Wetterverschlechterung** hin. Da das Barometer stark fällt und gleichzeitig Wind und Bewölkung zunehmen, nähert sich wahrscheinlich ein **kräftiges Tiefdruckgebiet**. **Sturm** ist möglich.""")

q("9.1", 5,
"Erläutern Sie die Entstehung des Luftdrucks.",
"""Der Luftdruck entsteht durch das **Gewicht der über einer Fläche liegenden Luftsäule**. Die Luftmoleküle unterliegen der Schwerkraft, die unteren Schichten werden von den darüberliegenden zusammengedrückt, dadurch entsteht ein Druck auf die Erdoberfläche.

Die Höhe des Luftdrucks hängt vor allem ab von:
- der **Höhe** über dem Meeresspiegel (mit der Höhe nimmt der Druck ab)
- der **Temperatur** der Luft
- der **Dichte** der Luft""", korrigiert=True)

# ---------------------------------------------------------------- 9.3 Wind
q("9.3", 1,
"Der Wind wird ursächlich von der Druckgradientkraft erzeugt. Welche drei zusätzlichen Kräfte (Scheinkräfte) beeinflussen die Windgeschwindigkeit? (Zu beschreiben auf der Nordhalbkugel). Berücksichtigen Sie dabei den Isobarenverlauf (zyklonal bzw. antizyklonal gekrümmt, parallel verlaufend) und die Nähe von Hoch- bzw. Tiefdruckgebieten.",
"""- Die **Corioliskraft** lenkt den Wind auf der Nordhalbkugel nach rechts ab. Bei gleichem Isobarenabstand ist die Windgeschwindigkeit in niedrigen Breiten grösser als in hohen Breiten, da die Corioliskraft mit zunehmender Breite stärker wird.
- Die **Reibungskraft** bremst den Wind über See auf etwa 2/3 des geostrophischen Windes ab und lenkt ihn um etwa 22° zum tiefen Druck hin ab. Dadurch schneidet der Wind die Isobaren in Bodennähe unter einem Winkel.
- Die **Fliehkraft** wirkt bei gekrümmten Isobaren. Bei antizyklonal gekrümmten Isobaren, also im Bereich von Hochdruckgebieten, verstärkt sie die Windgeschwindigkeit. Bei zyklonal gekrümmten Isobaren, also im Bereich von Tiefdruckgebieten, schwächt sie den Wind dagegen ab.

Deshalb ist bei gleichem Isobarenabstand die Windgeschwindigkeit in Hochdruckgebieten meist grösser als in Tiefdruckgebieten.

Hinweis: Die Reibung ist keine Scheinkraft, sondern eine echte Kraft; Scheinkräfte sind Coriolis- und Fliehkraft.""", korrigiert=True)

q("9.3", 2,
"Welche Rolle spielt die Corioliskraft bei der Entstehung des Windes?",
"""Die Corioliskraft entsteht durch die **Erdrotation**. Auf der Nordhalbkugel werden Luftströmungen **nach rechts**, auf der Südhalbkugel nach links abgelenkt. Ihre Wirkung **nimmt mit zunehmender Breite zu** und ist am Äquator nahezu null.""")

q("9.3", 3,
"Wie erhält man aus dem Messergebnis, z. B. 300° bei 10 kn, den wahren Wind (Beschreibung mit Skizze erforderlich!), wenn bei der Messung die Segelyacht rwK = 270° mit 6 kn steuert?",
"""Durch den Fahrtwind wird an Bord zunächst nur der **scheinbare Wind** angezeigt. Mit Hilfe des **Winddreiecks** kann der wahre Wind vektoriell bestimmt werden:

1. Zuerst den Weg des Schiffes als Vektor einzeichnen: 270° mit 6 kn.
2. Am Endpunkt des Schiffskurs-Vektors den scheinbaren Wind als zweiten Vektor antragen: 300° mit 10 kn.
3. Der Vektor vom Anfangspunkt des Schiffskurs-Vektors bis zum Endpunkt des scheinbaren Windes ergibt den **wahren Wind**.

Ergebnis: Der wahre Wind weht **aus etwa 332° mit ca. 5,7 kn**.""",
korrigiert=True, antwortBilder=[B("bilder/9-3-3-winddreieck.svg", "Winddreieck: Fahrt 270° 6 kn, scheinbarer Wind 300° 10 kn, wahrer Wind aus 332° mit 5,7 kn")],
korrekturNotiz="Im Skript steht «aus etwa 337° mit ca. 5,5 kn». Nachgerechnet: 332°, 5,7 kn. Die Skizze ist neu gezeichnet.")

# ---------------------------------------------------------------- 9.4 Messgeräte
q("9.4", 1,
"Welche Faktoren sind hauptsächlich für das Wettergeschehen, also für Wind und Niederschläge, ausschlaggebend?",
"""Hauptsächlich ausschlaggebend sind:
- **Luftdruckänderungen**
- **Temperatur**
- **Luftfeuchte**""")

q("9.4", 2,
"Womit muss bei rasch fallendem Luftdruck gerechnet werden?",
"""Mit **Starkwind oder Sturm**.""")

q("9.4", 3,
"Bewerten Sie den Gebrauch von Windfahne und Anemometer an Bord einer seegehenden Yacht.",
"""Die Windmessung an Bord wird durch die Fahrt des Schiffes beeinflusst. Windfahne und Anemometer messen daher den **scheinbaren Wind**. Der wahre Wind kann nur durch **Berechnung**, z. B. mit einem Vektordreieck oder elektronischen Instrumenten, ermittelt werden.""")

q("9.4", 4,
"Worauf hat man an Bord beim Messen der Lufttemperatur zu achten?",
"""Die Temperatur sollte an einer Stelle gemessen werden, die
- **spritzwasserfrei** ist,
- **nicht durch Schiffskörper oder Segel** beeinflusst wird,
- sich möglichst auf der **Luvseite** befindet,
- im **Schatten** liegt.

Zusätzlich sollte der **Messfühler** (Thermometerkugel bzw. Sensor) sauber und salzfrei gehalten und nicht mit der Hand berührt werden.""", korrigiert=True)

# ---------------------------------------------------------------- 9.5 Wolken, Nebel, Gewitter
q("9.5", 1,
"""Erläutern Sie die Begriffe:
- absolute Feuchte
- relative Feuchte und
- Taupunkt""",
"""Die **absolute Feuchte** ist die tatsächlich in der Luft enthaltene Wasserdampfmenge in Gramm pro m³ Luft.

Die **relative Feuchte** gibt an, wie viel Prozent der maximal möglichen Wasserdampfmenge bei der aktuellen Temperatur tatsächlich in der Luft enthalten sind.

Der **Taupunkt** ist die Temperatur, auf die Luft abgekühlt werden muss, damit die relative Luftfeuchte 100 % erreicht. Dann beginnt Kondensation in Form von Tau, Nebel oder Wolken.""")

q("9.5", 2,
"Wie kann eine Luftmasse zur Sättigung gebracht werden? Nennen Sie Beispiele aus Nord- und Ostsee.",
"""Eine Luftmasse wird gesättigt, wenn die relative Luftfeuchte 100 % erreicht. Dies kann auf zwei Arten geschehen:

## 1. Abkühlung der Luft
Bei sinkender Temperatur kann Luft weniger Wasserdampf aufnehmen. Die Sättigungsfeuchte sinkt, bis sie der absoluten Feuchte entspricht. Die Luft ist gesättigt und Kondensation beginnt.
Beispiel: **Abkühlungsnebel im Frühjahr** über Nord- und Ostsee.

## 2. Zufuhr von Wasserdampf
Durch Verdunstung steigt die absolute Feuchte der Luft an, bis die Sättigungsmenge erreicht wird. Die relative Feuchte beträgt dann 100 %.
Beispiel: **Verdunstungsnebel im Herbst** über Nord- und Ostsee.""")

q("9.5", 3,
"Was bedeutet adiabatische Schichtung?",
"""**Adiabatisch** heisst: ohne Wärmeaustausch mit der Umgebung. Steigt Luft auf, dehnt sie sich aus und kühlt ab; sinkt sie ab, wird sie komprimiert und erwärmt sich. Bei einer adiabatischen Schichtung nimmt die Temperatur mit der Höhe genau so ab wie in einem aufsteigenden Luftpaket:
- **trockenadiabatisch** (ungesättigte, wolkenlose Luft): etwa **1 °C pro 100 m**
- **feuchtadiabatisch** (gesättigte Luft, in Wolken): etwa **0,65 °C pro 100 m** (weniger, weil bei der Kondensation Wärme frei wird)""", korrigiert=True)

q("9.5", 4,
"""Zeichnen Sie die Symbole für die folgende Stationsmeldung:

**SW 5, 20 kn, Sprühregen, 8 °C, 1002 hPa**""",
"""Stationskreis mit Windpfeil aus SW und 2 langen Fiedern (20 kn), links oben die Temperatur **8**, rechts oben der Luftdruck **1002**, links das Komma für **Sprühregen**.""",
korrigiert=True, art="skizze", legende=True,
loesungBilder=[B("bilder/9-5-4-loesung.png", "Stationssymbol: 8 links oben, 1002 rechts oben, Komma links, Windpfeil aus SW mit 2 Fiedern")],
korrekturNotiz="Fragetext: Im Skript steht «SW 4, 20 kn». 20 kn sind Bft 5, daher «SW 5».")

q("9.5", 5,
"Geben Sie die Bedeutung dieser Wettermeldung an.",
"""Wind **SE, 25 kn**, **diesig**, Lufttemperatur **5 °C**, Luftdruck **1008 hPa**.""",
legende=True, frageBilder=[B("bilder/9-5-5-meldung.png", "Stationsmeldung: 5 links oben, 1008 rechts oben, Gleichheitszeichen links, Windpfeil aus SE mit zweieinhalb Fiedern")])

q("9.5", 6,
"Was bedeutet die Angabe im Wetterbericht: „Nordwest um 6“?",
"""- Windrichtung zwischen **WNW und NNW** (Bereich von 45°, also NW ± 22,5°)
- mittlere Windstärke **etwa 6 Bft** (5 bis 7)
- Bei Wind aus dem NW-Sektor (meist labile Kaltluft) ist mit Böen etwa **2 Bft über dem Mittelwind** zu rechnen, also **Böen um 8 Bft möglich**.""", korrigiert=True)

q("9.5", 7,
"Sie befahren im Frühjahr die Deutsche Bucht und beobachten aufkommende warme und feuchte Luftmassen aus Südwest. Kann diese Situation zur Nebelbildung führen (die Antwort ist zu begründen!)?",
"""**Ja.** Im Frühjahr ist das Wasser der Deutschen Bucht noch kalt. Strömt warme und feuchte Luft darüber, kann sie unter den Taupunkt abgekühlt werden. Dadurch entsteht **Kaltwassernebel** beziehungsweise Seenebel.""")

q("9.5", 8,
"Welche Ursachen für die Nebelbildung können unterschieden werden?",
"""Nebel entsteht, wenn Luft bis zum Taupunkt gesättigt wird. Ursachen sind:
- **Abkühlung** der Luft bis zum Taupunkt (z. B. warme Luft über kaltem Wasser, nächtliche Ausstrahlung)
- **Zufuhr von Feuchtigkeit** durch Verdunstung (z. B. kalte Luft über warmem Wasser)
- **Mischung** zweier feuchter Luftmassen unterschiedlicher Temperatur""", korrigiert=True,
korrekturNotiz="Im Skript sind die Antworten zu Frage 8 und 9 vertauscht.")

q("9.5", 9,
"Welche 3 Arten von Nebel können unterschieden werden?",
"""- **Kaltwassernebel (Advektions- bzw. Seenebel):** warme, feuchte Luft strömt über kaltes Wasser und kühlt bis zum Taupunkt ab (z. B. Frühjahr in Nord- und Ostsee).
- **Warmwassernebel (Verdunstungsnebel, «Seerauch»):** kalte Luft strömt über wärmeres Wasser, starke Verdunstung (z. B. Herbst).
- **Strahlungsnebel:** nächtliche Ausstrahlung bei klarem Himmel und wenig Wind kühlt die Luft über Land ab; kann von dort auf Küstengewässer und Flussmündungen ziehen.""", korrigiert=True,
korrekturNotiz="Im Skript sind die Antworten zu Frage 8 und 9 vertauscht.")

q("9.5", 10,
"Nennen Sie die Anzeichen für ein aufziehendes Gewitter.",
"""Man erkennt das Gewitter an:
- **turmartigen, mächtigen Haufenwolken**
- ein noch vorhandener **Wind** aus bestimmter Richtung **schläft zunächst ein, frischt dann wieder auf** und kommt aus einer anderen, unvorhersehbaren Richtung
- aus einem auf Mittelwelle geschalteten Rundfunkgerät ertönen lange vor Gewitterausbruch starke **Störgeräusche**""")

q("9.5", 11,
"Beschreiben Sie die Gefahren, die ein aufziehendes Gewitter mit sich bringen kann.",
"""Die Gefahren eines Gewitters liegen in:
- **starken Böen**, die Sturm- bis Orkanstärke erreichen können
- **unvorhersehbaren Änderungen der Windrichtung**
- **starken Regenfällen**, die zur völligen Sichtminderung führen
- **Hagel**niederschlägen
- **Blitzschlag**""")

q("9.5", 12,
"Bei welcher Wolkenart treten Gewitter auf und wann bzw. wo ist diese Wolkenart zu erwarten?",
"""**Cumulonimbus**wolke(n); diese Wolkenart ist **beim bzw. nach dem Durchgang einer ausgeprägten Kaltfront** sowie **über Inseln und stark aufgeheizten Landflächen** zu erwarten. Die Atmosphäre muss dabei hochreichend **labil** bzw. feuchtlabil geschichtet sein.""")

q("9.5", 13,
"Nennen Sie eine der möglichen Gewitterarten über See.",
"""**Luftmassengewitter** (Wärmegewitter) oder **Frontgewitter** (an Kaltfronten).""")

q("9.5", 14,
"Welche Gefahren drohen einem Segelfahrzeug bei Gewitter?",
"""- **Böen bis Orkanstärke** aus häufig wechselnden Richtungen
- **starke Regenfälle** mit erheblicher Sichtminderung
- **Hagelschlag und Blitzschlag**
- **hoher Seegang und Kreuzsee**""")

q("9.5", 15,
"Woran können Sie die Annäherung eines Gewitters auf See erkennen?",
"""## Antwort 1
Markante Anzeichen für das Herannahen eines Gewitters sind:
- mächtige, turmartige **Haufenwolken (Cumulonimben)**
- der bisher vorhandene **Wind flaut ab** und frischt anschliessend aus anderen Richtungen wieder auf
- einsetzende **Abkühlung** der Luft
- auffällige **Störgeräusche** im Mittelwellenbereich des Rundfunkgerätes

## Antwort 2
Aus kleinen Cumuluswolken entwickelt sich schnell eine aufgetürmte Quellwolke, in der die Vertikalbewegungen Geschwindigkeiten von bis zu 100 km/h erreichen können. Mit zunehmendem Wachstum entsteht eine mächtige **Cumulonimbuswolke**.
Beim Eintreffen der Böenfront **steigt der Luftdruck oft kurz und sprunghaft an** («Gewitternase»), gleichzeitig **fällt die Temperatur** deutlich.""", korrigiert=True)

# ---------------------------------------------------------------- 9.6 Druckgebilde, Fronten, Trog
q("9.6", 1,
"""Sie segeln in der Ostsee vor dem Wind. In welcher Seitenpeilung liegt der tiefere Druck?

In welcher Seitenpeilung befindet sich dann der hohe Druck?""",
"""Wenn ein Schiff auf der Nordhalbkugel vor dem Wind segelt, liegt der **tiefere Druck** stets etwas vorlicher (ca. 22°), etwa 2 Strich vor querab, auf der **Backbordseite**. Seitenpeilung **ca. 292°**.

Der **hohe Druck** befindet sich etwas achterlicher (ca. 22°) als querab auf der **Steuerbordseite**. Seitenpeilung **ca. 112°**.""",
antwortBilder=[B("bilder/9-6-1-seitenpeilung.jpg", "Skizze: Schiff vor dem Wind, Tief an Backbord ca. 22° vorlicher als querab, Hoch an Steuerbord ca. 22° achterlicher")])

q("9.6", 2,
"Wie unterscheiden sich das Randtief und das Teiltief hinsichtlich ihrer Entstehung?",
"""**Randtiefs** entstehen an einer **Kaltfront** (passive Kaltfront); es bildet sich eine Welle aus. Die **Teiltief**entwicklung setzt am **Okklusionspunkt** ein.""")

q("9.6", 3,
"Wie unterscheiden sich das Randtief und das Teiltief hinsichtlich ihrer Zugbahn? Wie wirkt sich dabei die Vertiefung eines Randtiefs aus?",
"""Das **Randtief** zieht meist auf **zyklonaler Bahn** gegen den Uhrzeigersinn um das Haupttief herum. Je stärker sich das Randtief vertieft, umso grösser ist die Tendenz, **polwärts einzudrehen**.

Das **Teiltief** dreht nicht ein wie das Randtief. Es entfernt sich auf **antizyklonaler Bahn** vom Haupttief.""")

q("9.6", 4,
"Welche Windrichtungen beobachten Sie, wenn ein Tief mit seinem Kern nördlich von Ihnen von West nach Ost vorbeizieht? Wie bezeichnet man in diesem Fall die Richtungsänderung des Windes?",
"""Der Wind kommt zunächst aus **SE**, dreht über **S, SW und W nach NW**. Diese Richtungsänderung im Uhrzeigersinn heisst **rechtdrehend**.

(Skizze ist nicht verlangt.)""", korrigiert=True,
antwortBilder=[B("bilder/9-6-4-rechtdrehend.png", "Skizze: Tief zieht nördlich vorbei, Wind dreht an Position A von 1 bis 4 rechts")])

q("9.6", 5,
"Welche typischen Verlagerungsgeschwindigkeiten besitzen Tiefdruckgebiete?",
"""Grossräumige Tiefdruckgebiete (Zyklonen) bleiben nicht stationär, sondern verlagern sich. Dabei unterscheidet man:
- **schnelle Tiefs: 30–50 kn**
- **mittelschnelle Tiefs: 15–30 kn**
- **langsame Tiefs: unter 15 kn**""")

q("9.6", 6,
"Wie wehen Winde in einem Hochdruckgebiet?",
"""Im **Zentrum** des Hochs herrscht **Flaute**.

Aus dem Hoch (Antizyklone) weht der Wind auf der Nordhalbkugel **im Uhrzeigersinn** (antizyklonal) **heraus**.

Im Hoch **sinkt die Luft ab**, gerät dabei unter höheren Druck, erwärmt sich, trocknet aus und die Wolken lösen sich auf.""",
antwortBilder=[B("bilder/9-6-6-hoch.png", "Skizze: Hoch mit Windpfeilen, die im Uhrzeigersinn aus dem Hoch herauswehen")])

q("9.6", 7,
"Warum ist das Wetter bei Hochdrucklagen oft nicht so schön, wie allgemein erwartet wird (z. B. im April/Mai in der Nordsee)?",
"""Hochdruckgebiete besitzen eine **warme Seite** mit südlichen Winden und eine **kalte Seite** mit nördlichen Winden. Auf der kalten Seite wird über dem Wasser kalte und wolkenreiche Luft transportiert.

Zusätzlich kann sich in Hochdruckgebieten eine **Inversion** bilden. Dabei entsteht eine Übergangsschicht, an der sich ausgedehnte **Stratusbewölkung** entwickeln kann.""")

q("9.6", 8,
"Was versteht man unter dem Begriff Rückseitenwetter?",
"""Nach Durchzug der (Kalt-)Front **klart es rasch auf**, die **Sicht wird deutlich besser**. Einige Stunden später kann es erneut zu **Schauern und auch zu Gewittern** kommen, wenn nicht ein nachfolgender Hochdruckkeil das postfrontale Wetter stabilisiert.""")

q("9.6", 9,
"Welche Wettererscheinungen treten kurz vor und beim Passieren der Kaltfront auf?",
"""## Kurz vor der Kaltfront
- Luftdruck fällt wieder
- Windgeschwindigkeit nimmt zu
- Wolkenwand aus tief hängenden Nimbostratuswolken (Cumulonimben möglich)
- beginnender Niederschlag

## Beim Passieren der Front
- Luftdruck **steigt sprunghaft**
- **Windsprung, rechtdrehend**
- Zunahme der Windgeschwindigkeit, **Böen**
- **schauerartiger Niederschlag**, schlechte Sicht
- **Temperatur sinkt**
- Sicht verbessert sich, Rückseitenwetter""")

q("9.6", 10,
"Welche Sicht- und Wetterverhältnisse erwartet man typischerweise vor, während und nach der Warmfront?",
"""1. **Vor der Warmfront:** Bewölkung verdichtet sich, länger andauernder Regen (Landregen), Sicht verschlechtert sich zunehmend.
2. **Beim Durchgang:** Regen hört auf, Wind dreht nach rechts (meist von S auf SW), Temperatur steigt.
3. **Nach der Warmfront (Warmsektor):** feuchtwarme Luft, diesig bis mässige Sicht, oft Sprühregen, Nebelgefahr über kaltem Wasser, Wolkenauflockerungen möglich.

(Sichtbesserung mit Schauern und Böen gehört zur Rückseite der Kaltfront, nicht der Warmfront.)""", korrigiert=True)

q("9.6", 11,
"Beschreiben Sie Wolkenform und Niederschlag beim Durchzug der zur Zyklone gehörenden Warmfront, dem folgenden Warmsektor und der typischen Kaltfront.",
"""Beim Aufzug einer **Warmfront** erscheinen zuerst **Cirrus**wolken, dann **Cirrostratus**wolken, die sich zu **Altostratus**wolken verdichten, gefolgt von **Nimbostratus**wolken, aus denen **Dauerregen** fällt.

Nach dem Durchgang der Warmfront folgt der **Warmluftsektor** mit **Stratocumulus- und Altocumulus**wolken, verbunden mit **Sprühregen**.

An der **Kaltfront** bilden sich hochreichende **Cumulonimbus**wolken (teils auch Nimbostratus) mit kräftigen, **schauerartigen Niederschlägen**, oft mit Böen und Gewittern. Nach Durchgang der Kaltfront lockert die Bewölkung auf, daneben hochreichende Cumuluswolken mit Schauern (Rückseitenwetter).""", korrigiert=True)

q("9.6", 12,
"Geben Sie die ungefähre Entfernung an, auf der man am Wolkenbild die ersten Anzeichen für das Herannahen einer Warmfront ausmachen kann.",
"""Als erste Anzeichen einer ausgeprägten Warmfront erscheinen die **Cirren ca. 500–600 Kilometer** vor der Bodenfront.""")

q("9.6", 13,
"Zeichnen Sie einen senkrechten Schnitt durch eine Warmfront.",
"""Warmluft gleitet flach auf die Kaltluft auf. Von vorne nach hinten: **Cirrus (ca. 600 km vor der Bodenfront), Cirrostratus, Altostratus, Nimbostratus** mit **Dauerregen** kurz vor der Bodenfront.

Diese Skizze sollte man mehrfach üben und schnell zeichnen können.""",
art="skizze", loesungBilder=[B("bilder/9-6-13-warmfront.jpg", "Senkrechter Schnitt durch eine Warmfront mit Cirrus, Cirrostratus, Altostratus, Nimbostratus und Dauerregen")])

q("9.6", 14,
"Kann eine Warmfront eine Temperatur von −1 °C haben?",
"""**Ja, natürlich.**

Entscheidend ist nicht die absolute Temperatur, sondern dass die **nachfolgende Luftmasse wärmer ist als die vorherige**. Wenn zuvor beispielsweise −10 °C herrschten, kann auch −1 °C eine Warmfront darstellen.""")

q("9.6", 15,
"Was versteht man unter einer Okklusion?",
"""Eine Okklusion ist die Front in einem Tiefdruckgebiet, bei der die **Kaltfront die Warmfront eingeholt** hat.""")

q("9.6", 16,
"Erläutern Sie die Entstehung einer Okklusion. Welche Unterscheidungen gibt es dabei?",
"""Durch die höhere Verlagerungsgeschwindigkeit **holt die Kaltfront die Warmfront ein** und hebt die Warmluft vom Boden ab.

Ist die Luft vor der Front kälter als hinter der Front, so nimmt diese Warmfrontcharakter an (**Warmfrontokklusion**), im anderen Fall Kaltfrontcharakter (**Kaltfrontokklusion**).""")

q("9.6", 17,
"Welche Zugbahn wird ein okkludiertes Tief auf der Nordhalbkugel voraussichtlich nehmen? Welche Aussage können Sie über seine Bahngeschwindigkeit machen?",
"""Ein okkludiertes Tief schwenkt auf der Nordhalbkugel **nach links** von seiner bisherigen Bahn (**Poltendenz**). Die Bahngeschwindigkeit **verringert sich**.""")

q("9.6", 18,
"In einer Wetterkarte mit Warm-, Kalt- und Okklusionsfronten sollen die vorherrschenden Windrichtungen an verschiedenen Punkten eingezeichnet werden.",
"""1. **Nordost**
2. **Süd**
3. **Südwest**
4. **Nordwest**
5. **umlaufender Wind**

Die Warm-, Kalt- und Okklusionsfronten sind dabei ebenfalls markiert. Wenn in der Fragestellung nichts zur Halbkugel angegeben ist, geht man von der Nordhalbkugel aus.""",
frageBilder=[B("bilder/9-6-18-frage.jpg", "Tiefdruckgebiet auf der Nordhalbkugel mit Warm-, Kalt- und Okklusionsfront und den Punkten 1 bis 5")],
antwortBilder=[B("bilder/9-6-18-loesung.jpg", "Lösung: Windpfeile an den Punkten 1 bis 5")])

q("9.6", 19,
"Nennen Sie die allgemeine Zuggeschwindigkeit einer Front, wenn diese von vielen Isobaren geschnitten wird.",
"""Je mehr Isobaren eine Front schneidet, desto **schneller** zieht sie. Ursache ist der **grössere Druckgradient** und damit die höhere Windgeschwindigkeit.""")

q("9.6", 20,
"Was ist eine Trogwetterlage, wann wird sie gefährlich und was entsteht dabei?",
"""Bei einem trogförmig angeordneten Isobarenverlauf, der Ähnlichkeit mit der unteren Hälfte eines Tiefs hat, spricht man von einem **Trog**. Ausser der Winddrehung und den Niederschlägen im Bereich der Trogachse sind normale Tröge ungefährlich. Allerdings besteht **Gewittergefahr**.

Liegen die **Isobaren im Trog sehr eng** beieinander, können dort die **gefährlichsten Stürme** der gemässigten Breiten auftreten. Durch die unterschiedliche Windrichtung hinter und vor der Trogachse entsteht **Kreuzsee** aus Dünung und Windsee.""")

TROG_KERN = """## Ablauf (gilt für Frage 21, 22 und 23)
- **Herannahen des Troges** (nach Durchgang der Kalt- oder Okklusionsfront): Der Luftdruck steigt nicht wie erwartet, sondern bleibt gleich oder fällt erneut. Der Wind dreht nicht auf NW, sondern behält seine Richtung bei oder **dreht zurück** und nimmt zu. Bewölkung und Niederschlag nehmen wieder zu. In der Karte: zyklonale Ausbuchtung der Isobaren, enger werdender Isobarenabstand.
- **Durchgang der Trogachse:** Der Wind **dreht rasch und kräftig nach rechts** (z. B. von SW auf NW), oft mit Sturmstärke und Böen; danach steigt der Luftdruck.
- **Seegang:** Durch die schnelle Winddrehung trifft neue Windsee auf die alte See bzw. Dünung aus anderer Richtung: **gefährliche Kreuzsee**."""

q("9.6", 21,
"Woran lässt sich ein herannahender Trog in einem Tief erkennen?",
"""## Vor der Trogachse
- In der Karte an der **zyklonalen Deformation bzw. Ausbuchtung der Isobaren**. Meist nimmt auch der **Abstand der Isobaren ab**, sodass sich der Druckgradient verschärft.
- Nach Durchgang der Kaltfront dreht der Wind **nicht auf NW** bis NNW, sondern **behält seine Richtung bei oder dreht zurück**.
- Der **Luftdruck steigt** nach Durchgang der Kaltfront **nicht an**, bleibt gleich oder beginnt erneut zu fallen. Die **Bewölkung nimmt zu** und Niederschläge folgen.

""" + TROG_KERN, korrigiert=True)

q("9.6", 22,
"Wie kann man an Bord das Herannahen eines Troges erkennen? Nennen Sie die wesentlichen Merkmale.",
"""## Vor der Trogachse
Wenn nach dem Durchgang einer Kalt- oder Okklusionsfront der **Luftdruck gleich bleibt oder sogar weiter fällt** und der **Wind rückdreht sowie zunimmt**, kann man mit der Entwicklung einer Trogwetterlage rechnen. Der Wind kann dabei **Sturmstärke** erreichen.

## Beim Durchgang der Trogachse
Der Wind dreht rasch nach rechts. Durch die Überlagerung von Windsee und Dünung aus verschiedenen Richtungen kann sich sehr schnell eine **gefährliche Kreuzsee** bilden.

""" + TROG_KERN, korrigiert=True)

q("9.6", 23,
"Womit muss man bei Trogwetterlagen bezüglich Wind und Seegang rechnen?",
"""## Wind
- **Vor der Trogachse:** Obwohl die Windstärke nach Durchgang der Kaltfront zunächst noch etwas abnimmt, muss man im weiteren Verlauf mit **deutlich zunehmendem Wind bis hin zu Sturmstärke** rechnen; der Wind behält seine Richtung bei oder dreht zurück.
- **Beim Durchgang der Trogachse:** rasche, kräftige **Rechtsdrehung** des Windes, oft mit Böen.

## Seegang
Mit der raschen Rechtsdrehung des Windes im Bereich der Trogachse entsteht häufig eine **sehr gefährliche Kreuzsee**.

""" + TROG_KERN, korrigiert=True)

# ---------------------------------------------------------------- 9.7 Windsysteme, Seegang
q("9.7", 1,
"Welches sind die typischen Merkmale des Mistral?",
"""- kalter, trockener Wind aus **N bis NW**, durch das Rhonetal düsenartig verstärkt
- entsteht nach Durchzug einer **Kaltfront** über Frankreich nach S/SE, verstärkt durch ein **Tief im Golf von Genua**
- deutlicher **Temperaturrückgang**
- **klarer Himmel und sehr gute Fernsicht**
- im Golfe du Lion häufig **über 8 Bft**, kurzer, steiler und heftiger Seegang
- Dauer meist **1 bis 3 Tage**, gelegentlich auch deutlich länger""", korrigiert=True)

q("9.7", 2,
"Beschreiben Sie die Etesien (den Meltemi).",
"""- jährlich wiederkehrender Wind in der **Ägäis**
- Richtung: **im Norden der Ägäis NE, in der Mitte N, im Süden NW**
- **Hoch über Südosteuropa / Tief über Kleinasien**
- **Mai bis Oktober**
- Da kontinentale Luft von den Etesien transportiert wird, herrscht **wolkenloses Wetter mit guter Sicht**.
- stärkste Ausprägung im **Juli und August**
- teilweise unangenehmer Seegang
- Die durchschnittliche Windgeschwindigkeit beträgt im Juli/August **5 Bft** in einem Streifen in der Mitte des Ägäischen Meeres.""", korrigiert=True)

q("9.7", 3,
"Im Mittelmeer kennt man verschiedene regionale Winde, die für die Sportschifffahrt gefährlich werden können. Machen Sie Angaben über den Regionalwind, der von der französischen Südküste her wehen kann.",
"""**Mistral**-Wetterlagen entstehen, wenn sich eine **Kaltfront über Frankreich nach Süden oder Südosten** verlagert und hinter der Front deutlich kühlere Luft nachströmt. Ein **Tiefdruckgebiet im Raum Genua** kann die Wetterlage zusätzlich verstärken. Der überwiegend aus **Nordwest** wehende Mistral wird durch den **Düseneffekt des Rhonetals** beschleunigt.

Er weht meist **1 bis 3 Tage**, gelegentlich deutlich länger, mit grosser Stärke. Der Himmel ist dabei **wolkenlos**, die Luft **sehr klar mit ausgezeichneter Fernsicht**.""", korrigiert=True)

q("9.7", 4,
"In welcher Gegend des Mittelmeerraumes trifft man auf den Mistral (Majestral)?",
"""- **Rhonetal** und Mittelmeerküste Frankreichs
- **Golfe du Lion**, Bereich Marseille / Toulon
- **Westküste Korsikas und Strasse von Bonifacio**
- **Balearen** und Nordwestküste Sardiniens""", korrigiert=True)

q("9.7", 5,
"In welcher früheren amtlichen Publikation des BSH fanden sich umfangreiche Informationen über den Mistral und seine Folgen?",
"""Im früheren **Seehandbuch Mittelmeer, Teil 1** des BSH. Dieses Seehandbuch wird heute nicht mehr herausgegeben.""")

q("9.7", 6,
"Erläutern Sie die Regel, nach der man aus der Windrichtung am Beobachtungsort auf die Richtung zum Kern der Zyklone schliessen kann.",
"""Mit dem **Rücken zum Wind** stehend, kann der Beobachter den Kern der Zyklone an seiner **linken Seite etwa 22°** (oder auch 20°) **vorlicher als querab** annehmen.""")

q("9.7", 7,
"Machen Sie Angaben über die Sicht- und Windverhältnisse, die in der Regel unmittelbar nach Durchgang der Kaltfront am Beobachtungsort zu erwarten sind.",
"""Unmittelbar nach Durchzug der Kaltfront **dreht der Wind** in der Regel **von SW auf NW** und **frischt stark auf**. Absinkende Kaltluft führt zur Wolkenauflösung. Es **klart auf, die Sicht ist gut**.""")

q("9.7", 8,
"Wie werden Seegangshöhen in Wetterberichten in Europa im Allgemeinen angegeben? Was bedeutet diese Angabe und womit muss man rechnen?",
"""In der Regel werden Seegangshöhen in **Metern** angegeben. Die Wellenhöhe (Seegangshöhe) stellt den **Mittelwert aus dem Drittel mit den höchsten Wellen** eines Seegangsfeldes dar. Sie wird **signifikante oder kennzeichnende Wellenhöhe H 1/3** genannt.

Es können **doppelt so hohe Wellen** auftreten wie die angegebenen signifikanten Wellenhöhen.""")

q("9.7", 9,
"In Küstennähe, in Mündungen grosser Flüsse und in Meerengen können Gezeiten erhebliche, periodische, in Richtung und Stärke wechselnde Strömungen hervorrufen. Geben Sie an, zu welcher Verformung der Oberflächenwellen dieses führt.",
"""## Strom und Wind in gleicher Richtung
- **Vergrösserung** der Wellenlänge
- **Abnahme** der Wellensteilheit

## Strom und Wind gegenläufig
- **Verkürzung** der Wellenlänge
- **Zunahme** der Wellensteilheit""")

q("9.7", 10,
"Wie ändert sich das Seegangsbild, wenn der Wind gegen den Strom weht?",
"""Die **Wellenlänge wird geringer**, die **Wellen werden höher** (steiler).""")

q("9.7", 11,
"Kreuzsee ist eine besondere Form des Seegangs. Unter welchen Bedingungen entsteht eine Kreuzsee?",
"""Kreuzsee entsteht, wenn sich **Wellenzüge aus unterschiedlichen Richtungen** und ggf. unterschiedlichen Ursprungs **überlagern** (Interferenz).""")

q("9.7", 12,
"Wo ist mit dem Auftreten von Kreuzseen zu rechnen? (Die Ortsangabe ist zu begründen/erläutern).",
"""Mit Kreuzseen ist zu rechnen:
- wenn **Dünung in ein Sturmfeld** einläuft
- wenn die Richtung eines Starkwindfeldes sich **rasch ändert**, wie beim **Passieren einer Kaltfront**
- **in Lee von Inseln**, weil die Wellen beim Passieren der Insel abgelenkt werden
- in gleicher Weise **hinter einer Bank**""")

q("9.7", 13,
"Nennen Sie Gründe für die besondere Gefährlichkeit von Kreuzseen.",
"""Die besondere Gefährlichkeit liegt in:
- der **unregelmässigen Form** der Wellen
- der besonderen **Steilheit und Höhe** (bis zum Doppelten der signifikanten Wellenhöhe)
- der **Verlagerungsrichtung**, die bis zu 90° von der Richtung der Windsee abweichen kann""")

q("9.7", 14,
"Was versteht man unter einer Kreuzsee?",
"""**Wellenzüge aus verschiedenen Richtungen** bilden eine Kreuzsee (z. B. nach dem Durchgang einer Kaltfront Dünung aus südwestlicher Richtung und Windsee aus westnordwestlicher Richtung).

In einer Kreuzsee **überlagern sich die Wellenhöhen** der einzelnen Wellenzüge. Dadurch können kurzfristig Wellenhöhen entstehen, die den **doppelten Betrag der kennzeichnenden Wellenhöhe** erreichen. Kreuzseen gelten als besonders gefährlich für die See- und Sportschifffahrt.""")

q("9.7", 15,
"Was ist unter dem Begriff „Grundsee“ zu verstehen? Beschreiben Sie, wie es insbesondere in der Nordsee (nicht in Flussmündungen!) zu diesem unangenehmen Seegang kommen kann.",
"""Man spricht allgemein von Grundsee, wenn Wellen aufgrund **geringer Wassertiefe durch den Meeresboden beeinflusst** und dadurch **aufgesteilt** werden. Es kommt zum Überbrechen hoher bzw. steiler Wellen.

Laufen lange und hohe Wellen aus tieferem Wasser in flachere Bereiche, beispielsweise in die Nordsee, wird die **Orbitalbewegung** der Wasserteilchen durch „Grundberührung“ abgebremst. Die Kreisbewegung der Wasserteilchen wird zunehmend **elliptisch**, wodurch die Wellen instabil werden und brechen.

Bei Grundsee entscheidet die Wassertiefe: Die Wellen brechen, wenn ihre **Höhe etwa 0,8 × die Wassertiefe** erreicht. (Das Kriterium «Wellenhöhe > 1/7 der Wellenlänge» gilt für das Brechen im tiefen Wasser.)""", korrigiert=True)

# ---------------------------------------------------------------- 9.8 Seewetterberichte
q("9.8", 1,
"Im Internet finden Sie eine Vorhersagekarte für den Bodenwind. Auf welche Höhe über der Meeresoberfläche bezieht sich die Vorhersage und welche Einheit der Windgeschwindigkeit wird bis auf wenige Ausnahmen verwendet?",
"""Die Höhe beträgt **10 m über der Meeresoberfläche**.

Die Einheit der Windgeschwindigkeit ist **Knoten**.""")

q("9.8", 2,
"Sie erhalten eine Starkwindwarnung (Near-Gale-Warning) über NAVTEX. Wie gross ist in der Regel der zeitliche Abstand vom Erhalt der Warnung bis zum Eintreffen des Ereignisses?",
"""Normalerweise **6 bis 8 Stunden** bevor der Starkwind einsetzt, in Einzelfällen auch kürzer.""")

q("9.8", 3,
"""Geben Sie an:
- in welcher Weise in einem Stationskreis die Himmelsbedeckung nach der vereinfachten Skala angezeigt wird,
- in welcher Weise der Bedeckungsgrad nach der ausführlichen Skala angegeben wird,
- wie bei der Beurteilung des Bedeckungsgrades verfahren wird, wenn am Schiffsort blauer Himmel, am Horizont aber einzelne Wolken erkennbar sind.

(Die Angabe kann auch zeichnerisch erfolgen.)""",
"""## Vereinfachte Skala (Stationskreis)
- Stationskreis leer: **wolkenlos**
- 1/4 gefüllt: **heiter bis 1/4 bedeckt**
- 1/2 gefüllt: **halb bedeckt**
- 3/4 gefüllt: **wolkig bis 3/4 bedeckt**
- ganz gefüllt: **bedeckt**
- Stationskreis mit liegendem Kreuz: **Bedeckungsgrad fraglich**

## Ausführliche Skala
Der Bedeckungsgrad wird in **Achteln** angegeben.

## Wolken nur am Horizont
Wolken am Horizont bis zu einer Höhe von etwa **10°** werden bei der Beurteilung des Bedeckungsgrades **nicht berücksichtigt**. In diesem Fall lautet die Angabe daher: **wolkenlos**.""",
legende=True, antwortBilder=[B("bilder/9-8-3-bedeckung.jpg", "Tabelle: Darstellung der Himmelsbedeckung im Stationskreis nach der vereinfachten Skala")])

q("9.8", 4,
"Nennen Sie mindestens 6 Möglichkeiten, um Wetterinformationen an Bord zu erhalten.",
"""- **UKW-Seefunk** (Küstenfunkstellen, Verkehrszentralen)
- **Hörfunk** (UKW, KW, LW)
- **NAVTEX**
- **SafetyNET** (Inmarsat)
- **RTTY** (Funkfernschreiben) und **Wetterfax** (Faksimile) über Kurzwelle
- **Internet und Apps** (z. B. DWD-Seewetter, Wetterdienste), auch über Satellit oder Mobilfunk
- **GRIB-Dateien** (Wind- und Druckvorhersagen) per E-Mail oder Satellit
- **Telefonabruf** und persönliche **Törnberatung** (z. B. DWD)
- **Hafenaushänge** und Hafenmeister""", korrigiert=True)

q("9.8", 5,
"Wie genau sind die Windvorhersagen in den Wetterberichten (Richtung, Stärke, Änderungen)?",
"""**Windrichtung:** Es werden nur die Hauptrichtungen **N, NE, E, SE, S, SW, W, NW** angegeben, mit einer Genauigkeit von **± 22,5°** (also ein Bereich von 45°). Windrichtungsänderung: recht- oder rückdrehend nur bei jeweils **mindestens 45°** Änderung. Umlaufender Wind nur bis **5 kn**.

**Windstärke:** Mittelwert über einen längeren Zeitraum; bei labilen Luftmassen (Schauern) ist mit Böen zu rechnen, die **2 Bft über dem Mittelwert** liegen können.

Bei der Angabe **„böig“** mit **2 Bft** stärkerem Wind rechnen!""", korrigiert=True)

q("9.8", 6,
"Seegebiete sind international festgelegt. In welchen amtlichen Veröffentlichungen können Sie nachlesen, wo sich z. B. das Seegebiet „Fischer“ (in Europa) befindet?",
"""- Im **„Funkdienst für die Klein- und Sportschifffahrt“** (AFuS) – Anlage 2.
- In der **„Admiralty List of Radio Signals“**.""")

# ---------------------------------------------------------------- 9.9 Aufgaben mit Wetterkarten
q("9.9", 1,
"""**Unterlagen:** Bodendruckvorhersagekarte vom 11.09.2017.

Sie planen eine Reise in der nördlichen Adria. Sie haben sich die Bodendruckvorhersagekarte eingeholt. Sie beabsichtigen, am 12.09.2017 Ihren Hafen an der kroatischen Küste zu verlassen und in südliche Richtung zu segeln.""",
"",
titel="Aufgabe 1",
frageBilder=[B("bilder/9-9-1-karte.jpg", "Bodendruckvorhersagekarte vom 11.09.2017, Mittelmeerraum")],
teile=[
 {"nr": "1.1", "frage": "Welches regionale Windsystem kann in der nördlichen Adria zu einer Wetterlage mit stürmischen Winden mit Orkanböen führen?",
  "antwort": "Die **Bora** ist in der Adria ein gefürchteter Wind, der aus **NNE bis NE** aus den nördlichen Gebieten des Balkans als **Fallwind** mit Sturmstärken in die Adria einfällt. Dieses Windsystem wird in zwei Typen unterschieden."},
 {"nr": "1.2", "frage": "Um welche Typen handelt es sich dabei und wie unterscheiden sich diese hinsichtlich der Wettererscheinungen?",
  "antwort": """## Antizyklonale Bora
Es überwiegt der Einfluss eines **Hochdruckgebietes** über dem mittel- oder osteuropäischen Festland. Typisch sind Wolkenbildung an den Gebirgskämmen, Wolkenauflösung über See sowie **klare, trockene Luft** mit Cumulusbewölkung.

## Zyklonale Bora
Es überwiegt der Einfluss einer **Mittelmeerzyklone**. Fronten mit zeitweiser Schichtbewölkung bringen heftige Sturmböen sowie **ergiebige Niederschläge** in Form von Regen, Hagel oder zeitweise Schnee mit sich. Die zyklonale Bora gilt als **gefährlicher**."""},
])

q("9.9", 2,
"""Die Abbildung zeigt eine 30-stündige Vorhersagekarte des Deutschen Wetterdienstes für den 13.06.

Zeichnen Sie farbig die **Trogachse** ein, die zum Tiefdruckgebiet gehört, welches mit seinem Kern zwischen Island und Schottland liegt!""",
"""Die Trogachse verläuft vom Tiefkern zwischen Island und Schottland nach Südwesten, entlang der stärksten zyklonalen Ausbuchtung der Isobaren (rote Linie).""",
titel="Aufgabe 2", art="karte",
frageBilder=[B("bilder/9-9-2-karte.jpg", "Vorhersagekarte des DWD für den 13.06., ohne Lösung")],
loesungBilder=[B("bilder/9-9-2-loesung.jpg", "Vorhersagekarte mit der Trogachse in Rot")])

q("9.9", 3,
"Sie erhalten die folgende Wetterkarte für den 31. Mai, 12:00 Uhr UTC.",
"",
titel="Aufgabe 3", korrigiert=True,
frageBilder=[B("bilder/9-9-3-karte.jpg", "Wetterkarte für den 31. Mai, 12 UTC, Europa")],
antwortBilder=[B("bilder/9-9-3-loesung.jpg", "Wetterkarte mit den Windpfeilen über Nord- und Ostsee in Rot")],
teile=[
 {"nr": "1.1", "frage": "Machen Sie Angaben zur örtlichen Lage des Hochdruckgebietes im oberen Kartenbereich.",
  "antwort": "Das Hoch hat seinen Schwerpunkt über **Südskandinavien**."},
 {"nr": "1.2", "frage": "Geben Sie die ungefähren Windrichtungen in den Bereichen Nordsee und Ostsee an. Orientieren Sie sich hierbei an dem Verlauf der 1030-hPa-Isobare.",
  "antwort": "- Nordsee: **E-lich bis SE-lich**\n- Ostsee: **NE-lich**"},
 {"nr": "1.3", "frage": "Welches Wetter haben Sie im Bereich der deutschen Ost- und Nordseeküste für die nächsten 12 Stunden zu erwarten? Wind über See mit Richtung und Stärke, Wolken, Luftfeuchte, Sicht, Nebel. Geben Sie eine kurze Begründung.",
  "antwort": """Ein **Hochdruckgebiet** mit Schwerpunkt über Südskandinavien bestimmt weiterhin weitgehend das Wetter in Deutschland. Es handelt sich um eine **stabile Wetterlage**.

- Ostsee: schwacher bis mässiger **NO-Wind**.
- Nordseeküste: schwacher bis mässiger Wind aus **östlichen Richtungen**, leicht böig, antizyklonaler Wind.

Zu erwarten sind **flache Cumulusbewölkung** mit stärkerer Entwicklung am Nachmittag, **geringe Luftfeuchte**, relativ **gute Sicht** und **keine Nebelgefahr**."""},
])

q("9.9", 4,
"""**Unterlagen:** Bodendruckvorhersagekarte vom 19.11.2004 mit Prognose T+48h und T+72h für den 21.11. und 22.11.

Sie planen eine Reise von der Elbe zur Ostküste von England. Über das Internet haben Sie in Cuxhaven Bodendruckvorhersagekarten erhalten. Sie werten diese zusammen mit Ihrer Crew aus. Zusätzlich liegen Ihnen Windvorhersagen für die Nordsee vor.""",
"",
titel="Aufgabe 4", korrigiert=True,
frageBilder=[B("bilder/9-9-4-t48.jpg", "Bodendruckvorhersagekarte T+48h für den 21.11."), B("bilder/9-9-4-t72.jpg", "Bodendruckvorhersagekarte T+72h für den 22.11.")],
teile=[
 {"nr": "1.1", "punkte": 8, "frage": "Über der Nordsee weht auf der Rückseite eines Tiefdruckgebiets über Russland ein nordwestlicher Wind. Welche typischen Verhältnisse sind hinsichtlich der Sicht, der Wettererscheinungen und der Böigkeit des Windes auf der Rückseite (hinter einer Kaltfront) zu erwarten?",
  "antwort": """**Wettererscheinungen:** Hinter einer Kaltfront entwickeln sich **Cumuluswolken** (Haufen- bzw. Schauerwolken), aber auch **Cumulonimbus**-Wolken; daraus können **Gewitter mit Hagel oder Graupel** entstehen.

**Sicht:** Da die Luftmasse auf der Rückseite einer Kaltfront kalt ist, herrscht normalerweise **gute Sicht**, Ausnahme in Schauernähe (bei Gewitter).

**Böigkeit:** Mit einer **erhöhten Böigkeit** muss aufgrund der Konstellation, Quellwolken und Schauer, gerechnet werden (labile Luftschichtung). Die Böen liegen etwa **2 Bft über dem Mittelwind**."""},
 {"nr": "1.2", "punkte": 4, "frage": "Wie wird sich die Windrichtung von der Vorhersagekarte T+48h bis T+72h in der Nordsee ändern? Welche Windrichtung erwarten Sie zum Zeitpunkt T+48h und T+72h in der Umgebung von Helgoland? Beschreiben Sie den Verlauf der Windrichtungsänderung!",
  "antwort": "- Wetterkarte T+48h: Wind aus **NW**\n- Wetterkarte T+72h: Wind aus **SSW**\n\nDie Windrichtung wird während dieser Zeit **von Nordwest über West auf Südwest** drehen."},
 {"nr": "1.3", "punkte": 2, "frage": "Ist der Wind rückdrehend oder rechtdrehend?",
  "antwort": "Der Wind ist **rückdrehend**."},
 {"nr": "1.4", "punkte": 2, "frage": "Welcher Typ von Front ist in der Bodendruckvorhersagekarte T+72h über der „Südwestlichen Nordsee“ eingezeichnet?",
  "antwort": "Es ist eine **Warmfront** eingezeichnet."},
 {"nr": "1.5", "punkte": 4, "frage": "Sie bleiben in Cuxhaven! Welche Wolkentypen erwarten Sie bei der Annäherung der Front bis zum Zeitpunkt T+72h über der Nordsee?",
  "antwort": "Vor einer Warmfront ziehen **Schichtwolken** auf, da die warme Luftmasse auf die kalte Luftmasse aufgleitet. Zuerst kommen einzelne **Cirren** (ca. 600 km vor der Warmfront), dann **Cirrostratus** (hohe Wolken), danach **Altostratus** (mittelhohe Wolken) bis zu **Nimbostratus** (niedrige Regenwolken)."},
])

q("9.9", 5,
"In der Bodendruckvorhersage soll der **Trog** mit einer gestrichelten Linie eingezeichnet werden, sowie **zwei Okklusionsfronten** markiert werden.",
"""Die Lösung ist in der Karte rot eingezeichnet: der Trog als Linie, die Okklusionsfronten mit Pfeilen.""",
titel="Aufgabe 5", art="karte",
frageBilder=[B("bilder/9-9-5-karte.jpg", "Bodendruckvorhersagekarte vom 07.01.2009, ohne Lösung")],
loesungBilder=[B("bilder/9-9-5-loesung.jpg", "Bodendruckvorhersagekarte mit Trog und markierten Okklusionsfronten in Rot")])

# ---------------------------------------------------------------- Kurzfassungen
# Die App zeigt die Kurzfassung als Musterlösung, die Antwort von oben bleibt
# über den Knopf «Ausführlich» abrufbar. Schlüssel: Frage-ID, bei Teilfragen (ID, Teil).
KURZ = {
"9.1-5": """Der Luftdruck entsteht durch das **Gewicht der Luftsäule**, die über einer Fläche liegt.

Er nimmt mit der **Höhe** ab und hängt ausserdem von **Temperatur** und **Dichte** der Luft ab.""",

"9.3-1": """- **Corioliskraft:** lenkt den Wind nach rechts ab. Bei gleichem Isobarenabstand weht er in niedrigen Breiten stärker als in hohen.
- **Reibungskraft:** bremst den Wind über See auf etwa 2/3 des geostrophischen Windes und lenkt ihn um etwa 22° zum tiefen Druck hin ab.
- **Fliehkraft:** wirkt nur bei gekrümmten Isobaren. Sie **verstärkt** den Wind am Hoch (antizyklonal) und **schwächt** ihn am Tief (zyklonal). Bei geraden, parallelen Isobaren entfällt sie.""",

"9.5-2": """Die Luft ist gesättigt, wenn die relative Feuchte 100 % erreicht. Zwei Wege:
- **Abkühlung** bis zum Taupunkt. Beispiel: **Abkühlungsnebel im Frühjahr** über Nord- und Ostsee.
- **Zufuhr von Wasserdampf** durch Verdunstung. Beispiel: **Verdunstungsnebel im Herbst** über Nord- und Ostsee.""",

"9.5-15": """- mächtige, turmartige **Haufenwolken (Cumulonimben)**
- der **Wind flaut ab** und frischt dann aus anderer Richtung böig auf
- beim Eintreffen der Böenfront **fällt die Temperatur** und der **Luftdruck steigt sprunghaft**
- **Störgeräusche** im Mittelwellenradio""",

"9.6-7": """- Auf der **kalten Seite** des Hochs bringen nördliche Winde **kalte, wolkenreiche Luft** über das Wasser.
- Im Hoch kann sich eine **Inversion** bilden, an der ausgedehnte **Stratusbewölkung** entsteht.""",

"9.6-11": """- **Warmfront:** Cirrus, Cirrostratus, Altostratus, dann Nimbostratus mit **Dauerregen**
- **Warmsektor:** Stratocumulus und Altocumulus mit **Sprühregen**
- **Kaltfront:** hochreichende Cumulonimben mit **kräftigen Schauern**, oft Böen und Gewitter""",

"9.6-20": """- **Was:** trogförmige Ausbuchtung der Isobaren, ähnlich der unteren Hälfte eines Tiefs.
- **Gefährlich:** wenn die **Isobaren im Trog sehr eng** liegen. Dann drohen schwerste Stürme. Gewittergefahr besteht auch bei normalen Trögen.
- **Was entsteht:** Der Wind weht vor und hinter der Trogachse aus verschiedenen Richtungen, dadurch bildet sich **Kreuzsee**.""",

"9.6-21": """- In der Karte: **zyklonale Ausbuchtung der Isobaren**, meist mit engerem Isobarenabstand.
- Nach Durchgang der Kaltfront **steigt der Luftdruck nicht**, sondern bleibt gleich oder fällt erneut.
- Der Wind dreht **nicht auf NW**, sondern behält seine Richtung bei oder **dreht zurück**.
- **Bewölkung und Niederschlag** nehmen wieder zu.""",

"9.6-22": """Nach dem Durchgang einer Kalt- oder Okklusionsfront:
- Der **Luftdruck bleibt gleich oder fällt weiter**, statt zu steigen.
- Der **Wind dreht zurück** oder behält seine Richtung bei und **nimmt zu**, bis Sturmstärke möglich.
- **Bewölkung und Niederschlag** nehmen wieder zu.""",

"9.6-23": """- **Wind vor der Trogachse:** nimmt deutlich zu, bis **Sturmstärke**. Er behält seine Richtung bei oder dreht zurück.
- **Wind beim Durchgang der Trogachse:** rasche, kräftige **Rechtsdrehung**, oft mit Böen.
- **Seegang:** Durch die Winddrehung entsteht häufig eine **sehr gefährliche Kreuzsee**.""",

"9.7-2": """- jährlich wiederkehrender Wind in der **Ägäis**, **Mai bis Oktober**
- Richtung: im **Norden NE**, in der **Mitte N**, im **Süden NW**
- Ursache: **Hoch über Südosteuropa, Tief über Kleinasien**
- am stärksten im **Juli und August**, in der Mitte der Ägäis im Mittel **5 Bft**
- **wolkenlos, gute Sicht**, teilweise unangenehmer Seegang""",

"9.7-3": """Der **Mistral**:
- kalter Wind, überwiegend aus **Nordwest**, durch den **Düseneffekt des Rhonetals** verstärkt
- entsteht, wenn eine **Kaltfront über Frankreich nach S bis SE** zieht; ein **Tief bei Genua** verstärkt ihn
- weht mit grosser Stärke, meist **1 bis 3 Tage**, gelegentlich deutlich länger
- **wolkenlos, ausgezeichnete Fernsicht**""",

"9.7-14": """Eine Kreuzsee entsteht, wenn sich **Wellenzüge aus verschiedenen Richtungen überlagern**, z. B. Dünung aus SW und Windsee aus WNW nach einer Kaltfront.

Sie ist besonders gefährlich, weil einzelne Wellen die **doppelte kennzeichnende Wellenhöhe** erreichen können.""",

"9.7-15": """**Grundsee** entsteht, wenn der Meeresboden bei **geringer Wassertiefe** die Wellen beeinflusst: Sie werden **steiler und brechen**.

In der Nordsee laufen lange, hohe Wellen aus tiefem in flacheres Wasser. Durch die Grundberührung wird die **Orbitalbewegung abgebremst**. Die Wellen brechen, wenn ihre Höhe etwa **0,8 × die Wassertiefe** erreicht.""",

"9.8-4": """1. **UKW-Seefunk**
2. **Hörfunk**
3. **NAVTEX**
4. **SafetyNET** (Inmarsat)
5. **Wetterfax oder RTTY** über Kurzwelle
6. **Internet und Apps** (z. B. DWD)""",

"9.8-5": """- **Richtung:** 8 Hauptrichtungen (N, NE, E usw.), Genauigkeit **± 22,5°**. Umlaufend nur bis 5 kn.
- **Stärke:** Mittelwert über einen längeren Zeitraum. Bei Schauern oder der Angabe «böig» mit **2 Bft mehr** rechnen.
- **Änderungen:** recht- oder rückdrehend wird erst **ab 45°** Änderung angegeben.""",

("9.9-1", "1.2"): """- **Antizyklonale Bora:** Einfluss eines **Hochs** über Mittel- oder Osteuropa. Wolken an den Gebirgskämmen, über See Wolkenauflösung, **klare, trockene Luft**.
- **Zyklonale Bora:** Einfluss einer **Mittelmeerzyklone**. Schichtbewölkung, heftige Sturmböen und **ergiebige Niederschläge**. Sie gilt als **gefährlicher**.""",

("9.9-3", "1.3"): """**Begründung:** Das **Hoch** über Südskandinavien bestimmt das Wetter, die Lage ist **stabil**.

- **Wind Ostsee:** schwach bis mässig aus **NE**
- **Wind Nordsee:** schwach bis mässig aus **östlichen Richtungen**, leicht böig
- **Wolken:** flache Cumulusbewölkung, am Nachmittag stärker
- **Luftfeuchte** gering, **Sicht** gut, **keine Nebelgefahr**""",

("9.9-4", "1.1"): """- **Sicht:** **gut**, ausser in Schauernähe
- **Wettererscheinungen:** **Cumulus und Cumulonimbus** mit Schauern, auch **Gewitter mit Hagel oder Graupel** möglich
- **Böigkeit:** **erhöht**, weil die Luft labil geschichtet ist. Böen etwa **2 Bft über dem Mittelwind**.""",

("9.9-4", "1.5"): """Aufziehende **Schichtwolken** vor der Warmfront, in dieser Reihenfolge: **Cirrus**, **Cirrostratus**, **Altostratus**, **Nimbostratus**.""",
}

def kurzfassungen_einsetzen():
    offen = set(KURZ)
    for d in F:
        for schluessel, ziel in [(d["id"], d)] + [((d["id"], t["nr"]), t) for t in d.get("teile", [])]:
            if schluessel in KURZ:
                ziel["lang"] = ziel["antwort"]
                ziel["antwort"] = KURZ[schluessel]
                offen.discard(schluessel)
    if offen:
        raise SystemExit(f"Kurzfassung ohne Frage: {offen}")
kurzfassungen_einsetzen()

# Formatierung/Rechtschreibung ohne inhaltliche Korrektur: nicht markiert.
for d in F:
    d.setdefault("art", "normal")
    d.setdefault("korrigiert", False)

if __name__ == "__main__":
    from collections import Counter
    c = Counter(d["thema"] for d in F)
    print(len(F), dict(c), "korrigiert:", sum(d["korrigiert"] for d in F), file=sys.stderr)
    json.dump({"quelle": "SSS Wetterkunde, Prüfungsfragen 9.1 und 9.3 bis 9.9 (Skript SegelnAG, Stand 2026), mit Korrekturen",
               "themen": [{"id": t, "name": n} for t, n in THEMEN], "fragen": F},
              sys.stdout, ensure_ascii=False, separators=(",", ":"))
