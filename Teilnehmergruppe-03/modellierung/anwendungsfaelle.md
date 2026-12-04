# Anwendungsfälle: Welche Kontaktstruktur brauchen die Systeme im Haus?

Die Snapshot-Bundles beschreiben den Zustand zu einem Zeitpunkt. Hier steht, **wer** diese Daten **wann** braucht und **wie** er sie über ISiK 6 bekommt: per Suche (`GET`) oder per Subscription (Benachrichtigung bei Änderung).

Alle Requests und Notifications sind aus den Snapshots erzeugt und gegen ISiK 6.0.0 validiert (0 Fehler). Die Einzelheiten pro Anwendungsfall stehen in [austausch.md](austausch.md), die JSON-Dateien in [austausch/](austausch/).

![Systemlandkarte: Wer braucht die Kontaktstruktur?](anwendungsfaelle.svg)

Abdeckung: ✅ geht mit ISiK 6 · ⚠️ geht nur mit Umweg auf Client-Seite · ❌ geht nicht

## Übersicht

| UC | Konsument | Beispiel, Zeitpunkt | Auslöser | braucht vom Kontakt | ISiK-6-Interaktion | Abdeckung |
|---|---|---|---|---|---|---|
| 01 | **Patientenverwaltung → Bettenmanagement / Stationsboard** | Bsp 1 t3, t5; Bsp 2 t3 | Aufnahme, Verlegung, Abwesenheit | wer liegt **jetzt** auf Station X, in welchem Zimmer/Bett; wer ist abwesend | `Encounter?location=…` **gibt es nicht**; Umweg: alle `in-progress` holen und nach `location.status=active` filtern; `Encounter?status=onleave` | ⚠️ |
| 02 | **PDMS (Anästhesie/OP)** | Bsp 3 t4, t6 | OP-Beginn | aktiver Kontakt, Patient, Fallnummer; ein eigener Kontakt für den OP-Aufenthalt | `Encounter?patient=…&status=in-progress&_include=Encounter:patient` | ✅ Lookup · ❌ OP-Kontakt (VK) |
| 03 | **CDS Hygiene / Infektionsschutz** | Bsp 1 t3–t4 | V. a. TB auf Station; Verdacht ausgeräumt | Diagnose + Status + Ort des Kontakts; Kontaktpersonen | Subscription `Condition`, dann `Condition?encounter=…&_include=Condition:encounter` | ✅ · ⚠️ Status `refuted` nicht suchbar · ❌ Bezug Patientin ↔ Ehemann |
| 04 | **Expertensystem AMTS / Nierendosierung** | Bsp 2 t2 | Sturz unter Medikation | aktiver Kontakt, alle Diagnosen des Aufenthalts (CKD 4, V. a. Blutung), dazu Medikation und GFR | `Encounter?patient=…&status=in-progress`, `Condition?patient=…&encounter=…` (+ ISiK Medikation/Labor) | ✅ |
| 05 | **Medikationsverabreichung (eMAR) / Pflege** | Bsp 2 t3–t5 | Verbringung, Rückkehr | Beginn und Ende der Abwesenheit: Gaben aussetzen, Bett halten | Subscription `Encounter`; Konsument erkennt `onleave` selbst | ⚠️ |
| 06 | **PROM-Plattform** | Bsp 1 (Herzinsuffizienz-PROM bei Entlassung), Bsp 3 (Brustkrebs-PROM: Baseline, nach OP, Entlassung) | Aufnahme, OP, Entlassung, geplante Aufnahme | Aufnahme **in den Aufenthalt** vs. Abteilungswechsel; Entlassung; Fachabteilung; OP-Datum; geplanter Termin | Subscription `Encounter` (+ `Procedure`); Fachabteilung nur nach dem Lesen filterbar | ⚠️ |
| 07 | **Entlassmanagement / eArztbrief** | Bsp 1 t7 | Entlassung | alle Abteilungskontakte des Aufenthalts mit Diagnosen | `Encounter?account:identifier=…\|F-2026-17300`, `Condition?encounter=ak-2,ak-4` | ⚠️ Aufenthalt nur über die Abrechnungsnummer |
| 08 | **Tumordokumentation (Expertensystem)** | Bsp 3 t7 | Entlassung / Pathologie R1 | welche OP in welchem Aufenthalt, Reoperation | `Procedure?patient=…&_include=Procedure:encounter` | ✅ · Detail „welcher OP-Kontakt“ fehlt |
| 09 | **Medizincontrolling / Grouper** | Bsp 1 t6, t7 | Abteilungswechsel, Entlassung | Verweildauer je Fachabteilung, Hauptdiagnose, ambulanter vs. stationärer Fall | `Account?patient=…`, `Encounter?account…` | ✅ |
| 10 | **LIS (Labor, Toxikologie)** | Bsp 4 t2 | Blutentnahme | aktiver Kontakt für die Auftragszuordnung; **Sichtbarkeit** des Kontakts | `Encounter?patient=…&status=in-progress` | ✅ · ❌ Zugriffsbeschränkung |
| 11 | **Alle Subsysteme: Patient-Merge** | Bsp 4 (Identität erst später bekannt) | Zusammenführung | Patient-ID ändert sich | Subscription `patient-merge` | ✅ |
| 12 | **KH A ↔ KH B** | Bsp 2 t3–t4 | Verbringung | Kontakt und Befund im anderen Haus | keine: ISiK endet an der Hausgrenze | ❌ (außerhalb des Scopes; KIM/ePA) |

