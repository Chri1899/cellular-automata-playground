# CA Engine — Architektur & Module

> Ziel: Eine flexible Engine die jede CA-Idee abbilden kann
> ohne den Kern jedesmal neu zu schreiben.

---

## Kernphilosophie

Jedes Modul macht **genau eine Sache** und ist **austauschbar**.

- Nachbarschaft wechseln → nur Neighborhood ändern
- Regel wechseln → nur Rule ändern
- Visualisierung wechseln → nur Renderer ändern

Alles andere bleibt unberührt.

---

## Die Module

---

### 1. CellSpace
*"Der Zustand aller Zellen zu einem Zeitpunkt"*

Nicht zwingend 2D — der Name "Grid" wäre irreführend.
CellSpace ist der Container, egal welche Form.

Verantwortlichkeiten:
- Zellen speichern und lesen
- Größe und Dimensionen kennen
- Sich selbst kopieren (für den nächsten Schritt)
- Weiß nichts über Regeln oder Nachbarschaft

Mögliche Formen:
| Form | Verwendung |
|---|---|
| Liste `[0,1,1,0]` | 1D CA (Rule 110 etc.) |
| Liste von Listen | 2D CA (Game of Life etc.) |
| Graph / Netzwerk | Topologisch adaptive CA |

---

### 2. Neighborhood
*"Welche Zellen sieht eine Zelle?"*

Verantwortlichkeiten:
- Bekommt CellSpace + Index einer Zelle
- Gibt die relevanten Nachbarzellen zurück
- Kennt die Boundary-Strategie
- Weiß nichts über Regeln

Boundary-Strategien:
| Strategie | Bedeutung |
|---|---|
| Toroidal | Nach dem letzten kommt das erste — die Welt ist ein Ring |
| Fixed | Außerhalb der Grenzen ist immer 0 |
| Padded | Künstliche Zellen an den Rändern |

Austauschbar durch:
- Radius 1, 2, 3 (Wolfram)
- Asymmetrisch (3 links, 1 rechts)
- Temporal (Vergangenheit als Nachbar)
- Hierarchisch (Mutterzellen-Nachbarschaft)

---

### 3. Rule
*"Was wird aus einer Zelle?"*

Verantwortlichkeiten:
- Bekommt die Nachbarschaft einer Zelle
- Gibt den neuen Zustand zurück
- Weiß nichts über CellSpace oder Loop

Austauschbar durch:
- Wolfram-Rule (klassisch binär)
- k-color Rule (mehrere Zustände)
- Konkurrierende Rules (mehrere Rules wählen, beste gewinnt)
- Entropiegesteuerte Rule (Rule ändert sich je nach lokalem Chaos)
- Hierarchische Rule (Mutterzelle bestimmt welche Rule gilt)

---

### 4. Stepper
*"Wie wird eine Generation berechnet?"*

Verantwortlichkeiten:
- Nimmt CellSpace + Neighborhood + Rule
- Wendet Rule auf jede Zelle an
- Gibt den neuen CellSpace zurück

Update-Strategien:
| Strategie | Bedeutung |
|---|---|
| Synchron | Alle Zellen updaten gleichzeitig (Standard) |
| Asynchron | Zellen updaten nacheinander, zufällige Reihenfolge |
| Relativistisch | Information hat eine Maximalgeschwindigkeit |

Austauschbar durch:
- Synchroner Stepper (Standard)
- Asynchroner Stepper
- Relativistischer Stepper (für CA-6)
- Bidirektionaler Stepper (für CA-4, beide Ebenen gleichzeitig)

---

### 5. Simulation
*"Der Dirigent — steuert alles, berechnet selbst nichts"*

Verantwortlichkeiten:
- Hält CellSpace, Neighborhood, Rule, Stepper zusammen
- Führt N Generationen aus
- Speichert den Verlauf (History)
- Stellt Kontrolle bereit: start / stop / pause / step / reset

Die History ist wichtig — sie erlaubt dir später zu analysieren
was in welcher Generation passiert ist.

---

### 6. Analyzer
*"Beobachter — verändert nichts, misst alles"*

