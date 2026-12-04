# Praxisbeispiel: Softwarelandschaft eines Brustzentrums

Beispiel 3 (Brustkrebs-OP) zeigt nur den stationären Aufenthalt. In einem Brustzentrum ist das der **kürzeste** Teil der Behandlung. Davor und danach liegen viele ambulante Kontakte, Konferenzen ohne Patientin und externe Leistungen, verteilt auf rund 15 Systeme. Die Systemliste stammt aus einem realen Brustzentrum. Sie ist bewusst ohne Produkt- und Herstellernamen, nur nach Rollen, und unvollständig; mit „?“ markierte Angaben sind unsicher.

![Brustzentrum: Systeme entlang des Behandlungspfads](brustzentrum-softwarestack.svg)

## Die Systeme

| System | Aufgabe | erzeugt Kontakte? | braucht vom Kontakt | FTB | ISiK-Baustein | Lücke |
|---|---|---|---|---|---|---|
| **KIS / Patientenverwaltung** | Fälle, Aufnahme/Verlegung/Entlassung, Abrechnung | **ja, führend** | – | – | ISiK-Server (Encounter, Account) | A1, A2 |
| **Archiv- und Viewer-System** | Archiv, Datenabruf Radiologie und Pathologie | nein | Fall/Kontakt je Dokument | 3 | Dokumentenaustausch (`DocumentReference.context.encounter` 0..1) | ein Dokument, ein Kontakt |
| ePA-Anbindung (Middleware) | Dokumente in die ePA | nein | Fall, Freigabe | § 19 Abs. 2 | – (TI) | A19 |
| **Aufrufleitsystem** | Anmeldung, Lotsen durch die Räume, Aufruf | **ja, faktisch** (Ankunft, Raum, Zeit) | geplanter Termin, Patientin | 2 | Termin; Kontakt nur AK | **A5, A11** |
| **PROM-Plattform** | PROMs, teilweise Doku | nein | Aufnahme, OP, Entlassung, Nachsorgetermine | 2 | Subscription `Encounter`, Fragebogen | A2, A6, A18 |
| **Tumorkonferenz-System** | Tumorkonferenz | ja? (Konferenz **ohne** Patientin) | Diagnose, Befunde, Fall | 4 | – | kein Kontakttyp für Fallbesprechung |
| **Tumordokumentationssystem** | Tumordokumentation, Meldung ans Krebsregister (oBDS) | nein | Diagnose, OP, Histologie, R-Status über **alle** Kontakte | 3 | Condition, Procedure | A1 (Episode statt Aufenthalt) |
| **QS-Dokumentationssoftware** | QS-Dokumentation Mammachirurgie | nein | Aufnahme-/Entlassdatum, OPS, Histologie, prätherapeutische Biopsie | – | Account, Procedure | A1: Biopsie liegt **vor** dem stationären Fall |
| Radiologie (eigenes RIS/PACS) | Mammographie, Sonographie, MRT, Markierung | ja (ambulante Termine) | Auftrag, Kontakt | 6 | **kein ServiceRequest-Profil** | A5, A17 |
| Pathologie (eigenes System) | Stanzbiopsie, OP-Präparat, R1 | nein | Auftrag, Präparat ↔ OP | 6 | DiagnosticReport | A17 |
| Laborinformationssystem | Laborwerte | nein | aktiver Kontakt | 6 | Laborbefund | – |
| Scan-Software Pflege | Papier → Archiv | nein | Fall/Kontakt beim Scannen | 3 | DocumentReference | Zuordnung beim Scannen |
| **Zytostatika-System** | Zytostatika: Anforderung, Herstellung, Applikation | nein | Kontakt je **Zyklus** (ambulant/teilstationär) | 5 | Medikation (Verordnung, Gabe) | A13, Serie von Kontakten |
| **Medikationssystem (Closed Loop / AMTS)** | übrige Medikation, AMTS | nein | aktiver Kontakt, Verlegung, Entlassung | 5 | Medikation | A13–A16 |
| **PDMS** | PDMS für ITS und OP (Anästhesie) | ja? (OP-Aufenthalt) | Kontakt, OP als Leistung | 3 | – | **A5** (OP = Versorgungsstellenkontakt) |
| Notaufnahme-System | Notaufnahme | ja | – | 1 | – | A1 (Übergang ZNA → stationär) |
| Portal des Testherstellers (extern) | Auftrag Genexpressionstest | nein | **keine Kopplung** | – | – | Medienbruch, A10 |

## Der Behandlungspfad mit den Systemen

