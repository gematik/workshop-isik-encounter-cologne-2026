# Patient Journey: Wiederkehrende Blutdruckentgleisungen bei ungeklärter Ursache

*Teilnehmergruppe 02 · Präsentation (4 Folien): [Patient-Journey-Blutdruckentgleisungen.pptx](./Patient-Journey-Blutdruckentgleisungen.pptx) · FHIR-R4-Bundle (27 Ressourcen): [Patient-Journey-Blutdruckentgleisungen.bundle.json](./Patient-Journey-Blutdruckentgleisungen.bundle.json)*

## Ausgangsszenario

Eine Patientin kommt wegen stark erhöhter Blutdruckwerte in die Notaufnahme von Krankenhaus A, bleibt nach der Anamnese einige Tage stationär zur Kontrolle und medikamentösen Einstellung und wird anschließend mit Arztbrief entlassen. Danach folgen Kontrollen beim Hausarzt; da der reguläre Facharzttermin in der Endokrinologie erst in vier Monaten verfügbar ist, sucht sie zwischenzeitlich zusätzlich einen privaten Endokrinologen als Selbstzahlerin auf. Ein Jahr später wird sie mit einer erneuten Blutdruckkrise über die Notaufnahme in Krankenhaus B stationär in der Kardiologie aufgenommen; unter Hinzuziehung von Endokrinologie und Radiologie soll nun die Ursache abgeklärt werden, da bislang nur das Symptom Bluthochdruck behandelt wurde. Aus den verschiedenen Klinik- und Praxiskontakten stapeln sich inzwischen die Arztbriefe, durch die sich der aufnehmende Arzt erst mühsam „durchwühlen“ muss, um den bisherigen Verlauf zu rekonstruieren.

## Live-FHIR-R4-Ressourcen & vorgefilterte Ansichten (ohne Login)

Alle 27 synthetischen Beispielressourcen (*Erika Bergmann*, 100 % fiktiv) sowie das vollständige Collection-Bundle liegen live auf dem öffentlichen **Firely R4 Server** unter dem Tag `_tag=isik-koeln-2026-g02` (`https://records.medvertical.com/fhir/CodeSystem/workshop|isik-koeln-2026-g02`) und sind direkt vorgefiltert in **Records** (Read-Only Public Demo) einsehbar:

- **Alle 8 Encounter (`ID 1`–`ID 8`, Fokus Encounter-Workshop):**
  https://records.medvertical.com/workspaces/records-public-demo/servers/gsrv_ePap9RUZOPMB5vfBahviwCQC/browse/Encounter?page=1&pageSize=30&_tag=isik-koeln-2026-g02
- **Gesamter Fall als 1 Collection-Bundle (alle 27 Ressourcen):**
  https://records.medvertical.com/workspaces/records-public-demo/servers/gsrv_ePap9RUZOPMB5vfBahviwCQC/browse/Bundle?page=1&pageSize=30&_tag=isik-koeln-2026-g02
- **Beide unverbundenen Diagnosen (`Condition #1` & `#2`):**
  https://records.medvertical.com/workspaces/records-public-demo/servers/gsrv_ePap9RUZOPMB5vfBahviwCQC/browse/Condition?page=1&pageSize=30&_tag=isik-koeln-2026-g02
- **Vitalzeichen (`Blutdruck` in KH A & KH B):**
  https://records.medvertical.com/workspaces/records-public-demo/servers/gsrv_ePap9RUZOPMB5vfBahviwCQC/browse/Observation?page=1&pageSize=30&_tag=isik-koeln-2026-g02
- **Patientin (`Erika Bergmann`):**
  https://records.medvertical.com/workspaces/records-public-demo/servers/gsrv_ePap9RUZOPMB5vfBahviwCQC/browse/Patient?page=1&pageSize=30&_tag=isik-koeln-2026-g02
- **Direkte Firely-R4-Abfrage (alle 28 Ressourcen):**
  https://server.fire.ly?_tag=https://records.medvertical.com/fhir/CodeSystem/workshop|isik-koeln-2026-g02&_count=50

## Diskrete Schritte: Wann wird eine Encounter-Instanz angelegt (und wann nicht)?