Verantwortlichkeiten:
- Misst lokale Entropie (wie chaotisch ist eine Region?)
- Erkennt stabile Strukturen (keine Änderung in N Generationen)
- Erkennt Periodizität (wiederholt sich nach N Generationen?)
- Misst Aktivität, Veränderungsrate, lebende Zellen
- Vergleicht zwei Generationen miteinander

Wichtig: Der Analyzer greift nie in die Simulation ein.
Er ist dein Messinstrument.

---

### 7. Renderer
*"Visualisierung — was du siehst"*

Verantwortlichkeiten:
- Bekommt CellSpace oder History
- Gibt visuelle Ausgabe
- Weiß nichts über Regeln oder Logik

Austauschbar durch:
| Renderer | Verwendung |
|---|---|
| Terminal (ASCII) | Schnell, kein Setup |
| Matplotlib Plot | Statische Bilder, Publikation |
| Interaktives Fenster | Echtzeit, Experimente |
| Export (PNG/MP4) | Dokumentation, arXiv |

---

### 8. Experiment Runner
*"Dein Forschungsassistent — automatisiert den Loop"*

Verantwortlichkeiten:
- Führt viele Simulationen mit variierenden Parametern durch
- Sammelt Ergebnisse automatisch
- Ruft Analyzer auf um Ergebnisse zu kategorisieren
- Exportiert Rohdaten (CSV, JSON)

Beispiel was er automatisch macht:
```
Teste alle 256 Rules bei Radius 1
→ speichere für jede Rule ob stabile Strukturen entstehen
→ exportiere Ergebnisse als CSV
```

---

### 9. Logger
*"Dokumentation — automatisch und reproduzierbar"*

Verantwortlichkeiten:
- Schreibt Datum, Parameter, Ergebnisse automatisch
- Speichert jede Simulation reproduzierbar
- Verlinkt Experimente mit Beobachtungen
- Exportiert als Markdown (direkt in deine Forschungsnotizen)

---

## Wie die Module zusammenspielen

```
[CellSpace] ←→ [Neighborhood] ←→ [Rule]
                     ↓
                 [Stepper]
                     ↓
              [Simulation] → [History]
                     ↓              ↓
              [Analyzer]       [Renderer]
                     ↓
          [Experiment Runner]
                     ↓
                 [Logger]
```

---

## Welche Module ändern sich für deine Ideen?

| Idee | Modul das sich ändert | Rest bleibt |
|---|---|---|
| Erweiterter Radius | Neighborhood | ✓ |
| k-color | CellSpace + Rule | ✓ |
| Temporale Nachbarschaft | Neighborhood | ✓ |
| Relativistische CA (CA-6) | Stepper | ✓ |
| Konkurrierende Rules (CA-5) | Rule | ✓ |
| Entropiegesteuert (CA-3) | Rule nutzt Analyzer | ✓ |
| Hierarchische CA (H) | CellSpace + Rule + Stepper | ✓ |
| Bidirektionale Hierarchie (CA-4) | Stepper + Rule | ✓ |
| Topologisch Adaptiv (CA-1) | CellSpace + Neighborhood | ✓ |

---

## Reihenfolge beim Bauen

Nicht alles auf einmal. Diese Reihenfolge macht Sinn:

```
1. CellSpace (1D)        — simpelste Form, nur eine Liste
2. Neighborhood          — Radius 1, toroidal
3. Rule                  — Wolfram binär
4. Stepper               — synchron
5. Simulation            — Loop + History
6. Renderer              — Terminal ASCII
→ Jetzt hast du eine funktionierende Rule-110-Engine

7. Analyzer              — Stabilität + Entropie
8. Experiment Runner     — automatisiertes Testen
9. Logger                — Dokumentation

→ Jetzt kannst du forschen

10. Alles erweitern      — k-color, Radius 2+, eigene Ideen
```

---

## Faustregeln

**Ein Modul = eine Verantwortung.** Wenn du ein Modul erklären
musst mit "und außerdem..." — dann macht es zu viel.

**Module reden über Schnittstellen.** Rule weiß nicht was CellSpace
ist — sie bekommt nur die Nachbarschaft als Liste übergeben.

**Erst zum Laufen bringen, dann erweitern.** Rule 110 fertig
und verstanden — dann erst k-color einbauen.

---

*Erstellt: April 2026*
