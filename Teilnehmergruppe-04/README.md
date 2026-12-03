# Teilnehmergruppe-04
 
## Bearbeitete Journey bzw. Szenario
 
# Patient Journey – Szenarien
 
Drei verbundene Geschichten rund um **eine Zwillingsgeburt mit Notkaiserschnitt**.
 
1. [Mutter – Einleitung, Notsectio, Intensivstation](#1-mutter--einleitung-notsectio-intensivstation)
2. [Zwilling – Neuro-Journey nach Sauerstoffmangel](#2-zwilling--neuro-journey-nach-sauerstoffmangel)
3. [Vater – Zusammenbruch und Caregiver-Effekt](#3-vater--zusammenbruch-und-caregiver-effekt)
 
---
 
## 1. Mutter – Einleitung, Notsectio, Intensivstation
 
- Kommt zum geplanten Geburtstermin – **keine Wehen**
- Arzt ordnet **Einleitung mit Medikament** an
- **Plazenta löst sich vorzeitig** → Lebensgefahr für Mutter und Kinder
- **Notkaiserschnitt** – beide Kinder kommen zur Welt
- **Hoher Blutverlust** → weitere OP, Blutung wird gestillt
- **Intensivstation: 3 Tage künstliches Koma**
 
```mermaid
sequenceDiagram
    autonumber
    actor P as Patientin
    box rgba(83,74,183,0.12) Kreißsaal
        participant H as Hebamme
        participant A as Ärzteteam Geburtshilfe
    end
    box rgba(216,90,48,0.12) OP
        participant O as OP-Team und Anästhesie
    end
    participant I as Intensivstation
 
    rect rgba(29,158,117,0.12)
        Note over P,A: Phase 1 – Aufnahme und Einleitung
        P->>H: Kommt zum geplanten Entbindungstermin
        activate H
        H->>H: Aufnahme, Untersuchung, CTG
        H->>A: Befund – keine Wehen
        deactivate H
        A->>P: Aufklärung und Anordnung der medikamentösen Einleitung
        H->>P: Gabe des Medikaments, Überwachung per CTG
    end
 
    rect rgba(226,75,74,0.12)
        Note over P,O: Phase 2 – Notfall
        P-->>H: Komplikation – vorzeitige Plazentalösung
        H->>A: Alarm – akute Gefahr für Mutter und Kinder
        A->>O: Notkaiserschnitt anfordern
        activate O
        O->>P: Notfallnarkose und Notkaiserschnitt
        O-->>A: Beide Kinder geboren
        Note right of O: Zwilling mit Sauerstoffmangel – siehe Szenario 2
        opt Hoher Blutverlust
            O->>P: Folge-OP zur Blutstillung
            O-->>A: Blutung gestillt
        end
        deactivate O
    end
 
    rect rgba(55,138,221,0.12)
        Note over P,I: Phase 3 – Intensivstation
        O->>I: Verlegung der Mutter
        activate I
        I->>P: Künstliches Koma, engmaschige Überwachung
        Note over P,I: Dauer – 3 Tage
        deactivate I
    end
```
 
---
 
## 2. Zwilling – Neuro-Journey nach Sauerstoffmangel
 
- Ein Zwilling bekommt während des Notkaiserschnitts **zu wenig Sauerstoff**
- Bei der Geburt: **blau, schlaff, kaum Reaktion**
- Neonatologie: **Erstversorgung und Beatmung**, dann Neo-Intensivstation
- Regelmäßige **Reaktions- und Reflexchecks** (Berührung, Licht, Schmerz, Saug- und Greifreflex)
- Ergebnis: **verzögerte Reaktion, Muskelschwäche, Krampfanfälle**
- Weitere Untersuchungen: **EEG und Bildgebung des Gehirns**
 
> [!IMPORTANT]
> **Langzeitfolgen sind offen** – und die Mutter liegt zur selben Zeit im Koma.
 
```mermaid
sequenceDiagram
    autonumber
    actor Z as Zwilling
    participant O as OP-Team
    box rgba(83,74,183,0.12) Neonatologie
        participant N as Neonatologie-Team
        participant S as Neo-Intensivstation
    end
    participant D as Diagnostik
 
    rect rgba(226,75,74,0.12)
        Note over Z,O: Phase 1 – Geburt per Notkaiserschnitt
        Z-->>O: Sauerstoffmangel durch Plazentalösung
        O->>N: Übergabe – Kind blau, schlaff, kaum Reaktion
        activate N
        N->>Z: Erstversorgung und Beatmung
        N->>S: Verlegung auf die Neo-Intensivstation
        deactivate N
    end
 
    rect rgba(239,159,39,0.12)
        Note over Z,S: Phase 2 – Reaktions- und Reflexchecks
        activate S
        loop Regelmäßig
            S->>Z: Reaktion auf Berührung, Licht, Schmerzreiz
            S->>Z: Muskelspannung, Saug- und Greifreflex
            Z-->>S: Verzögerte Reaktion, Muskelschwäche, Krampfanfälle
        end
    end
 
    rect rgba(55,138,221,0.12)
        Note over Z,D: Phase 3 – Diagnostik und Überwachung
        S->>D: EEG und Bildgebung des Gehirns
        activate D
        D-->>S: Einschätzung des Ausmaßes der Schädigung
        deactivate D
        S->>Z: Engmaschige Überwachung und Behandlung
        deactivate S
    end
 
    Note over Z,D: Langzeitfolgen offen – die Mutter liegt parallel im künstlichen Koma
```
 
---
 
## 3. Vater – Zusammenbruch und Caregiver-Effekt
 
- Mutter im Koma, Kind auf der Neo-Intensiv – **der Vater ist allein**
- Bekommt nur **Bruchstücke an Infos** und weiß nicht, **wo er sich melden soll**
- **Erreicht niemanden**, hat seit Stunden nicht gegessen und geschlafen
- **Zusammenbruch im Krankenhausflur** – zittert, hyperventiliert, nicht ansprechbar
- Pflege leistet Erste Hilfe – **kein Ausweis**, niemand weiß, wer er ist
- Erst durch Nachfragen klar: **der Vater der Patientin**
 
> [!NOTE]
> **Caregiver-Effekt:** Angehörige funktionieren nach außen, kommen selbst an ihre Grenzen – und **niemand ist für sie zuständig**.
 
```mermaid
sequenceDiagram
    autonumber
    actor V as Vater
    box rgba(83,74,183,0.12) Krankenhaus
        participant I as Intensivstation Mutter
        participant S as Neo-Intensivstation
        participant K as Pflegekraft
    end
    participant F as Familie und Freunde
 
    rect rgba(55,138,221,0.12)
        Note over V,S: Phase 1 – Suche nach Information
        V->>I: Fragt nach dem Zustand der Mutter
        I-->>V: Nur Bruchstücke an Information
        V->>S: Fragt nach dem Kind
        S-->>V: Keine klare Ansprechperson
    end
 
    rect rgba(239,159,39,0.12)
        Note over V,F: Phase 2 – Isolation
        loop Mehrere Versuche
            V->>F: Anruf
            F-->>V: Keine Antwort
        end
        Note over V,I: Kein Essen, kein Schlaf, weiß nicht, wo er sich melden soll
    end
 
    rect rgba(226,75,74,0.12)
        Note over V,K: Phase 3 – Zusammenbruch
        Note over V,S: Nervenzusammenbruch im Krankenhausflur – zittert, hyperventiliert, nicht ansprechbar
        K->>V: Findet ihn und leistet Erste Hilfe
        K->>K: Identifikation scheitert – kein Ausweis
        par Rückfrage auf beiden Stationen
            K->>I: Wer ist dieser Mann
        and
            K->>S: Wer ist dieser Mann
        end
        I-->>K: Zuordnung – Vater der Patientin
    end
 
    Note over V,F: Caregiver-Effekt – Angehörige funktionieren nach außen, haben aber selbst keine Versorgung
```
 
---
 
## Beobachtungen und Arbeitsergebnisse
 
> [!IMPORTANT]
> **Ein Ereignis – drei Journeys.** Die Plazentalösung trifft Mutter, Kind und Vater gleichzeitig. Im System sind das aber **getrennte, unverbundene Verläufe**.
 
| # | Beobachtung | Was das heißt |
|---|---|---|
| 1 | **Neue Patienten mitten im Ablauf** | Die Zwillinge gibt es erst ab der Geburt als eigene Patienten. |
| 2 | **Vom Angehörigen zum Patienten** | Der Vater wird erst durch den Zusammenbruch sichtbar – zuerst ohne Namen. |
| 3 | **Viele Wechsel in kurzer Zeit** | Kreißsaal → OP → Intensiv in wenigen Stunden. Im Notfall wird oft erst später dokumentiert. |
| 4 | **Mehrere Abteilungen gleichzeitig** | Im OP Geburtshilfe + Anästhesie, beim Kind Geburtshilfe + Neonatologie. |
| 5 | **Angehörige hinterlassen keine Daten** | Fragen, Sorgen und Belastung des Vaters tauchen nirgends auf. |
| 6 | **Identität hängt am Ausweis** | Ohne Ausweis keine Verbindung zu Mutter und Kindern. |
 
## Zuordnungsversuche zu Kontaktebenen
 
> [!TIP]
> **Was sind Kontaktebenen?** Drei verschachtelte Stufen, wie ein Patient mit dem Krankenhaus „Kontakt“ hat (Modell aus MII und ISiK):
> - **Einrichtung** – das ganze Krankenhaus, von Aufnahme bis Entlassung
> - **Abteilung** – z. B. Geburtshilfe oder Intensivmedizin
> - **Versorgungsstelle** – eine Stelle für eine bestimmte Leistung, z. B. OP oder Radiologie
 
✅ = Zuordnung klar ❓ = offen, siehe nächster Abschnitt
 
### Mutter
 
| Schritt | Kontaktebene | |
|---|---|---|
| Gesamter Aufenthalt | Einrichtung | ✅ |
| Aufnahme, Einleitung | Abteilung **Geburtshilfe** | ✅ |
| Kreißsaal | Nur Ort – oder eigene Versorgungsstelle? | ❓ |
| Notkaiserschnitt | Versorgungsstelle **OP** | ✅ |
| Folge-OP | OP – gleicher oder neuer Kontakt? | ❓ |
| Narkose | Eigene Abteilung oder nur Leistung? | ❓ |
| Intensivstation | Abteilung **Intensivmedizin** | ✅ |
 
### Zwilling
 
| Schritt | Kontaktebene | |
|---|---|---|
| Geburt bis Entlassung | **Eigene** Einrichtung | ✅ |
| Geburt im OP | Gehört das zur Mutter oder zum Kind? | ❓ |
| Erstversorgung, Neo-Intensiv | Abteilung **Neonatologie** | ✅ |
| Reaktions- und Reflexchecks | Kein eigener Kontakt – nur Befunde | ✅ |
| EEG | Versorgungsstelle – auch wenn am Bett gemacht? | ❓ |
| Bildgebung | Versorgungsstelle **Radiologie** | ✅ |
 
### Vater
 
| Schritt | Kontaktebene | |
|---|---|---|
| Fragen auf Station, Anrufe | **Kein** Kontakt – nur Begleitperson | ✅ |
| Erste Hilfe im Flur | Schon ein Kontakt? | ❓ |
| Notfallversorgung | Einrichtung + Abteilung **Notaufnahme** | ✅ |
| Identifikation | Kein neuer Kontakt – nur Zuordnung | ✅ |
 
## Offene Fragen und Unsicherheiten
 
**Kontakte**
- **Kreißsaal:** nur ein Ort oder eine eigene Versorgungsstelle?
- **Notsectio + Folge-OP:** ein OP-Kontakt oder zwei?
- **Anästhesie:** eigene Abteilung oder nur eine Leistung?
- **Intensivstation:** zu welcher Abteilung gehört sie, wenn sie interdisziplinär ist?
 
**Neugeborene**
- **Ab wann** hat das Kind einen eigenen Kontakt – ab Geburt oder ab Aufnahme?
- Wohin mit Daten aus den **ersten Minuten**?
- Wie werden **Mutter und beide Zwillinge** miteinander verknüpft?
 
**Vater**
- Ist **Erste Hilfe im Flur** schon ein Kontakt?
- Wie wird der **unbekannte Patient** später mit seiner echten Identität zusammengeführt – und wer darf das?
- Wie wird er als **Angehöriger** erfasst, **bevor** er selbst Patient ist?
 
## Mögliche Modellierungsimplikationen
 
> [!IMPORTANT]
> **Kernaussage:** Das Modell muss Personen verbinden können – **Mutter, Kinder und Angehörige** – und auch mit **unvollständigen Daten im Notfall** umgehen.
 
| Was tun? | Warum? | Technisch (FHIR) |
|---|---|---|
| **Kontakte verschachteln** | Ablauf bleibt nachvollziehbar | `Encounter.partOf` |
| **Neugeborene sofort als eigene Patienten** | Eigene Daten ab der ersten Minute | `Patient` + Bezug zur Mutter |
| **Diagnosen und Eingriffe erfassen** | Ursache und Folgen verbinden | `Condition` (O45, P21, P91.6), `Procedure` |
| **Einleitungsmedikament dokumentieren** | Zusammenhang zur Komplikation sichtbar | `MedicationAdministration` |
| **Checks als Befunde** | Verlauf beim Kind nachvollziehbar | `Observation`, `DiagnosticReport` |
| **Unbekannte Patienten zusammenführen** | Keine Daten gehen verloren | `Patient.link` |
| **Angehörige erfassen** | Vater ist erreichbar und schnell zuzuordnen | `RelatedPerson`, `Patient.contact` |
| **Zwei Zeitstempel** | Im Notfall wird nachdokumentiert | Ereigniszeit ≠ Dokumentationszeit |
| **Gemeinsamer Auslöser** | Alle drei Journeys hängen zusammen | Referenz auf das Ereignis |
 