| # | Diskreter Schritt | Neue Instanz? | ID | `.class` | `type`-Kontaktebene | `type`-Kontaktart | Profil / Org / Loc / Ressource | Offene Stelle / Unsicherheit (`???`) |
|---|---|---|---|---|---|---|---|---|
| **S01** | Blutdruckentgleisung zu Hause | **Nein** *(Anlass)* | – | – | – | – | – | – |
| **S02** | Aufnahme **Notaufnahme KH A** | **Ja** *(2 Instanzen)* | **ID 1** + **ID 2** | `ID 1`: `AMB → IMP?` · `ID 2`: `AMB` | `ID 1`: `EK` · `ID 2`: `AK`? | `ID 2`: `ambulant` | `ID 1`: MII/Basis · `ID 2`: **ISiK 6.0.0** · Org: KH A / ZNA · Loc: ZNA | `EMER` fehlt in `ISiKEncounterClassDE`; wird `EK` sofort angelegt & rückwirkend auf `IMP` mutiert? ZNA = `AK`, `VK` oder nur `Location`? |
| **S03** | Anamnese, RR `210/115`, Erststabilisierung | **Nein** *(in ID 2)* | *(in ID 2)* | – | – | – | `Observation` BP → `ID 2` | Hängt ZNA-Diagnostik an `ID 2` oder rückwirkend an `ID 3`? |
| **S04** | **Stationäre Aufnahme Innere KH A** (mehrere Tage) | **Ja** | **ID 3** | `IMP` | `abteilungskontakt` | `normalstationaer` | **ISiK 6.0.0** · Org: Innere (`0100`) · `Account A` · `partOf → ID 1` | Startzeit von `ID 3`: Stationsübernahme oder rückwirkend ab ZNA-Eintritt? |
| **S05** | Visiten, Kontrolle & Medikamenten-Einstellung | **Nein** *(in ID 3)* | *(in ID 3)* | – | – | – | `Condition #1` (`I10.90`) + Medikation → `ID 3` | Fallbezogene Symptom-Diagnose statt langlebiger `Condition` |
| **S06** | **Entlassung KH A** mit Arztbrief #1 | **Nein** *(Statuswechsel)* | *(beendet ID 3 & ID 1)* | – | – | – | `status → finished`, `period.end` | Nach außen nur unstrukturierter Arztbrief #1 (PDF/Papier) |
| **S07** | **Hausarztkontrollen** & Überweisung Endokrinologie | **Nein** *(extern)* | – | – | – | – | Niedergelassene GKV-Praxis · Brief #2 | Außerhalb ISiK-KH-Scope; kein Encounter im KIS |
| **S08** | Terminbuchung Endokrinologie (**+4 Mon. Wartezeit**) | **Nein** *(nur `Appointment`)* | – | – | – | – | `ISiKTermin` *(falls Klinikambulanz)* | Quartalswechsel bis Termin! Darf ein `planned`-Encounter ohne gültigen Quartals-`Account` existieren? |
| **S09** | **Privater Endokrinologe (Selbstzahler / GOÄ)** dazwischen | **Nein** *(Praxis)* / **Offen** *(Privatamb.)* | – | `AMB` *(falls KH)* | *unklar* (`VK`?) | `ambulant` | `Coverage: SEL` (GOÄ) · Brief #3 | GKV-Patientin als Selbstzahlerin: Praxis ohne TI/KVNR bzw. Chefarzt-Privatambulanz-Silo; überholt Überweisung |
| **S10** | Regulärer **Facharzttermin Endokrinologie (+4 Mon.)** | **Nein** *(Praxis)* / **Ja** *(Ambulanz)* | – | `AMB` | *KIS oft nur `VK`* | `ambulant` | Eigener Quartals-`Account` · Brief #4 | Gleiche Fachleistung = 3 verschiedene Modelle je nach Träger (Praxis / MVZ out-of-scope / Hochschulambulanz) |
| **S11** | **+1 Jahr:** Erneute Krise → **Notaufnahme KH B** | **Ja** *(2 Instanzen)* | **ID 4** + **ID 5** | `ID 4`: `IMP` · `ID 5`: `AMB` | `ID 4`: `EK` · `ID 5`: `AK`? | `ID 5`: `ambulant` | `ID 4`: MII/Basis · `ID 5`: **ISiK 6.0.0** · Org: KH B · `Account B` · `Observation` `220/120` | Neuer Baum (`ID 4 ≠ ID 1`, `Account B ≠ A`, keine `EpisodeOfCare`); Arzt „wühlt“ durch Briefe #1–#4 |
| **S12** | **Stationäre Aufnahme Kardiologie KH B** | **Ja** | **ID 6** | `IMP` | `abteilungskontakt` | `normalstationaer` | **ISiK 6.0.0** · Org: Kardiologie (`0300`) · Loc: Stat. 4B · `partOf → ID 4` | Bleibt **durchgehend aktiv** über S13 & S14; trägt `Condition #2` (`I15.20`, ohne Link zu `#1`) |
| **S13** | **Konsil Endokrinologie** während Station | **Ja** *(strittig)* | **ID 7** | `AMB` *(oder `IMP`?)* | `versorgungsstellenkontakt` *(oder `AK`?)* | `konsil` | MII/Basis *(kein ISiK)* · Org: Endokrinologie (`0600`) · `partOf → ID 6 ???` | **Verantwortungs-Überschneidung** (s. u.) |
| **S14** | **CT Nebennieren Radiologie** während Station | **Ja** *(strittig)* | **ID 8** | `IMP` | `versorgungsstellenkontakt` *(oder `AK`?)* | `ub` | MII/Basis *(kein ISiK)* · Org: Radiologie (`3751`) · Loc: CT-Raum 2 · `Procedure` OPS `3-225` → `ID 8` | **Verantwortungs-Überschneidung + Suchlücke** (s. u.) |

