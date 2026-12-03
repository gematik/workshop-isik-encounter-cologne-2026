# Patient Journey: Wiederkehrende Blutdruckentgleisungen bei ungeklärter Ursache

*Teilnehmergruppe 02 · Präsentation (3 Folien): [Patient-Journey-Blutdruckentgleisungen.pptx](./Patient-Journey-Blutdruckentgleisungen.pptx) · FHIR-R4-Bundle (27 Ressourcen): [Patient-Journey-Blutdruckentgleisungen.bundle.json](./Patient-Journey-Blutdruckentgleisungen.bundle.json)*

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

## Kontaktebenen & Encounter-Instanzen (FHIR R4 / ISiK 6.0.0)

| ID | Schritt / Station | Kontaktebene | `.class` | Profil | `partOf` → | Offene Frage / Bruchstelle |
|---|---|---|---|---|---|---|
| **ID 1** | KH A · Gesamtaufenthalt | Einrichtungskontakt (EK) | `IMP` | MII / Basis-R4 *(kein ISiK)* | – *(Account A)* | Retrospektiver Wechsel `AMB → IMP` |
| **ID 2** | KH A · Notaufnahme (ZNA) | Abteilungskontakt (AK) | `AMB` | **ISiK 6.0.0** | `ID 1 (EK)` | `EMER` in `ISiKEncounterClassDE` nicht erlaubt; ZNA ohne §-301-Key (`AK` vs. `Location`) |
| **ID 3** | KH A · Station Innere | Abteilungskontakt (AK) | `IMP` | **ISiK 6.0.0** | `ID 1 (EK)` | Normalstationär (`0100`); trägt `Condition #1` |
| – | Hausarzt / Privat-Endokrino / +4 Mon. | *(keine ISiK/MII-Ebene)* | – | – | – | Außerhalb KH-Scope, GOÄ ohne TI/KVNR, Quartalswechsel bei 4-Monats-Termin |
| **ID 4** | KH B · Gesamtaufenthalt (+1 J.) | Einrichtungskontakt (EK) | `IMP` | MII / Basis-R4 *(kein ISiK)* | – *(Account B)* | Getrennt von `ID 1` & `Account A`; keine `EpisodeOfCare` |
| **ID 5** | KH B · Notaufnahme (ZNA) | Abteilungskontakt (AK) | `AMB` | **ISiK 6.0.0** | `ID 4 (EK)` | Wie `ID 2` (`AMB` statt `EMER`) |
| **ID 6** | KH B · Station Kardiologie | Abteilungskontakt (AK) | `IMP` | **ISiK 6.0.0** | `ID 4 (EK)` | Läuft durchgehend (`0300`); trägt `Condition #2` (ohne Link zu `#1`) |
| **ID 7** | KH B · Konsil Endokrinologie | Versorgungsstellenkontakt (VK) | `AMB` | MII / Basis-R4 *(kein ISiK)* | `ID 6 (AK)` | Überlappendes `AMB` in `IMP`, fachfremdes `partOf` (`0600` unter `0300`), VK vs. AK? |
| **ID 8** | KH B · Radiologie (CT) | Versorgungsstellenkontakt (VK) | `IMP` | MII / Basis-R4 *(kein ISiK)* | `ID 6 (AK)` | `Procedure` am `VK` fehlt in ISiK-Standardsuche (`type=abteilungskontakt`) |

## Strukturelle Abweichungen & offene Modellierungsfragen

1. **Normative Beschränkung in ISiK 6.0.0 auf `abteilungskontakt`:** Bei der Live-Validierung werden `einrichtungskontakt` (`ID 1`, `ID 4`) und `versorgungsstellenkontakt` (`ID 7`, `ID 8`) gegen `ISiKKontaktGesundheitseinrichtung` als Fehler abgewiesen → klarer Beleg für die Zielbild-2027-Diskussion nach getrennten Profilen je Kontaktebene.
2. **Übergang ZNA → mehrtägig stationär (`.class` & Ort vs. Abteilung):** `EMER` ist in `ISiKEncounterClassDE` ausgeschlossen (`AMB` erforderlich); ZNA ohne §-301-Schlüssel erzeugt Unklarheit zwischen eigenem `AK` und bloßer `Location` am stationären `AK`.
3. **Wartezeit (4 Monate) & Selbstzahler-Zwischenkontakt:** Quartalswechsel zwischen Terminbuchung und Facharzttermin (`planned`-Encounter ohne gültigen Quartals-`Account`?); Wechsel GKV ↔ Selbstzahler/GOÄ bricht Abrechnungs-, TI-/KVNR- und Medikationskontinuität.
4. **Paralleles Konsil & Radiologie + fehlende Längsschnitt-Klammer:** Überlappende `VK`s unter aktivem `AK Kardiologie` führen zu fachfremdem `partOf` und zur `Procedure`-Suchlücke; über > 12 Monate und zwei Häuser hinweg reproduzieren fehlende `EpisodeOfCare` und fallbezogene `Condition`-Kopien digital exakt das „Arztbriefe-Wühlen“.
