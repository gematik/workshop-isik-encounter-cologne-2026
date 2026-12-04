# Austauschszenarien: Wer braucht die Kontakte, und wofür?

Zu jedem Zeitpunkt der vier Fallbeispiele: welches System den Kontakt erzeugt oder ändert, welche anderen Systeme davon erfahren müssen, und wie das heute (meist HL7 v2 ADT) bzw. mit ISiK oder MII läuft.

**Grundregel:** ISiK regelt den Austausch **innerhalb eines Krankenhauses** zwischen dem KIS und den Subsystemen. Die MII regelt den Weg **aus der Versorgung in die Forschung** über das Datenintegrationszentrum (DIZ). Austausch **zwischen Einrichtungen** (KH A ↔ KH B, Krankenhaus ↔ Praxis) deckt keiner der beiden ab. Dafür gibt es KIM/eArztbrief, die ePA und den §-301-Datenaustausch.

## Die beteiligten Softwarestacks

| System | Rolle bei Kontakten | heute typisch | ISiK-Bezug |
|---|---|---|---|
| KIS / Patientenverwaltung (ADT) | führt Patient, Fall, Kontakte, Bett | Quelle von HL7 v2 ADT | ISiK-Server für Patient, Kontakt, Abrechnungsfall |
| Bettenmanagement / Pflegedoku | braucht aktuellen Ort, Isolationsstatus, Abwesenheit | ADT A01/A02/A03, A21/A22 | Client: `Encounter?status=in-progress&location=…` |
| RIS / PACS (Radiologie, Nuklearmedizin) | ordnet Untersuchung dem Kontakt zu | ORM/ORU, DICOM-Worklist | Client: Kontakt suchen; liefert Procedure/Befund |
| LIS (Labor, Toxikologie) | Probe → Kontakt, Station für Probenrouting | ORM/ORU | Client: Kontakt + Ort |
| OP-Planung / OP-Dokumentation | plant Termin, dokumentiert OPS | proprietär, ADT | Termin (ISiK Terminplanung), Procedure |
| Anästhesie / Prämedikation | Konsil ohne Verlegung | proprietär | Kontakt lesen; Versorgungsstellenkontakt in ISiK nicht abbildbar |
| Pathologie | Präparat → Kontakt, Befund R0/R1 | ORM/ORU | Client |
| Hygiene / Infektionsschutz | Isolation, Meldepflicht IfSG | Listen, manuell | Client: Diagnosen + Ort |
| Medikation / AMTS | Medikationsplan pro Kontakt | proprietär | ISiK Medikation, Bezug auf Kontakt |
| Tumordokumentation | Diagnose, OP, Residualstatus | Import aus KIS | Client; Meldung oBDS ans Krebsregister |
| Abrechnung / Grouper / Medizincontrolling | Fall (Account), Haupt- und Nebendiagnosen | KIS-intern, § 301 an Kassen | Abrechnungsfall (Account) mit Hauptdiagnose |
| Archiv / Dokumentenmanagement | Dokumente → Fall | HL7 v2 MDM, IHE XDS | ISiK Dokumentenaustausch |
| DIZ (MII) | Fall, Diagnosen, Prozeduren für Forschung | ETL aus KIS / § 21 | MII-KDS-Profile, pseudonymisiert |

## Beispiel 1: Atemprobleme

| t | Ereignis | HL7 v2 heute | Wer muss es wissen | Bemerkung ISiK / MII |
|---|---|---|---|---|
| t1 | ambulanter Termin Radiologie | A04 (ambulante Registrierung), ORM an das RIS | RIS/PACS (Worklist), Abrechnung (ambulant) | ISiK: nur der AK ist abbildbar; der ambulante Abrechnungsfall ist ein eigener Account |
| t2 | Röntgen, Entlassung | ORU (Befund), A03 | Hausarzt (Befund, außerhalb), Archiv | Röntgen Thorax hat keinen OPS-Code, deshalb nur SNOMED |
| t3 | Direktaufnahme Isolierstation ×2 | 2 × A01 ohne zentrale Aufnahme, oft nachträglich erfasst | Bettenmanagement (Isolierzimmer), Hygiene, Pflege, Labor (TB-Diagnostik), ggf. DEMIS-Meldung | Bei Aufnahme auf Station entsteht der Kontakt verspätet. Wer ist dann die Quelle? |
| t4 | TB ausgeschlossen, Ehemann entlassen | A08 (Diagnose), A03 (Ehemann) | Hygiene (Isolation aufheben), Bettenmanagement | Diagnose wird zu `refuted`: Das müssen Subsysteme mitbekommen, also Subscription statt Polling |
| t5 | Verlegung Normalstation, gleiche Fachabteilung | A02 (Ortswechsel) | Bettenmanagement, Pflege, Labor (Probenrouting), Speiseversorgung | Nur `location` am AK ändert sich, ein neuer Kontakt ist nicht nötig |
| t6 | Fachabteilungswechsel Kardiologie | A02 bzw. A08 mit neuer Fachabteilung | Abrechnung (Fachabteilungsverweildauer), Medikation, Pflege | Der alte AK wird beendet, ein neuer AK beginnt; im MII hängen beide per `partOf` am EK |
| t7 | Entlassung, Überweisung | A03, § 301 Entlassanzeige | Kardiologe (eArztbrief über KIM), ePA, Grouper, DIZ | ISiK: Hauptdiagnose am Account. MII: Entlassdiagnose am EK |

