
# Forschungsnotizen — Solyshi

> "It from Bit" — Wheeler · Unabhängig entwickelt, dann verifiziert

---

## Was sind Zelluläre Automaten? (Kurzreferenz)

Ein Zellulärer Automat (CA) ist ein Gitter aus Zellen. Jede Zelle hat einen Zustand (z.B. 0 oder 1, schwarz oder weiß). In jedem Zeitschritt entscheidet eine feste Regel — basierend auf den Nachbarzellen — was die Zelle im nächsten Schritt wird. Aus diesen simplen Regeln entsteht oft erstaunlich komplexes Verhalten.

**Wichtige Begriffe:**
- **Rule / Regel** — die Tabelle die bestimmt was eine Zelle wird
- **Generation** — ein Zeitschritt, alle Zellen updaten gleichzeitig
- **Nachbarschaft** — welche Zellen eine Zelle "sieht"
- **Radius** — wie weit die Nachbarschaft reicht (Radius 1 = 1 links, 1 rechts)
- **k-color** — wie viele Zustände eine Zelle haben kann (k=2 = binär)
- **Turing-vollständig** — das System kann theoretisch jeden Algorithmus berechnen

---

## Teil 1 — Eigene Ideen


### [CA] Erweiterter Nachbarschaftsradius
**Bereich:** Zelluläre Automaten  
**Status:** Konkret umsetzbar

Wolframs Elementary CAs schauen nur 1 Nachbar links/rechts. Radius 3 (3 links, mitte, 3 rechts) ergibt 2¹²⁸ mögliche Regeln — praktisch unerforscht.

**Einfach erklärt:** Stell dir vor eine Person in einer Reihe entscheidet ihren nächsten Schritt nicht nur anhand ihrer direkten Nachbarn, sondern anhand der drei Personen links und rechts. Je größer der Radius desto mehr Kontext — und desto komplexer die möglichen Muster.

Regelraumgröße:
- Radius 1 → 256 Rules (Wolfram Standard — gut erforscht)
- Radius 2 → 2³² Rules (~4 Milliarden — kaum erforscht)
- Radius 3 → 2¹²⁸ Rules (38-stellige Zahl — praktisch unbekannt)
- Asymmetrisch möglich: 3 links, 1 rechts — völlig anderes Verhalten

---

### [H] Hierarchische / Verschachtelte CA
**Bereich:** Zelluläre Automaten  
**Status:** Neu — kaum Vorarbeit

Zwei Ebenen parallel: Mutterzellen (Ebene 2) entwickeln sich nach eigenen Regeln. Ihr Zustand bestimmt welches Ruleset die Kinderzellen (Ebene 1) in der nächsten Generation anwenden. Regeln sind nicht mehr global-fix sondern lokal-emergent.

**Einfach erklärt:** Stell dir eine Stadt vor. Jeder Stadtteil (Mutterzelle) hat seine eigene "Stimmung" die sich über Zeit verändert. Je nach Stimmung verhalten sich die Bewohner (Kinderzellen) nach anderen Regeln. Ein ruhiger Stadtteil → ruhige Regeln. Ein chaotischer → chaotische Regeln.

Verwandte Konzepte:
- Meta-CA
- Hierarchical CA
- Coarse-graining in der Physik
- Lokale vs. globale Naturgesetze

---

### [K] k-Color CA (Mehrwertig)
**Bereich:** Zelluläre Automaten  
**Status:** Teilweise erforscht, riesiger blinder Fleck

Statt binär (0/1) mehrere Zustände: schwarz/grau/weiß (k=3) oder mehr. k=3, Radius 1 ergibt über 7 Billionen mögliche Rules.

**Einfach erklärt:** Normale CAs sind wie Figuren die nur existieren oder nicht. k-color CAs sind wie Figuren mit Gesundheitspunkten, Energie, Alter — viele Abstufungen. Das macht das System exponentiell reicher.

Regelraumgröße:
- k=2 → 256 Rules (Wolfram Standard)
- k=3 → 7,6 Billionen Rules
- k=4 → astronomisch

---

## Teil 2 — Neue CA-Ideen (Lateral gedacht)

---

### [CA-1] Topologisch Adaptive CA
**Neuheit:** Sehr hoch — nicht formalisiert  
**Schwierigkeit:** Hoch

In jeder bekannten CA ist das Gitter fix — Zellen haben immer die gleichen Nachbarn. Hier können Zellen Verbindungen zu Nachbarn erschaffen oder zerstören basierend auf ihrem eigenen Zustand. Das Gitter selbst ist lebendig.

**Einfach erklärt:** Stell dir Menschen in einem Raum vor die nur mit den Personen direkt neben ihnen reden — immer dieselben. In dieser CA: eine Person die lange aktiv ist knüpft neue Verbindungen zu weiter entfernten Personen. Eine die lange passiv ist verliert Verbindungen. Das soziale Netzwerk verändert sich aus dem Verhalten selbst heraus.