## Verantwortungs-Überschneidung zwischen verschiedenen Abteilungen

In dieser Journey treten **drei konkrete Verantwortungs-Überschneidungen** auf, an denen das strikte 3-Ebenen-Baummodell reißt:

1. **Kardiologie (`0300`, fallführend / Bett) ↔ Endokrinologie (`0600`, Konsil `ID 7`):**
   - *Fachliche Realität:* `ID 6` (Kardiologie) behält durchgehend Bett und stationäre Gesamtverantwortung, während die Endokrinologie eigenständig die endokrinologische Ursachenabklärung und Therapieempfehlung verantwortet.
   - *3 Modellierungsoptionen – alle mit Bruchstelle:*
     - **Option A – `VK` mit `partOf → AK Kardiologie (ID 6)` *(Stand auf Firely)*:** Zeigt den veranlassenden `AK`, erzeugt aber eine **fachfremde Unterordnung** (`serviceProvider = Endokrinologie` unter `serviceProvider = Kardiologie`) – und `ISiKKontaktGesundheitseinrichtung` weist `VK` normativ ab.
     - **Option B – `VK` direkt unter `EK (ID 4)`:** Vermeidet die falsche Unterordnung, erzeugt aber einen **Ebenensprung (`VK → EK` ohne `AK`)**.
     - **Option C – Paralleler `AK Endokrinologie` unter `EK (ID 4)`:** Saubere Fachabteilungs-Zuständigkeit, aber **zeitlich überlappende `AK`s** (Verweildauer-Doppelzählung, `AMB`-in-`IMP`-Falle, Bruch mit §-301-Einzel-Hauptabteilung).
   - *Frage an das Zielbild 2027:* Braucht das Modell eine explizite Unterscheidung zwischen **fallführendem `AK`** und **mitbehandelndem/konsiliarischem `VK`** (inkl. erlaubtem abweichendem `serviceProvider`)?
2. **Kardiologie (`0300`, Auftraggeber) ↔ Radiologie (`3751`, Leistungsstelle `ID 8`):**
   - Radiologie erbringt das CT (`Procedure` OPS `3-225`) am eigenen physischen Standort (`Loc: CT-Raum 2`) während laufendem `ID 6`.
   - *Live-Befund auf Firely R4:* Hängt `Procedure` am `VK Radiologie (ID 8)`, findet die dokumentierte ISiK-2-Schritt-Suche (`Encounter?account:identifier=...&type=abteilungskontakt` → `Procedure?encounter=...`) **0 Prozeduren**.
3. **ZNA (`ID 2` / `ID 5`) ↔ aufnehmende bettenführende Fachabteilung (`ID 3` Innere / `ID 6` Kardiologie):**
   - Übergang der Akutverantwortung ohne eigenen §-301-Fachabteilungsschlüssel der ZNA: Je nach KIS entsteht ein eigener ZNA-`AK` oder die ZNA-Stunden werden rückwirkend dem stationären `AK` mit `location = ZNA` zugeschlagen.

## Systeme & Schnittstellen: ISiK (intern) vs. TI / ePA (extern)

### Krankenhaus-intern (ISiK-Scope in KH A & KH B)