## Administrative und logistische Systeme

Die meisten Konsumenten von Kontaktdaten sind keine klinischen Systeme. Sie brauchen vor allem **wo der Patient wann ist**, nicht welche Diagnose er hat. Damit hängen sie an der Ortsachse (Station → Zimmer → Bett mit Zeitraum), die ISiK 6 nur schwach abbildet.

| System | braucht | Auslöser in den Beispielen | ISiK 6 | Lücke |
|---|---|---|---|---|
| **Speisenversorgung / Küche** | aktuelles Zimmer/Bett; Aufnahme, Verlegung, Entlassung vor dem Bestellschluss; Abwesenheit; Isolation (geschlossenes Tablett); nüchtern vor OP | Bsp 1 t3/t5/t6 (Isolierzimmer, zweimal Station gewechselt); Bsp 2 t3 (Frühstück bei Rückkehr?); Bsp 3 t4/t6 (nüchtern), t7 (letzte Mahlzeit) | Ort am AK ✅; Ereignisse nur generisch; geplante OP nur über Termin/Prozedur | A2, A3, A6 |
| **Bettendisposition / Belegungsmanagement** | Belegung je Station; freie, reservierte und gesperrte Betten; geplante Aufnahmen und voraussichtliche Entlassung | Bsp 1 t3 (Isolierzimmer blockieren Nachbarbett); Bsp 2 t3 (Bett `reserved`); Bsp 3 t1 (elektiv, planbar) | `location.status` am Encounter ✅; Bettstatus `Location.operationalStatus` ✅; Planstart/-ende per Extension, aber nicht suchbar | A3, A6 |
| **Reinigung / Bettenaufbereitung** | Bett/Zimmer frei geworden, Schlussdesinfektion nötig (Infektionsverdacht) | Bsp 1 t5 (Isolierzimmer nach TB-Verdacht), t4 (Zimmer des Ehemanns), t7 | `Location.operationalStatus` K → H → U ✅; Topic `Location` ✅; Bezug „warum kontaminiert“ nur über die Diagnose | – |
| **Patiententransport / Hol- und Bringedienst** | Start- und Zielort, Zeit, Isolation, liegend/sitzend | Bsp 3 t3 (Station → Nuklearmedizin), t4/t6 (OP); Bsp 1 t5/t6 (Verlegungen); Bsp 2 t3/t5 (extern) | Verlegungen über den Ort ✅; Wege zu Untersuchungen **ohne Verlegung** unsichtbar | A5 |
| **Pflegepersonal-Untergrenzen (PpUGV) / Dienstplanung** | Belegung **je Station und Schicht** (Zählregel nach PpUGV), Zuordnung der Station zum pflegesensitiven Bereich | Bsp 1 t3 → t5 → t6: Isolierstation → Normalstation Innere → Kardiologie; die Patientin zählt in jeder Schicht dort, wo sie liegt, nicht in ihrer Fachabteilung. Bsp 2: zählt der nachts abwesende Patient mit? | Station am AK ✅, aber **ohne Zeitraum pro Ort** (`location.period` ist kein Must-Support); Station → Bereich nur über Location/Organization | **A11**, A12 |
| **Pflegepersonalbemessung (PPR 2.0)** | täglich je Patient: auf welcher Station am Stichtag, Aufnahme-/Entlasstag | alle Beispiele mit stationärem Aufenthalt | wie PpUGV | A11 |
| **Mitternachtsstatistik / Belegungstage (Controlling, § 21)** | Ort und Fachabteilung um 24:00; zählt Abwesenheit als Belegungstag? | Bsp 1 (7 Mitternächte über 3 Stationen); Bsp 2 (Verbringung über Mitternacht?) | Fachabteilung über AK-Zeiträume ✅; Station ⚠️ | A11, A12 |
| **Wahlleistung Unterkunft** | Einzel-/Zweibettzimmer je Tag | Bsp 1 Isolierzimmer = Einzelzimmer **ohne** Wahlleistung | Extension `Wahlleistung` ✅; Zimmerhistorie ⚠️ | A11 |
| **Pforte / Patientenauskunft** | „Auf welcher Station liegt Frau X?“; **Auskunftssperre** | Bsp 4 (Rechtsmedizin, polizeilich); Bsp 1 (Isolation, Besuchsregeln) | aktueller Ort ✅; Sperrkennzeichen fehlt | A8 |
| **Apotheke / Unit-Dose, Stationsversorgung** | Station je Patient, Abwesenheit, Entlassung (Bestellung stoppen) | Bsp 2 t3–t5; Bsp 1 t6 | wie Küche | A2, A12 |
| **Telefon, TV, WLAN, Rufanlage** | Bettplatz | Bsp 1 t5/t6 | Bett am AK ✅ | A2 |

