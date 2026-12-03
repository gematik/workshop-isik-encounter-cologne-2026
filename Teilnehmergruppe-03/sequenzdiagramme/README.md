# Teilnehmergruppe 03 – Sequenzdiagramme zu den Patient Journeys

Die vier Fallbeispiele aus [../Patient_Journey.md](../Patient_Journey.md) als PlantUML-Sequenzdiagramme.

**Lesart:** Jeder Aktivierungsbalken auf einer Lebenslinie ist ein Kontakt (Encounter), der dort läuft.
Blau steht für den Einrichtungskontakt (EK), grün für den Abteilungskontakt (AK) und orange für einen Versorgungsstellenkontakt (VK) bzw. einen Kandidaten dafür.
Gelbe Notizen sind offene Fragen, graue Notizen sind Annahmen, die nicht im Fallbeispiel stehen.
Die Zuordnungen sind vorläufig und sollen diskutiert werden.

Quellen: `*.puml` (gemeinsamer Stil in `_stil.iuml`). Neu rendern mit `plantuml -tsvg beispiel-*.puml`.

## Beispiel 1: Atemprobleme – TB-Verdacht, Isolation, Pneumonie, Herzinsuffizienz

![Beispiel 1](beispiel-1-atemprobleme.svg)

## Beispiel 2: Verbringung

![Beispiel 2](beispiel-2-verbringung.svg)

## Beispiel 3: Brustkrebs-OP mit Reoperation

![Beispiel 3](beispiel-3-brustkrebs-reoperation.svg)

## Beispiel 4: Rechtsmedizin

![Beispiel 4](beispiel-4-rechtsmedizin.svg)