| Schritt | Kommunizierende Systeme | Schnittstelle (Ist / Soll) | Modellierungs-Reibungspunkt |
|---|---|---|---|
| **S02–S04 / S11–S12** | **ZNA-Subsystem** (z. B. E.Care / PDMS) ↔ **KIS** | **ISiK Basis + Vitalparameter** (`Encounter`, `Observation`) | ZNA startet mit `AMB`, KIS macht später `IMP` + DRG-`Account` daraus (`AK` vs. `Location`). |
| **S05 / S12** | **KIS** ↔ **Medikations-/Kurvensystem** | **ISiK Medikation** (`MedicationRequest` / `-Statement`) | Verordnungen brauchen einen eindeutigen `Encounter`-Kontext statt nur einer `Account`-Fallnummer. |
| **S13** | **KIS (Kardiologie)** ↔ **Konsilsystem (Endokrinologie)** | Heute meist HL7 v2 (ORM/ORU) → Soll: **FHIR `ServiceRequest` + `Encounter`** | Unklar, ob eigener `VK`, paralleler `AK` oder kein eigener `Encounter` entsteht. |
| **S14** | **KIS** ↔ **RIS / PACS (Radiologie)** | Heute HL7 v2 / DICOM → Soll: **ISiK Prozedur / Dokumentenaustausch** | RIS hängt `Procedure` an `VK` (`ID 8`) – ISiK-`AK`-Suche findet sie nicht. |
| **S08** *(falls Ambulanz)* | **Patientenportal / Terminsystem** ↔ **KIS** | **ISiK Terminplanung** (`Appointment`, `Slot`) | Bei +4 Monaten Vorlauf existiert noch kein Quartals-`Account`. |

### Einrichtungs- & Sektor-übergreifend (außerhalb ISiK-Basis)

| Übergang | Kommunizierende Systeme | Ist | Soll |
|---|---|---|---|
| **S06 → S07** | **KIS KH A** → **Hausarzt-PVS** | Papierbrief #1 / PDF per KIM | **ePA / strukturierter eArztbrief (MIO / HDR)** + **eML** |
| **S07 → S08/S10** | **Hausarzt-PVS** → **Endokrino-PVS / Ambulanz** | Papier-Überweisung + Brief #2 | Digitale Überweisung + **ePA-Zugriff** auf Vorbefunde |
| **S09** | **Privat-Endokrinologe (GOÄ)** ↔ **Rest** | **Schnittstellen-Abriss** (Privatpraxis ohne TI/KVNR bzw. Chefarzt-Silo → Papier/PDF #3) | TI-/ePA-Anbindung auch für Privatleistungen bzw. strukturierter Upload via ePA-App |
| **S11** | **KH A + Praxen** → **KIS KH B (ZNA)** | Keine KIS-A ↔ KIS-B-Schnittstelle → Arzt „wühlt“ durch Briefe #1–#4 | **KIS B liest über TI/ePA** eine **Patient Summary / ePA-Kurzakte** (langlebige `Condition` + eML) und reicht sie intern per **ISiK** weiter |

> **Kern-Synthese:** **ISiK** löst die hausinterne System-zu-System-Kette (*KIS ↔ ZNA, Kurve, Konsil, RIS*), **TI / ePA / KIM (künftig EHDS)** löst den einrichtungsübergreifenden Austausch (*KH A ↔ PVS ↔ Privat ↔ KH B*). Beide Seiten brauchen konsistente Kontaktebenen (`EK`/`AK`/`VK`) und langlebige `Condition`s – sonst gehen Daten intern (`RIS-VK`) wie extern (*Arztbrief-Stapel*) verloren.

## Zentrale Validierungsbefunde & Modellierungsimplikationen (ISiK 6.0.0 → Zielbild 2027)

1. **Normative Beschränkung in ISiK 6.0.0 auf `abteilungskontakt`:** Bei der Live-Validierung werden `einrichtungskontakt` (`ID 1`, `ID 4`) und `versorgungsstellenkontakt` (`ID 7`, `ID 8`) gegen `ISiKKontaktGesundheitseinrichtung` als Fehler abgewiesen → empirischer Beleg für die Zielbild-2027-Diskussion nach getrennten Profilen je Kontaktebene.
2. **`EMER` fehlt in `ISiKEncounterClassDE`:** Notaufnahme-Kontakte (`ID 2`, `ID 5`) müssen auf `AMB` ausweichen (`AMB` unter `IMP`-EK).
3. **Fehlende Längsschnitt-Klammer:** Über > 12 Monate und zwei Krankenhäuser hinweg greifen weder `Account` noch `Einrichtungskontakt`; ohne `EpisodeOfCare` und mit rein fallbezogenen `Condition`-Kopien reproduziert das Modell digital das „Arztbriefe-Wühlen“.