**Zwei zusätzliche Anforderungen** ergeben sich nur aus diesen Systemen:

| # | Anforderung | gebraucht von | ISiK 6 heute | Vorschlag |
|---|---|---|---|---|
| A11 | **Ortshistorie mit Zeitraum**: Station/Zimmer/Bett jeweils mit Beginn und Ende | PpUGV, PPR 2.0, Mitternachtsstatistik, Wahlleistung | Slices `Station`/`Zimmer`/`Bettenstellplatz` fixieren `status = active`; weitere Orte erlaubt, `location.period` aber kein Must-Support | `location.period` Must-Support; abgeschlossene Orte bleiben mit `completed` und Zeitraum erhalten |
| A12 | **Zeitraum der Abwesenheit** | PpUGV, Controlling, Küche, Apotheke | `status = onleave` ohne Zeitraum; `statusHistory` kein Must-Support | `statusHistory` Must-Support (in R4 vorhanden), oder Abwesenheit als Ort mit Zeitraum |

## Patientenportal (UC13)

Das Portal (Fördertatbestand 2 des KHZG: digitales Aufnahme-, Behandlungs- und Entlassmanagement) ist oft ein Drittsystem, das über ISiK liest und schreibt. Für die Kontaktzuordnung ist es besonders schwierig, weil viel **vor** der Aufnahme passiert und weil der Patient seinen Aufenthalt **anders gliedert** als das KIS.

