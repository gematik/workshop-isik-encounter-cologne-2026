# Teilnehmergruppe-04

## Bearbeitete Journey bzw. Szenario

# Patient Journey – Szenarien
 
Drei zusammenhängende Szenarien rund um eine Zwillingsgeburt mit vorzeitiger Plazentalösung und Notkaiserschnitt.
 
1. [Mutter – Einleitung, Notsectio, Intensivstation](#1-mutter--einleitung-notsectio-intensivstation)
2. [Zwilling – Neuro-Journey nach Sauerstoffmangel](#2-zwilling--neuro-journey-nach-sauerstoffmangel)
3. [Vater – Zusammenbruch und Caregiver-Effekt](#3-vater--zusammenbruch-und-caregiver-effekt)
 
---
 
## 1. Mutter – Einleitung, Notsectio, Intensivstation
 
Die Patientin kommt mit Zwillingen zum geplanten Entbindungstermin ins Krankenhaus. Da sie keine Wehen hat, ordnet der Arzt eine medikamentöse Einleitung der Geburt an. Im Verlauf kommt es zu Komplikationen, die Plazenta löst sich vorzeitig, und für Mutter und Kinder besteht akute Lebensgefahr. Die Patientin wird sofort in den OP gebracht. Das Team gibt sein Bestes, und beide Kinder kommen per Notkaiserschnitt zur Welt. Danach muss die Mutter wegen eines hohen Blutverlusts weiter operiert werden. Die Blutung kann schließlich gestillt werden. Anschließend wird sie auf die Intensivstation verlegt, wo sie drei Tage lang im künstlichen Koma liegt.
 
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
 
Während des Notkaiserschnitts ist einer der Zwillinge durch die vorzeitige Plazentalösung zu wenig mit Sauerstoff versorgt. Bei der Geburt ist das Kind blau angelaufen, schlaff und reagiert kaum. Das Neonatologie-Team beginnt sofort mit der Erstversorgung und beatmet das Neugeborene. Danach wird es auf die neonatologische Intensivstation verlegt. Dort prüfen die Ärzte regelmäßig, wie das Kind auf Berührung, Licht und Schmerzreize reagiert, wie seine Muskelspannung ist und ob die typischen Neugeborenenreflexe wie Saug- und Greifreflex vorhanden sind. Dabei zeigen sich neurologische Auffälligkeiten: Das Kind reagiert verzögert, ist muskelschwach und hat einzelne Krampfanfälle. Es wird engmaschig überwacht, und weitere Untersuchungen wie EEG und Bildgebung des Gehirns werden eingeleitet, um das Ausmaß der Schädigung einzuschätzen. Während die Mutter noch im künstlichen Koma liegt, ist offen, welche langfristigen Folgen der Sauerstoffmangel für das Kind haben wird.
 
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
 
Während seine Frau im künstlichen Koma auf der Intensivstation liegt und einer der Zwillinge auf der neonatologischen Intensivstation behandelt wird, ist der Vater allein mit der Situation. Er pendelt zwischen den Stationen, bekommt nur Bruchstücke an Informationen und weiß nicht, wer für seine Fragen zuständig ist oder wo er sich melden soll. Freunde und Familie erreicht er nicht. Seit Stunden hat er weder gegessen noch geschlafen. Auf einem Krankenhausflur bricht er schließlich zusammen: Er zittert, hyperventiliert und ist nicht mehr ansprechbar. Pflegekräfte finden ihn und leisten Erste Hilfe. Weil er keinen Personalausweis bei sich hat, kann er zunächst nicht identifiziert werden, und niemand weiß, dass er zu den Patientinnen und Patienten auf den Intensivstationen gehört. Erst nach einiger Zeit wird klar, wer er ist. Der Vater steht damit für den Caregiver-Effekt: Angehörige, die nach außen funktionieren müssen, geraten selbst an ihre Belastungsgrenze und brauchen eigene Unterstützung, obwohl im Versorgungssystem niemand für sie zuständig ist.
 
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

## Beobachtungen und Arbeitsergebnisse

*[Noch zu ergänzen]*

## Zuordnungsversuche zu Kontaktebenen

*[Noch zu ergänzen]*

## Offene Fragen und Unsicherheiten

*[Noch zu ergänzen]*

## Mögliche Modellierungsimplikationen

*[Noch zu ergänzen]*
