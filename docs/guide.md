# Forschungsguide — Wie forscht man als Privatperson?

> Für alle die neugierig sind, keinen akademischen Hintergrund haben,
> und trotzdem echte Fragen ernsthaft verfolgen wollen.

---

## Die Grundidee

Forschen ist kein Geheimnis. Es ist ein Loop:

```
Beobachtung → Frage → Hypothese → Experiment → Analyse → neue Frage
```

Dieser Loop wiederholt sich. Immer wieder. Wolframs ganzes Lebenswerk
ist im Grunde dieser Loop — tausendmal durchlaufen über 20 Jahre.
Der Einstieg ist immer eine Beobachtung die dich stutzig macht.

---

## Schritt 1 — Die Beobachtung

Du experimentierst, spielst rum, simulierst etwas.
Irgendwann passiert etwas Unerwartetes.

**Sofort aufschreiben.** Nicht im Kopf behalten.

Was gehört rein:
- Datum
- Was hast du gemacht (exakte Parameter)
- Was hast du gesehen
- Warum ist das seltsam oder interessant

**Beispiel:**
```
[2026-04-06] Beobachtung #001
System: 1D CA, k=2, Radius 2
Startzustand: einzelne 1 in der Mitte, 200 Zellen
Rule: 110 (Radius-2-Äquivalent)
Beobachtung: nach ~40 Generationen entsteht eine stabile
Struktur die sich nicht weiter verändert.
Bei Radius 1 tritt das nicht auf.
Frage: Ist das ruleset-spezifisch oder radius-spezifisch?
```

**Wichtig:** So präzise dass du es in 6 Monaten exakt reproduzieren kannst.

---

## Schritt 2 — Die Frage

Aus der Beobachtung formulierst du eine konkrete, beantwortbare Frage.

Nicht: *"Warum ist das so?"* — zu breit.
Sondern: *"Passiert das nur bei dieser Rule, oder bei vielen Rules mit Radius 2?"*

Eine gute Forschungsfrage ist:
- **Eng** — nicht zu viel auf einmal
- **Testbar** — du kannst ein Experiment bauen das sie beantwortet
- **Klar** — ein Satz, keine Prosa

---

## Schritt 3 — Die Hypothese

Eine Hypothese ist eine Vermutung die du testen willst.
Sie muss falsch sein können — sonst ist sie keine Hypothese.

**Format:** *"Ich vermute dass X passiert wenn Y, weil Z."*

**Beispiel:**
```
[2026-04-07] Hypothese #001
"Radius-2 CAs mit k=2 tendieren häufiger zu stabilen
Strukturen als Radius-1 CAs — unabhängig vom Ruleset."

Begründung: größerer Radius = mehr Nachbarn = mehr
Dämpfung = leichter einen stabilen Zustand zu erreichen.
```

Dazu schreibst du direkt einen **Testplan** — wie genau willst du das prüfen?

```
Testplan:
- 100 zufällige Rules bei Radius 1 simulieren
- 100 zufällige Rules bei Radius 2 simulieren
- Nach 500 Generationen prüfen ob stabile Strukturen entstanden
- Ergebnisse vergleichen
```

---

## Schritt 4 — Das Experiment

Du baust den Test. Bei Software-Forschung heißt das: Code schreiben
der das automatisch durchführt. Nicht per Hand — die Engine macht die Arbeit.

Was du immer speicherst:
- **Rohdaten** — nicht nur das Endergebnis, die kompletten Daten
- **Den Code** — damit du es reproduzieren kannst
- **Die genauen Parameter** — jede Variable die du gesetzt hast

**Beispiel Ergebnisdokumentation:**
```
[2026-04-09] Experiment #001 — Ergebnisse
Radius 1: 12 von 100 Rules → stabile Strukturen
Radius 2: 41 von 100 Rules → stabile Strukturen

Startzustand: einzelne 1 in der Mitte
Generationen: 500
Stabilitätskriterium: keine Änderung in letzten 20 Generationen

Rohdaten: experiment_001.csv
Visualisierungen: /plots/exp001/
```

---

## Schritt 5 — Die Analyse

Was bedeuten die Ergebnisse? Drei mögliche Ausgänge:

**Hypothese bestätigt** → gut. Jetzt tiefer: warum? Was folgt daraus?

**Hypothese widerlegt** → auch gut. Das ist kein Scheitern — du hast
etwas ausgeschlossen. Wissenschaft lebt davon.