| Phase | Was im Portal passiert | Beispiel | braucht vom Kontakt | ISiK 6 | Lücke |
|---|---|---|---|---|---|
| **vor der Aufnahme** | Termin, Anamnese- und Anästhesiefragebogen, Upload von Vorbefunden und Medikationsplan | Bsp 3 vor t1: elektive OP; Anästhesiefragebogen vor t2 | einen **geplanten** Kontakt, an den Fragebogen und Dokumente gehängt werden | Fragebogen (`ISiKFormularDaten`): kein Kontaktbezug als Must-Support, Suche nach Kontakt nicht möglich. Termin ↔ Kontakt nur über `Encounter.appointment`, also erst wenn es den Kontakt gibt. Geplanter Kontakt nicht nach Plandatum suchbar | A6, **A18** |
| **während des Aufenthalts** | wo bin ich (Station, Zimmer), nächste Untersuchung, Essensbestellung, Information über Verlegung | Bsp 3 t3/t4: Nuklearmedizin, OP-Zeit; Bsp 1 t5/t6: Verlegungen; Bsp 2 t3: „abwesend“ | aktueller Ort, Termine und Leistungen ohne Verlegung | Ort am AK ✅; Untersuchungen und OP nicht als Kontakt, nur als Termin oder Prozedur | A3, A5 |
| **Entlassung** | Entlassbrief, Medikationsplan, Nachsorgetermine, PROMs | Bsp 1 t7 (Kardiologe); Bsp 3 t7 | sicheres Entlassereignis; alle Dokumente des Aufenthalts | Dokumente (`DocumentReference.context.encounter`) hängen am AK; Aufenthalt nur über Fallnummer | A1, A2 |
| **nach der Entlassung** | Nachbefunde, PROM-Follow-up | Bsp 1: TB-Kultur nach Wochen | Befund zu beendetem Kontakt sichtbar machen | Topic `DiagnosticReport` ✅ | A17 |
| **Freigabe** | Was darf der Patient wann sehen? | Bsp 1: V. a. TB, später ausgeräumt; Bsp 3 t5: Pathologie R1 vor dem Arztgespräch; Bsp 4: polizeilicher Auftrag | Freigabestatus je Dokument/Befund, Sperre je Kontakt | nicht geregelt | A8, **A19** |

**Der Patient gliedert anders.** Für Frau Musterfrau (Bsp 1) ist das alles **eine** Behandlung „wegen der Atemprobleme“: ambulantes Röntgen, Rückruf, Isolation, Innere, Kardiologie. Das KIS sieht zwei Abrechnungsfälle und drei Abteilungskontakte, MII einen ambulanten und einen stationären Einrichtungskontakt. Keiner der Standards bildet die Klammer „eine Krankheitsepisode über mehrere Aufenthalte“ ab; in FHIR wäre das `EpisodeOfCare`.

**Mehrere Häuser:** In Bsp 2 sieht der Patient im Portal von KH A nur „abwesend“. Das CT erscheint im Portal von KH B, falls es dort eines gibt. Eine gemeinsame Sicht gibt es nur über die ePA.

| # | Anforderung | warum |
|---|---|---|
| A18 | **Kontaktbezug für Daten vor der Aufnahme**: Fragebogen, Upload und Termin an einen geplanten Kontakt hängen und danach suchen können | Bei einer elektiven Aufnahme entstehen viele Daten, bevor der Kontakt `in-progress` ist. Heute hängen sie am Patienten oder am Termin, und nach der Aufnahme muss sie jemand dem richtigen AK zuordnen |
| A19 | **Freigabe für den Patienten** als Eigenschaft von Kontakt, Befund und Dokument | Portal, ePA-Befüllung und Auskunftsrecht (Art. 15 DSGVO) brauchen eine gemeinsame Regel; Freigabe nach dem Arztgespräch, Sperre bei behördlichem Auftrag |

## Was die Notifications zeigen