## Beispiel 2: Verbringung

| t | Ereignis | HL7 v2 heute | Wer muss es wissen | Bemerkung |
|---|---|---|---|---|
| t3 | Patient nach KH B, Bett bleibt | **A21 Leave of Absence** in KH A, Bett reserviert | KH A: Bettenmanagement, Pflege, Medikation (keine Gaben). KH B: Patientenaufnahme | FHIR: `status = onleave` am AK (und am EK im MII), Ort `reserved`. Das passt 1:1 zu A21/A22 |
| t3 | Aufnahme in KH B | A04 im KIS von KH B | RIS/PACS von KH B, Abrechnung (Konsil für ext. KH, Rechnung an KH A) | Eigener Patient, Kontakt und Account in KH B. Die einzige Klammer zwischen den Häusern ist die KVNR |
| t4 | CT-Befund | ORU in KH B; Bilder per Teleradiologie oder CD | Arzt in KH A (Befund, Bilder) | Austausch **zwischen** Häusern: weder ISiK noch MII; KIM, Teleradiologie, ggf. ePA |
| t5 | Rückverbringung | **A22 Return from LOA** | Bettenmanagement, Pflege | Kein neuer Kontakt in KH A |

## Beispiel 3: Brustkrebs-OP

| t | Ereignis | HL7 v2 heute | Wer muss es wissen | Bemerkung |
|---|---|---|---|---|
| t1 | elektive Aufnahme | A05 (Voranmeldung) → A01 | OP-Planung, Anästhesie, Tumordokumentation | Geplanter Kontakt mit `status = planned` und `plannedStartDate` vor der Aufnahme. Beide Profile unterstützen das |
| t2 | Anästhesieaufklärung | meist kein ADT | Anästhesie-Doku | Versorgungsstellenkontakt mit Kontaktart `konsil`: im MII ja, in ISiK nicht abbildbar |
| t3 | Radionuklidmarkierung | ORM/ORU Nuklearmedizin | Nuklearmedizin-RIS, OP (Gamma-Sonde) | Die Prozedur hängt im MII am VK, in ISiK am AK |
| t4, t6 | OP und Reoperation | OP-Doku → KIS (OPS) | Abrechnung, Tumordoku, Pathologie (Auftrag) | Wie viele OPs gab es? Das zeigt nur die Procedure-Liste, nicht der Kontakt |
| t5 | Pathologie R1 | ORU Pathologie | Tumorkonferenz, Tumordoku, OP-Planung | Kein Kontaktereignis. Gehört in die Pathologie bzw. den Onko-Datensatz, nicht in den Encounter |
| t7 | Entlassung | A03 | Krebsregister (oBDS-Meldung), Nachsorge, DIZ | — |

## Beispiel 4: Rechtsmedizin

| t | Ereignis | HL7 v2 heute | Wer muss es wissen | Bemerkung |
|---|---|---|---|---|
| t1 | Zuführung durch Polizei | A04, oft mit unbekannter Identität | LIS (Toxikologie), Rechtsmedizin-Software | Bei unbekannter Identität ist später ein Patient-Merge nötig (A40) |
| t2 | Blutentnahme | ORM an das LIS | Labor | Gutachten an die Polizei, nicht an einen Behandler |
| t3 | Entlassung | A03 | Abrechnung (Institutsabrechnung an die Behörde) | Sichtbarkeit: Soll ein Stationssystem diesen Kontakt per `Encounter?patient=` finden? Ins DIZ gehört er ohne Behandlungsauftrag und Einwilligung eher nicht |

## Was daraus für die Workshop-Diskussion folgt

1. **Subscriptions statt Polling.** Fast jeder Zeitpunkt ist ein Ereignis, auf das mehrere Subsysteme reagieren müssen. Das entspricht heute den ADT-Triggern A01, A02, A03, A08, A21 und A22. ISiK 6 bringt dafür Subscriptions mit; welche Encounter-Änderungen ein Topic auslösen, ist zu klären.
2. **Ortswechsel ist nicht gleich Abteilungswechsel.** In Beispiel 1 ändert t5 nur `location`, t6 erzeugt einen neuen AK. Bettenmanagement braucht beides, die Abrechnung nur t6.
3. **Einrichtungskontakt und Versorgungsstellenkontakt fehlen in ISiK.** Subsysteme müssen den Aufenthalt über den Account (Fallnummer) oder die Aufnahmenummer zusammensuchen. Die Konsile aus Beispiel 3 sind in ISiK nicht sichtbar.
4. **Abwesenheit ist ein Status, kein Kontakt.** `onleave` plus Ort `reserved` deckt die Verbringung ab und entspricht A21/A22.
5. **Einrichtungsübergreifendes liegt außerhalb.** Für die Verbringung bräuchte es eine Verknüpfung über Identifier zwischen Häusern, die heute keiner der beiden Standards vorsieht.