**Unklares Ergebnis** → das Experiment war vielleicht nicht präzise
genug, oder die Frage war zu breit. Verfeinern und neu testen.

**Beispiel:**
```
[2026-04-10] Analyse #001
Ergebnis bestätigt Hypothese. Radius 2 erzeugt ~3.4x häufiger
stabile Strukturen.

Neue Frage: Was haben die 41 stabilen Rules gemeinsam?
Gibt es Cluster oder Muster in ihrer Struktur?

Nächster Schritt: die 41 Rules kategorisieren.
```

Am Ende jeder Analyse steht die nächste Frage. Der Loop beginnt neu.

---

## Schritt 6 — Literaturvergleich

Irgendwann — nicht am Anfang, sondern wenn du etwas Konkretes hast —
schaust du ob jemand anderes ähnliches gemacht hat.

**Wo suchen:**
- arXiv.org — Sektion nlin.CG für Cellular Automata
- Google Scholar
- Semantic Scholar

**Drei mögliche Ergebnisse:**

| Situation | Was du machst |
|---|---|
| Jemand hat dasselbe untersucht | Ergebnisse vergleichen, von ihrer Methode lernen |
| Jemand hat etwas Verwandtes gemacht | Deine Arbeit ist eine Erweiterung — du zitierst sie |
| Nichts gefunden | Dokumentiere das explizit — könnte bedeutsam sein |

**Wichtig:** Nicht vorher zu viel lesen. Erst eigene Idee entwickeln,
dann vergleichen. Sonst denkst du in den Bahnen anderer.

---

## Schritt 7 — Veröffentlichung (optional aber möglich)

arXiv hat eine offene Sektion für Cellular Automata.
Jeder kann dort hochladen. Kein Peer-Review als Voraussetzung.

Ein gutes Paper braucht nicht viel — nur Präzision:

```
1. Was war die Frage?
2. Wie hast du getestet?
3. Was hast du gefunden?
4. Was bedeutet das?
```

Vier Abschnitte. Manchmal reichen vier Seiten.

---

## Das Dokumentationssystem

Struktur die funktioniert:

```
/forschung
  /beobachtungen
    001_radius2_stabilitaet.md
  /hypothesen
    001_radius_hypothese.md
  /experimente
    001_radius_vergleich/
      code.py
      rohdaten.csv
      ergebnisse.md
      /plots
  /analysen
    001_radius_analyse.md
  /literatur
    notizen_wolfram_2002.md
```

Jedes Dokument hat:
- **Datum**
- **Nummer** (fortlaufend)
- **Typ** (Beobachtung / Hypothese / Experiment / Analyse)
- **Verbindung** zu anderen Dokumenten ("basiert auf Beobachtung #001")

---

## Der komplette Loop auf einen Blick

```
1. BEOBACHTUNG    — etwas Unerwartetes passiert → sofort notieren
        ↓
2. FRAGE          — was genau willst du verstehen?
        ↓
3. HYPOTHESE      — deine Vermutung + Testplan
        ↓
4. EXPERIMENT     — automatisierter Test, Rohdaten speichern
        ↓
5. ANALYSE        — was bedeutet das? was folgt daraus?
        ↓
6. NEUE FRAGE     — zurück zu Schritt 2
        ↓
(irgendwann)
7. LITERATUR      — vergleichen was andere gemacht haben
8. VERÖFFENTLICHUNG — wenn du etwas Neues gefunden hast
```

---

## Häufige Fehler

**Zu breit anfangen** — "ich erforsche Chaos" funktioniert nicht.
Besser: "ich untersuche ob Radius-2 CAs häufiger stabile Strukturen erzeugen."

**Nicht dokumentieren** — die beste Entdeckung bringt nichts
wenn du sie in 3 Monaten nicht mehr reproduzieren kannst.

**Zu früh Literatur lesen** — dann denkst du in Bahnen anderer
bevor du eigene Intuition entwickelt hast.

**Angst vor falschen Hypothesen** — widerlegte Hypothesen sind
genauso wertvoll wie bestätigte. Beides ist ein Ergebnis.

**Auf den perfekten Moment warten** — es gibt keinen.
Eine Beobachtung und ein Notizbuch reichen zum Anfangen.

---

*"The most exciting phrase to hear in science is not 'Eureka!'
but 'That's funny...'" — Isaac Asimov*

---

*Erstellt: April 2026*