ISiK 6 bietet für Kontakte nur das generische Topic „Encounter geändert“, und zwar `id-only`. Der Konsument bekommt „Encounter ak-2 hat sich geändert“, aber nicht, was sich geändert hat. Aus [UC06](austausch.md#uc06-atemprobleme) (Beispiel 1, eine Subscription auf die Patientin):

| # | t | Notification | Was der Konsument selbst ableiten muss |
|---|---|---|---|
| 1 | t1 | ak-1 v1 | Aufnahme ambulant |
| 2 | t2 | ak-1 v2 | ambulanter Kontakt beendet |
| 3 | t3 | ak-2 v1 | stationäre Aufnahme. Dass es eine **Aufnahme** ist und kein Abteilungswechsel, sieht man nur daran, dass es keinen anderen laufenden AK gibt |
| 5 | t5 | ak-2 v3 | Ortswechsel in derselben Abteilung, nur durch Vergleich mit v2 erkennbar |
| 6 | t6 | ak-2 v4 | AK beendet. **Verlegung oder Entlassung?** Erkennbar nur am fehlenden Entlassungsgrund |
| 7 | t6 | ak-4 v1 | neuer AK: Abteilungswechsel, keine Aufnahme |
| 9 | t7 | ak-4 v2 | Entlassung |

**Folge für eine PROM-Plattform:** Sie will „bei Entlassung“ einen Fragebogen auslösen. Bei t6 sieht sie einen beendeten Kontakt, darf aber nicht auslösen. Um t6 von t7 zu unterscheiden, muss sie die vorige Version kennen. ISiK 6 bietet für Encounter aber nur `read` und `search`, keine Versionshistorie. Der Konsument muss also jede Version selbst zwischenspeichern.

In Beispiel 3 ([UC06b](austausch.md#uc06b-brustkrebs-op)) sieht der Encounter-Abonnent in einer Woche Aufenthalt nur zwei Ereignisse, Aufnahme und Entlassung. Anästhesie, Markierung und beide OPs sind keine Kontakte, die ISiK abbilden kann. Den Zeitpunkt nach der OP muss die PROM-Plattform über ein zweites Abo auf `Procedure` erkennen.

### Dasselbe Beispiel mit der MII-Kontaktstruktur

Mit der MII-Struktur sieht ein Encounter-Abonnent alle Schritte des Aufenthalts. Ermittelt habe ich das mit derselben Änderungslogik, angewendet auf die MII-Snapshots:

| t | ISiK 6 (nur AK) | MII 2027 (EK/AK/VK mit `partOf`) |
|---|---|---|
| t1 Aufnahme | ak-3 neu | **ek-3 neu** + ak-3 neu: Aufnahme eindeutig erkennbar |
| t2 Anästhesieaufklärung | – | vk-ana (Kontaktart `konsil`) |
| t3 Radionuklidmarkierung | – | vk-ir (`ub`) |
| t4 OP | – | vk-op1 (`operation`): Auslöser für den PROM nach der OP |
| t5 Pathologie R1 | – | – (kein Kontaktereignis, richtig so) |
| t6 Reoperation | – | vk-op2 (`operation`) |
| t7 Entlassung | ak-3 beendet | **ek-3 beendet** + ak-3 beendet: Entlassung eindeutig, ohne Blick auf den Entlassungsgrund |

Das sind 2 gegen 8 Ereignisse. In einem echten Ablauf wären es bei MII noch mehr, weil jeder VK erst `in-progress` und dann `finished` wird; die Snapshots zeigen ihn erst nach Abschluss.

**Einschränkung:** MII ist ein Datensatz für die Übermittlung ans DIZ, kein Austausch-API. Es gibt dort keine Subscriptions und keine Suchanforderungen an Systeme im Haus. Das MII-Modell zeigt nur, dass die **Struktur** mit EK und VK die Ereignisse trägt, die PROM-Plattform, PDMS und Tumordokumentation brauchen. Genau diese Struktur fehlt ISiK; siehe A1 und A5.

## Was ISiK als Kontaktstruktur für den Austausch liefern müsste

| # | Anforderung | gebraucht von | ISiK 6 heute | Vorschlag |
|---|---|---|---|---|
| A1 | **Klammer um den Aufenthalt**: alle Kontakte eines stationären Aufenthalts, unabhängig vom Abrechnungsfall | UC06, UC07, UC09 | nur über `account` (Abrechnungsnummer). Ein Account ist aber nicht dasselbe wie ein Aufenthalt (vorstationär + stationär = ein Account; ambulanter Termin = eigener Account) | Einrichtungskontakt zulassen (wie MII) **oder** die Aufnahmenummer als Pflicht-Identifier mit Suchparameter |
| A2 | **Fachliche Ereignisse statt „Ressource geändert“**: Aufnahme, Ortswechsel, Abteilungswechsel, Abwesenheit, Rückkehr, Entlassung, Storno | UC01, UC05, UC06 | nur Topic `Resource/Encounter`, `id-only`, ohne Versionshistorie | eigene Topics nach dem Vorbild der ADT-Trigger (A01, A02, A03, A21, A22, A11), oder mindestens `_history`/`vread` für Encounter |
| A3 | **Ort als Suchkriterium** | UC01 | kein Suchparameter `location` | `location` + Ortsstatus aufnehmen; ggf. `Location.operationalStatus` für die Bettenbelegung |
| A4 | **Fachabteilung als Suchkriterium** | UC06, UC01 | kein Suchparameter `service-type` | `service-type` aufnehmen |
| A5 | **Leistungen ohne Verlegung sichtbar machen** (Konsil, Untersuchung, OP) | UC02, UC06b, UC08 | Versorgungsstellenkontakt nicht abbildbar | VK mit `partOf` → AK zulassen (wie MII), oder bewusst über Procedure/Appointment lösen und so dokumentieren |
| A6 | **Geplante Kontakte** auffindbar (Baseline-PROM, OP-Planung) | UC06b, UC02 | `status = planned` + Extension `plannedStartDate` erlaubt, aber nach dem Plandatum kann man nicht suchen | Suchparameter auf `plannedStartDate`, bzw. Termin ↔ Kontakt verknüpfen |
| A7 | **Diagnosestatus suchbar** (Verdacht, ausgeräumt) | UC03 | kein `verification-status` | Suchparameter ergänzen |
| A8 | **Sichtbarkeit / Zugriffsschutz** einzelner Kontakte | UC10 | nicht geregelt | `meta.security`-Kennzeichen + Erwartung an Server/Client |
| A9 | **Patient-Merge** | UC11 | ✅ Topic `patient-merge` | – |
| A10 | **Verbindung zwischen Einrichtungen** | UC12 | außerhalb des Scopes | einrichtungsübergreifende Kontakt-ID über KIM/ePA; nicht Aufgabe von ISiK |
| A11 | **Ortshistorie mit Zeitraum** | PpUGV, PPR 2.0, Mitternachtsstatistik, Wahlleistung | `location.period` kein Must-Support | siehe Abschnitt „Administrative und logistische Systeme“ |
| A12 | **Zeitraum der Abwesenheit** | PpUGV, Controlling, Küche, Apotheke | `onleave` ohne Zeitraum | `statusHistory` Must-Support |
| A13–A17 | Kontaktzuordnung von Aufträgen, Befunden und Medikation | CDS, eMAR, Entlassmanagement | siehe [encounter-zuordnung.md](encounter-zuordnung.md) | – |
| A18 | **Kontaktbezug vor der Aufnahme** | Patientenportal, OP-Planung, PROM-Baseline | Fragebogen ohne Kontaktbezug; Termin ↔ Kontakt erst nach Anlage | geplanter Kontakt als Bezugsziel, Suchparameter für Fragebogen → Kontakt |
| A19 | **Freigabe für den Patienten** | Patientenportal, ePA | nicht geregelt | Freigabekennzeichen an Kontakt, Befund, Dokument |

## Erzeugen

```bash
python3 generate.py && python3 austausch.py
```

`austausch.py` liest die ISiK-Snapshots und führt die Suchen gegen den Zustand zum Zeitpunkt t aus. Bei Abos leitet es aus den Versionsänderungen die Notifications ab. Nicht unterstützte Suchparameter werden als solche gemeldet und nicht ausgeführt.
