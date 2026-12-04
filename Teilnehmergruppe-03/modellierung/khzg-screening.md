# KHZG-Screening: Welche Fördertatbestände hängen an der Kontaktstruktur?

Das Krankenhauszukunftsgesetz fördert nach § 19 Abs. 1 Satz 1 KHSFV elf Vorhabentypen („Fördertatbestände“, FTB). Zwei Regeln machen sie für die Kontaktstruktur relevant:

- **§ 19 Abs. 2 KHSFV:** Für FTB 2–6 und 9 sind international anerkannte technische, syntaktische und semantische Standards für die Interoperabilität innerhalb und zwischen Einrichtungen Bedingung. Dazu kommen offene Schnittstellen nach § 371 SGB V und die Übertragbarkeit in die ePA.
- **§ 5 Abs. 3h KHEntgG:** Seit 1.1.2025 gibt es einen Abschlag von **bis zu 2 % des Rechnungsbetrags** je voll- und teilstationärem Fall, wenn ein Krankenhaus nicht **sämtliche** digitalen Dienste nach **FTB 2–6** bereitstellt. Die Höhe hängt laut Gesetz auch davon ab, wie häufig die Dienste genutzt werden; die Details legen GKV-Spitzenverband und DKG fest.

**FTB 2–6 sind also die Dienste, die jedes Krankenhaus haben muss**, und genau diese fünf brauchen einen Kontaktbezug, der zwischen Systemen funktioniert. Die Lücken aus [anwendungsfaelle.md](anwendungsfaelle.md) und [encounter-zuordnung.md](encounter-zuordnung.md) (A1–A19) betreffen damit unmittelbar Dienste, an denen Geld hängt.

## Screening

✅ geht mit ISiK 6 · ⚠️ nur mit Umweg auf Client-Seite · ❌ geht nicht · **fett** = Abschlag nach § 5 Abs. 3h KHEntgG

| FTB | Gegenstand (§ 19 Abs. 1 Satz 1 KHSFV) | braucht vom Kontakt | unsere Fälle | ISiK 6 | Anforderungen |
|---|---|---|---|---|---|
| 1 | Notaufnahme: technische/IT-Ausstattung | Kontakt in der Notaufnahme mit Zeitstempeln (Ankunft, Ersteinschätzung, Arztkontakt); Übergang ambulant → stationär | Material [Notaufnahme-Ambulant](../../content/Notaufnahme-Ambulant/); Bsp 1 t3 umgeht die Aufnahme | ⚠️ Übergang ambulant → stationär nur als neuer AK; Zeitstempel im Kontakt nur `period` | A1, A2 |
| **2** | **Patientenportale** (Aufnahme- und Entlassmanagement, Austausch vor, während und nach der Behandlung) | geplanter Kontakt vor der Aufnahme; Entlassereignis; Freigabe | UC13; Bsp 3 (elektiv), Bsp 1 t7 | ⚠️ Fragebogen ohne Kontaktbezug, geplanter Kontakt nicht suchbar | A1, A2, A6, A18, A19 |
| **3** | **Pflege- und Behandlungsdokumentation**, auch per Sprache | Doku je Abteilung **und Versorgungsstelle**; Ort mit Zeitraum (Grundlage für PpUGV und PPR 2.0); Abwesenheit | Bsp 3 (Anästhesie-/OP-Doku), Bsp 1 (Isolation), Bsp 2 (abwesend) | ⚠️ nur AK; `location.period` kein Must-Support | A5, A11, A12 |
| **4** | **Klinische Entscheidungsunterstützung** | Auslöser „Aufnahme, Verlegung, neue Diagnose“; Diagnosestatus; aktueller Kontakt als CDS-Kontext | UC03 (Hygiene, TB), UC04 (AMTS, Niere) | ⚠️ nur generisches Topic `id-only`; `refuted` nicht suchbar | A2, A7 |
| **5** | **Digitales Medikationsmanagement** über den ganzen stationären Prozess | Verordnung über Verlegungen hinweg; Gabe am Ereigniskontakt; Abwesenheit; Entlassmedikation am Aufenthalt | UC05, Bsp 1 t4–t7 (Antibiose über die Verlegung), Bsp 2 t3–t5 | ⚠️ Kontaktbezug optional, Ziel nur AK; „alles zum Aufenthalt“ nur über die Aufnahmenummer | A1, A12, A13–A16 |
| **6** | **Digitale Leistungsanforderung** (Anforderung und Rückmeldung) | Auftrag am anordnenden Kontakt, Leistung am durchführenden (VK), Befund am Auftrag; Nachbefund nach Entlassung | Bsp 3 t3 (Nuklearmedizin), t4/t5 (Pathologie); Bsp 1 t3 (TB-Kultur) | ❌ **kein ServiceRequest-Profil in ISiK 6**; VK nicht abbildbar | A5, A17, neues Auftragsprofil |
| 7 | Abgestimmte Leistungsangebote mehrerer Krankenhäuser, Cloud | Kontaktbezug über Hausgrenzen; Auftrag an das Partnerhaus | Bsp 2 (Verbringung zu KH B) | ❌ außerhalb des Scopes | A10 |
| 8 | Versorgungsnachweis für Betten | freie, gesperrte und isolierte Betten je Station, in Echtzeit | Bsp 1 (Isolierzimmer), Bsp 2 (reserviertes Bett) | ✅ `Location.operationalStatus`; ⚠️ Belegung nicht nach Ort suchbar | A3, A11 |
| 9 | Telemedizin, Robotik, OP-Unterstützung | virtueller Kontakt; Telekonsil statt Verbringung | Bsp 1 (Rückruf); Bsp 2 (Teleradiologie statt Verbringung) | ⚠️ Kontaktart `virtuell` in ISiK vorhanden, Klasse nur AMB/IMP | A10 |
| 10 | IT-Sicherheit | Zugriffsschutz je Kontakt | Bsp 4 (Rechtsmedizin) | ❌ keine Sicherheitskennzeichen geregelt | A8, A19 |
| 11 | Patientenzimmer für Epidemien (Ein-/Zweibettzimmer) | Isolierzimmer als Ort; Kohortierung | Bsp 1 t3 (TB-Isolation, Ehemann) | ✅ Ort + Bettstatus | A11 |