Warum interessant:
- Nachbarschaft ist nicht geometrisch vorgegeben sondern emergent
- Näher an biologischen Netzwerken (Gehirn, Immunsystem)
- Völlig unbekannt wie sich Muster verhalten wenn die Verbindungsstruktur mitwächst

---

### [CA-2] Temporale Nachbarschaft (CA mit Gedächtnis)
**Neuheit:** Hoch  
**Schwierigkeit:** Mittel — gut simulierbar

Normale CAs schauen räumlich. Hier betrachtet eine Zelle auch ihren eigenen vergangenen Zustand als Nachbarn. Aktueller Zustand + Zustand vor 2 Generationen + Zustand vor 5 Generationen. Zeit wird zur zweiten Nachbarschaftsdimension.

**Einfach erklärt:** Stell dir vor eine Person entscheidet ihren nächsten Schritt nicht nur anhand ihrer aktuellen Nachbarn, sondern auch anhand wie sie selbst vor einer Woche und vor einem Monat war. Sie hat ein Gedächtnis. Muster aus der Vergangenheit beeinflussen die Gegenwart — ähnlich wie Gewohnheit oder Lernen.

Warum interessant:
- Zellen entwickeln eine Art Identität über Zeit
- Könnte Langzeitzyklen erzeugen die normale CAs nicht können
- Verbindung zu rekurrenten neuronalen Netzen

---

### [CA-3] Entropiegesteuerte Regelwahl
**Neuheit:** Sehr hoch  
**Schwierigkeit:** Mittel-Hoch

Miss die lokale Shannon-Entropie einer Region — also wie chaotisch oder geordnet sie ist. Hohe Entropie → wende stabilisierende Regel an. Niedrige Entropie → wende chaotische Regel an. Das System reguliert sich selbst. Niemand bestimmt die Regel von außen.

**Einfach erklärt:** Shannon-Entropie ist ein Maß für Unordnung. Diese CA misst ständig ihre eigene "Unruhe" und passt ihre Regeln an um sich in einem mittleren Gleichgewicht zu halten — weder zu chaotisch noch zu statisch. Ein CA der aktiv nach interessanter Komplexität sucht.

Warum interessant:
- Verbindung zu "It from Bit" — Information als aktiver Akteur
- Mögliche Verbindung zu thermodynamischem Gleichgewicht
- Könnte selbsterhaltende Strukturen erzeugen ohne äußere Steuerung

---

### [CA-4] ★ Bidirektionale Hierarchie
**Neuheit:** Sehr hoch — kein bekanntes Äquivalent  
**Schwierigkeit:** Hoch  
**Persönliche Priorität: Hoch**

Erweiterung der Hierarchie-Idee [H]: Nicht nur top-down (Mutterzelle steuert Kinderzellen) sondern auch bottom-up. Die aggregierte Aktivität der Kinderzellen beeinflusst den Zustand der Mutterzelle zurück. Beide Ebenen beeinflussen sich gegenseitig und gleichzeitig.

**Einfach erklärt:** Stell dir eine Firma vor. Der Chef (Mutterzelle) gibt Anweisungen an die Mitarbeiter (Kinderzellen). Aber die Stimmung der Mitarbeiter — wie aktiv oder kreativ sie sind — beeinflusst wiederum den Chef. Er passt seinen Führungsstil an. Beide Ebenen sind miteinander verschränkt. Das ist wie echte Organisationen, Ökosysteme oder Gehirne tatsächlich funktionieren.

Warum interessant:
- Näher an biologischer und sozialer Realität als jede bekannte CA
- Emergenz auf mehreren Skalen gleichzeitig
- Könnte spontane Synchronisation oder Hierarchieumkehr erzeugen
- Verbindung zu Multi-Scale-Modeling in der Komplexitätswissenschaft

---

### [CA-5] ★ Konkurrierende Regelsets (Evolution von Regeln)
**Neuheit:** Sehr hoch  
**Schwierigkeit:** Mittel — gut simulierbar  
**Persönliche Priorität: Hoch**

Mehrere Regeln konkurrieren gleichzeitig um jede Zelle. Jede Regel macht eine Vorhersage was die Zelle im nächsten Schritt wird. Die Zelle wählt die Regel die in ihrer Nachbarschaft in den letzten N Generationen am häufigsten recht hatte. Regeln die gut vorhersagen breiten sich aus — schlechte sterben aus.

**Einfach erklärt:** Stell dir vor in einer Gesellschaft gibt es mehrere konkurrierende Theorien wie man leben soll. Jede Person schaut welche Theorie bei ihren Nachbarn in der Vergangenheit zu den besten Ergebnissen geführt hat — und folgt dieser. Theorien die sich bewähren verbreiten sich. Schlechte verschwinden. Die Regeln selbst evolvieren innerhalb des Systems — niemand hat sie von außen programmiert.

Warum interessant:
- Evolution als inhärentes Feature des Systems
- Regeln sind nicht mehr statisch — das System lernt
- Mögliche Verbindung zu evolutionären Algorithmen und Spieltheorie
- Könnte zu stabilen "Ökosystemen" von Regeln führen

---

