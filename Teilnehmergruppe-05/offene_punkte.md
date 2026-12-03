# Offene Punkte – Teilnehmergruppe 05

Ergänzende Punkte aus der Arbeit an den Patient Journeys und Sequenzdiagrammen,
die über die einzelnen Journeys hinausgehen.

## 1. Anforderungen auch aus Sicht der Datennutzer erheben

**Beobachtung:**
Bisher leiten wir aus den Patient Journeys ab, welche Informationen auf welcher
Kontaktebene (Einrichtungs-, Abteilungs-, Versorgungsstellenkontakt) wie erfasst
werden. Diese Sicht reicht allein nicht aus. Ebenso wichtig ist die Frage, was die
Nutzer der Daten tatsächlich brauchen.

**Beispiel RKI:**
Das Robert Koch-Institut nutzt die Encounter-Definitionen in mehreren
Surveillance-Programmen und verweist aus seinen eigenen Implementierungsleitfäden
darauf, unter anderem bei:

- der Antibiotika-Resistenz-Surveillance
- der Notaufnahme-Surveillance

Mit den vorhandenen Strukturen gab es dort Probleme: Bestimmte Anwendungsfälle
ließen sich nicht abbilden, und die Spezifikationen mussten „verbogen“ werden,
um die Anforderungen trotzdem zu erfüllen.

**Vorschlag:**
- Die Nutzer und Nachnutzer der Spezifikationen aktiv einbinden und mit ihnen
  sprechen, zum Beispiel RKI, MII-Datenintegrationszentren und Register.
- Deren Anwendungsfälle als eigene Anforderungsquelle neben den Patient Journeys
  sammeln.
- Prüfen, welche Fragen der Datennutzer an die Kontaktebenen gestellt werden, zum
  Beispiel:
  - Auf welcher Ebene wird ein Notaufnahmekontakt gezählt?
  - Wie lässt sich ein Erregernachweis einem Kontakt, einer Station oder einer
    Fachabteilung zuordnen?
  - Welche Informationen zu Organization und Location werden dafür benötigt?

**Offene Fragen:**
- Welche Nachnutzer verweisen heute auf die ISiK- bzw. MII-Encounter-Profile?
- Welche konkreten Anwendungsfälle des RKI waren nicht abbildbar, und welche
  Umgehungslösungen wurden gewählt?
- Wie können Nachnutzer künftig früh in die Weiterentwicklung eingebunden werden,
  zum Beispiel über Kommentierungsphasen oder Workshops?