| Schritt | Kontakt (MII-Logik) | führendes System | weitere Systeme | Bezug zu Beispiel 3 |
|---|---|---|---|---|
| Abklärung: Mammographie, Sono, **Stanzbiopsie** | mehrere ambulante EK/AK, je Raum ein VK | KIS, Radiologie, Aufrufleitsystem | Pathologie, Archiv | vor t1 |
| **prätherapeutische Tumorkonferenz** | Fallbesprechung **ohne Patientin** | Tumorkonferenz-System | Archiv (Befunde) | vor t1 |
| Aufklärung, Prämedikation, Markierung | prästationär oder stationär (t2, t3) | KIS, Aufrufleitsystem | PDMS?, Radiologie | t2, t3 |
| PROM Baseline | – | PROM-Plattform | KIS (Aufnahmeereignis) | vor t1 |
| stationäre Aufnahme, OP, Reoperation | EK + AK Gynäkologie + VK OP | KIS, PDMS | Medikationssystem, Pathologie, Labor | t1–t6 |
| QS-Dokumentation | – | QS-Software | KIS (OPS, Daten) | nach t4/t6 |
| Entlassung | EK/AK beendet | KIS | ePA, PROM-Plattform, Medikationssystem | t7 |
| **postoperative Tumorkonferenz** | Fallbesprechung | Tumorkonferenz-System | Pathologie (R-Status) | nach t5 |
| Genexpressionstest | externer Auftrag | Portal des Testherstellers | Pathologie (Präparat) | nach t7 |
| adjuvante Chemotherapie | **Serie** ambulanter/teilstationärer Kontakte | Zytostatika-System, KIS | Aufrufleitsystem, Labor | nach t7 |
| Strahlentherapie | Serie (Fraktionen) | Strahlentherapie-System | – | nach t7 |
| Nachsorge, PROM-Follow-up | Jahre, ambulant | PROM-Plattform, Tumordoku | Krebsregister | nach t7 |

## Was das Brustzentrum zeigt

1. **Der stationäre Aufenthalt ist eine Episode unter vielen.** Für Tumordoku, QS, Tumorkonferenz und PROMs ist die Klammer nicht der Aufenthalt, sondern die **Behandlung des Mammakarzinoms** über Monate. Die QS braucht z. B. die Stanzbiopsie, die vor dem stationären Fall ambulant stattfand. Weder Account noch Einrichtungskontakt decken das ab; in FHIR wäre es `EpisodeOfCare` (siehe A1 und Patientensicht in [anwendungsfaelle.md](anwendungsfaelle.md)).
2. **Das Aufrufleitsystem kennt die Versorgungsstellenkontakte.** Es weiß, wann die Patientin angekommen ist, in welchem Raum sie wann war und wann sie aufgerufen wurde. Das ist genau die Ebene, die ISiK nicht abbildet (A5) und für die der Ort keinen Zeitraum hat (A11). Hier liegt die Information schon vor, kann aber nicht standardisiert weitergegeben werden.
3. **Das PDMS erzeugt den OP-Kontakt.** In MII wäre das `vk-op1`/`vk-op2` aus Beispiel 3. In ISiK gibt es dafür kein Ziel; Narkose und OP-Daten hängen am Abteilungskontakt.
4. **Zwei Medikationssysteme.** Das Zytostatika-System arbeitet in Zyklen über viele Kontakte, das allgemeine Medikationssystem im stationären Kontakt. Die Zuordnungsfragen aus [encounter-zuordnung.md](encounter-zuordnung.md) (A13–A16) stellen sich doppelt, und beide Systeme müssen dieselbe Kontaktstruktur verwenden.
5. **Tumorkonferenzen sind Ereignisse ohne Patientin.** Sie erzeugen Empfehlungen und brauchen den Bezug zur Diagnose und zum Fall, sind aber kein Kontakt im Sinne von Encounter. Ein Kontakttyp oder eine eigene Ressource dafür fehlt in ISiK.
6. **Externe Portale umgehen alles.** Der Auftrag für den Genexpressionstest entsteht im Portal des Testherstellers, der Befund kommt als PDF zurück und wird gescannt oder hochgeladen. Kontaktbezug entsteht erst beim manuellen Ablegen.
7. **Fast jedes System ist ein Konsument des KIS.** Das ist die Situation, für die ISiK gedacht ist: ein führendes KIS, viele Subsysteme. Heute laufen diese Kopplungen vermutlich über HL7-v2-ADT; jedes System pflegt seine eigene Abbildung von Fall und Bewegung.