### [CA-6] ★ Relativistische CA
**Neuheit:** Hoch — in dieser Form nicht formalisiert  
**Schwierigkeit:** Mittel  
**Persönliche Priorität: Hoch**

In normalen CAs kennen alle Zellen ihre Nachbarn instantan. Hier hat Information eine maximale Ausbreitungsgeschwindigkeit analog zur Lichtgeschwindigkeit. Eine Änderung in Zelle A kann Zelle B erst nach N Schritten erreichen — je nach Distanz. Diese Geschwindigkeit variiert zusätzlich durch den lokalen Zustand der Zellen dazwischen.

**Einfach erklärt:** In normalen CAs sprechen alle Personen gleichzeitig per Telepathie miteinander. In dieser CA muss Information physisch reisen — wie ein Bote der von Person zu Person läuft. Je weiter entfernt desto länger dauert es. Und wenn die Personen dazwischen besonders "dicht" sind verlangsamt sich der Bote — wie Licht das durch Glas langsamer wird. Das erzeugt lokale Informationshorizonte: Bereiche die voneinander nichts wissen weil die Information noch nicht angekommen ist.

Warum interessant:
- Direkte Analogie zur Relativitätstheorie und Lichtgeschwindigkeit
- Lokale Kausalität statt globaler Synchronisation
- Könnte spontane Strukturen erzeugen die wie Teilchen oder Wellen wirken
- Verbindung zu Wolframs Physik-Projekt

---

## Teil 3 — Mögliche Kombinationen

### [K] + [H] — k-Color + Hierarchisch
**Neuheit:** Sehr hoch — vermutlich nicht formalisiert

Mutterzellen sind selbst k-color. Ihr Farbwert bestimmt das Ruleset der Kinderzellen. Verschiedene Regionen des Gitters laufen unter komplett verschiedenen, dynamisch wechselnden Regeln.

---

### [CA] + [H] — Erweiterter Radius + Hierarchisch
**Neuheit:** Hoch

Mutterzellen mit Radius 3 bestimmen Rulesets für Kinderzellen. Der gigantische Regelraum (2¹²⁸) wird durch hierarchische Struktur navigierbar — Mutterzellen selektieren Unterregionen des Raums.

---

### [K] + [CA] — k-Color + Erweiterter Radius
**Neuheit:** Hoch — kaum erforscht

Mehrwertige Zellen mit großem Nachbarschaftsradius. Kombinierter Regelraum ist astronomisch — braucht automatische Suche nach interessanten Mustern.

---

### [CA] + [K] + [H] — Alle drei CA-Grundideen kombiniert
**Neuheit:** Extrem hoch — kein bekanntes Äquivalent

k-color, hierarchisch, erweiterter Radius. Mutterzellen (k-color, Radius 3) bestimmen Rulesets für Kinderzellen (k-color, Radius 2). Regeln, Zustände und Nachbarschaft alle gleichzeitig erweitert.

---

### [CA-4] + [CA-5] — Bidirektionale Hierarchie + Konkurrierende Regeln
**Neuheit:** Extrem hoch

Regeln evolvieren (CA-5) innerhalb eines bidirektionalen Hierarchiesystems (CA-4). Kinderzellen wählen ihre Regeln durch Evolution — und das Ergebnis beeinflusst die Mutterzelle zurück. Die Mutterzelle passt daraufhin die Selektionsbedingungen an. Ein System das seine eigenen Evolutionsbedingungen mitevolviert.

---

### [CA-6] + [CA-4] — Relativistisch + Bidirektionale Hierarchie
**Neuheit:** Extrem hoch

Informationsgeschwindigkeit variiert lokal (CA-6) und die Hierarchieebenen beeinflussen sich gegenseitig (CA-4). Durch die Informationsverzögerung erreicht bottom-up Feedback die Mutterzelle erst nach N Schritten. Verschiedene Hierarchieebenen leben in verschiedenen "Zeitzonen". Näher an Realität als alles bisher Formalisierte.

---

### [CA-3] + [CA-6] — Entropiegesteuert + Relativistisch
**Neuheit:** Sehr hoch

Das System reguliert seine eigene Entropie (CA-3) — aber die Entropiemessung ist lokal begrenzt durch die Informationsgeschwindigkeit (CA-6). Eine Region weiß nicht wie chaotisch eine weit entfernte Region ist. Lokale Selbstregulation ohne globales Bewusstsein. Näher an thermodynamischer Realität.

---

## Prioritätsliste — Wo anfangen?

| Priorität | Idee | Warum |
|---|---|---|
| 1 | CA-5 Konkurrierende Regeln | Simulierbar, klar definiert, hohe Neuheit |
| 2 | CA-6 Relativistische CA | Elegant, direkte Physikverbindung, simulierbar |
| 3 | CA-4 Bidirektionale Hierarchie | Komplex aber umsetzbar, sehr hohe Neuheit |
| 4 | K + H Kombination | Baut auf bestehenden Ideen auf |
| 5 | CA-3 Entropiegesteuert | Braucht Shannon-Entropie Grundlagen |

---