## Was daraus folgt

1. **FTB 6 hat kein ISiK-Fundament.** Für die digitale Leistungsanforderung gibt es in ISiK 6 kein ServiceRequest-Profil, obwohl der Dienst abschlagsrelevant ist. Ohne Auftragsprofil gibt es keine abgestimmte Zuordnung von Auftrag → durchführendem Kontakt → Befund (R2/R3 in [encounter-zuordnung.md](encounter-zuordnung.md)).
2. **FTB 3 und 5 brauchen dieselbe Ortsachse wie PpUGV und PPR 2.0** (A11, A12). Pflegedoku und Medikationsmanagement arbeiten pro Station und Schicht, ISiK liefert aber nur den Abteilungskontakt ohne Ortszeitraum.
3. **FTB 2 und 4 brauchen fachliche Ereignisse** (A2). Ein Portal, das bei Entlassung informiert, und ein CDS, das bei Verlegung neu bewertet, können aus „Encounter geändert, `id-only`“ ohne Versionshistorie nicht zuverlässig ableiten, was passiert ist.
4. **Die Nutzungshäufigkeit zählt beim Abschlag mit.** Nur Dienste, die im Alltag tatsächlich Daten austauschen, zählen. Dafür muss jede Gabe, jeder Auftrag und jedes Portaldokument einem Kontakt zuordenbar sein. Ist er optional (A16), fehlt die Grundlage für den Nachweis.
5. **FTB 7 und 9 brauchen einrichtungsübergreifende Kontakte** (A10). Die Verbringung aus Beispiel 2 ist genau der Fall „Leistung im Partnerhaus“. ISiK endet an der Hausgrenze; § 19 Abs. 2 fordert aber Interoperabilität auch **zwischen** Einrichtungen.

## Prioritäten für die Workshop-Diskussion

| Priorität | Anforderung | betroffene FTB | Abschlag |
|---|---|---|---|
| 1 | A1 Klammer um den Aufenthalt (Einrichtungskontakt oder verbindliche Aufnahmenummer) | 2, 3, 5, 6 | ja |
| 2 | A2 Fachliche Ereignisse (Aufnahme, Verlegung, Abwesenheit, Entlassung) | 2, 3, 4, 5 | ja |
| 3 | A5 + Auftragsprofil: Leistungen ohne Verlegung, ServiceRequest | 3, 6 | ja |
| 4 | A11/A12 Ort und Abwesenheit mit Zeitraum | 3, 5, 8 | ja |
| 5 | A16/A18 Kontaktbezug verpflichtend bzw. schon vor der Aufnahme | 2, 5 | ja |
| 6 | A8/A19 Sichtbarkeit, Freigabe | 2, 10 | teilweise |
| 7 | A10 einrichtungsübergreifend | 7, 9 | nein |

## Quellen

- [§ 19 KHSFV – gesetze-im-internet.de](https://www.gesetze-im-internet.de/khsfv/__19.html)
- [§ 5 KHEntgG – gesetze-im-internet.de](https://www.gesetze-im-internet.de/khentgg/__5.html) (Abs. 3h)
- [BAS: Anhang Patientenportale](https://www.bundesamtsozialesicherung.de/fileadmin/redaktion/Krankenhauszukunftsfonds/20210630Anhang_2_Patientenportale_neu.pdf), [Anhang Medikationsmanagement](https://www.bundesamtsozialesicherung.de/fileadmin/redaktion/Krankenhauszukunftsfonds/20210630Anhang_5_Medikationsmanagement.pdf) (Muss-Kriterien je FTB; noch nicht im Detail ausgewertet)
