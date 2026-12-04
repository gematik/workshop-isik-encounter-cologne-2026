# Kontaktzuordnung von Aufträgen, Befunden und Medikation

Wer ServiceRequest, DiagnosticReport oder Medikationsressourcen einem Kontakt zuordnet, muss zwei Fragen beantworten:

1. **Welcher Kontakt** ist gemeint: der, in dem etwas angeordnet wurde, oder der, in dem es geschah?
2. **Was passiert**, wenn die Ressource den Kontakt überdauert (Verlegung, Entlassung)?

## Was die Profile vorgeben

| Ressource | Element | ISiK 6.0.0 | MII KDS 2027.0.0-ballot | ISiK-Suche |
|---|---|---|---|---|
| ServiceRequest (Auftrag) | `encounter` | **kein ISiK-Profil** | Laboranforderung: 0..1 MS „Fall oder Kontakt“ | – |
| DiagnosticReport (Laborbefund) | `encounter` | 0..1 MS; wenn vorhanden, `reference` 1..1 | 0..1 MS „Fall oder Kontakt“ | – |
| Observation (Laborwert) | `encounter` | 0..1 MS | 0..1 MS | `encounter` |
| MedicationRequest (Verordnung) | `encounter` | 0..1 MS; `reference` 1..1 auf **ISiKKontaktGesundheitseinrichtung** | 0..1 MS „Fall oder Kontakt“ | `encounter`, `encounter.identifier`, `_include` |
| MedicationAdministration (Gabe) | **`context`** | wie oben | 0..1 MS | `context`, `context.identifier`, `_include` |
| MedicationStatement (Medikationsinformation) | **`context`** | wie oben | 0..1 MS | `context`, `context.identifier`, `_include` |
| List (Medikationsliste) | `encounter` | wie oben | 0..1 MS | `encounter`, `encounter.identifier`, `_include` |
| Medication (Arzneimittel) | – | kein Kontaktbezug (Produkt) | – | – |
| Condition, Procedure (zum Vergleich) | `encounter` | Condition: Pflicht, sobald codiert (`isik-con1`) | 0..1 | `encounter` |

**Folgen daraus:**
- In ISiK ist der Kontaktbezug fast überall **optional**. Wenn er da ist, zeigt er auf einen **Abteilungskontakt**, denn nur den kann ISiK abbilden. Einen Kontakt für den ganzen Aufenthalt („Fall“) gibt es als Ziel nicht.
- In MII darf der Bezug auf den **Einrichtungskontakt** („Fall“) oder einen Abteilungs-/Versorgungsstellenkontakt zeigen. Welche Ebene gemeint ist, sagt das Profil nicht.
- In R4 heißt das Element bei Gabe und Medikationsinformation `context`, sonst `encounter`. Clients brauchen also je Ressource einen anderen Suchparameter. In R5 heißt es überall `encounter`.
- Eine Medikationsressource kann es in ISiK ohne Kontaktbezug geben (z. B. eine Gabe ohne Bezug). Anders als bei Condition gibt es keine Regel, die den Bezug erzwingt.

## Wie viele Kontakte darf eine Ressource referenzieren?

Ausgelesen aus `hl7.fhir.r4.core#4.0.1`, allen Elementen mit Ziel Encounter:

- **Höchstens ein Kontakt (0..1)** gilt für 33 Elemente, darunter Condition, Procedure, Observation, DiagnosticReport, ServiceRequest, MedicationRequest/-Administration/-Statement/-Dispense, List, Composition, QuestionnaireResponse, CarePlan, Task, ImagingStudy und `Encounter.partOf`.
- **Mehrere (0..\*)** erlauben nur `DocumentReference.context.encounter`, `Claim.item.encounter` und `ExplanationOfBenefit.item.encounter`.
- **ISiK 6 schränkt `DocumentReference.context.encounter` auf 0..1 ein.** Damit kann in ISiK **keine einzige klinische Ressource** auf mehr als einen Kontakt zeigen; ein Entlassbrief über Innere und Kardiologie muss sich für einen AK entscheiden.

**Mehrfachbezug geht nur andersherum**, vom Encounter aus (0..\*):

| Element | Ziel | ISiK 6 | MII 2027 | Nutzen |
|---|---|---|---|---|
| `Encounter.diagnosis` | Condition, Procedure | erlaubt, nicht MS | MS | eine Diagnose an mehreren Kontakten (in unseren Bundles: Herzinsuffizienz an ak-2, ak-4 und ek-2) |
| `Encounter.basedOn` | ServiceRequest | nicht profiliert | nicht profiliert | **durchführender** Kontakt verweist auf den Auftrag des **anordnenden** Kontakts (R2/R3) |
| `Encounter.account` | Account | MS | MS | mehrere Kontakte, ein Abrechnungsfall |
| `Encounter.appointment` | Appointment | MS | – | Termin ↔ Kontakt (Portal, A18) |
| `Encounter.episodeOfCare` | EpisodeOfCare | nicht profiliert | nicht profiliert | Behandlungsepisode über mehrere Aufenthalte (Patientensicht, Bsp 1) |

**Folgen:**
- Für **Diagnosen und Prozeduren** ist die Lösung schon da: Die Ressource zeigt auf **einen** Kontakt (den der Erfassung), und jeder weitere Kontakt listet sie in `Encounter.diagnosis`. In ISiK ist `diagnosis` allerdings kein Must-Support.
- Für **Aufträge** gibt es mit `Encounter.basedOn` einen Weg „Auftrag in AK Innere, durchgeführt in VK Nuklearmedizin“. Weder ISiK noch MII profilieren ihn.
- Für **Medikation** gibt es keinen Rückweg vom Encounter. Eine Verordnung, die über eine Verlegung läuft (Bsp 1 t4–t7), kann nur auf **einen** Kontakt zeigen. Deshalb braucht es dort einen Kontakt für den ganzen Aufenthalt (A13) oder eine Regel für die Verlegung (A14).

### R4 → R5 → R6

Ausgelesen aus `hl7.fhir.r4.core#4.0.1`, `hl7.fhir.r5.core#5.0.0` und `hl7.fhir.r6.core#6.0.0-ballot5`:

| Thema | R4 | R5 | R6 (Ballot 5) |
|---|---|---|---|
| Kontaktbezug der klinischen Ressourcen | 0..1 | 0..1 (42 Elemente) | 0..1 (36 Elemente) |
| Name bei Gabe/Abgabe/Medikationsinformation | `context` (Encounter \| EpisodeOfCare) | **`encounter`** | `encounter` |
| mehrere Kontakte | DocumentReference, Claim.item, EoB.item | + `Claim.encounter`, `ClaimResponse.encounter`, `ExplanationOfBenefit.encounter` | + **`Account.covers`** (Account → Encounter/EpisodeOfCare) |
| `Encounter.basedOn` | ServiceRequest | + **MedicationRequest**, CarePlan, DeviceRequest | + RequestOrchestration, NutritionOrder, VisionPrescription |
| `Encounter.diagnosis.condition` | 0..1 je Eintrag (Condition \| Procedure) | 0..\* CodeableReference(Condition) | ebenso |
| Abwesenheit | `status = onleave` | **kein `onleave` mehr**: `subjectStatus = on-leave` (Beispiel-Binding), Status bleibt `in-progress` | ebenso |
| Ende | `finished` | **`discharged`** (Patient weg, Doku offen) vs. `completed` | ebenso |
| Status- und Ortsverlauf | `statusHistory`, `classHistory`, `location.period` | eigene Ressource **`EncounterHistory`**; `location.period` bleibt | `EncounterHistory` nicht mehr im Kernpaket (die Encounter-Definition verweist aber noch darauf); neu **`businessStatus`** 0..\* mit `effectiveDate` |

**Was das für unsere Fragen heißt:**
- **Mehrfachbezug** bleibt in allen Versionen auf Dokumente und Abrechnung beschränkt. Das Grundmuster „Ressource → ein Kontakt, Kontakt → viele“ ändert sich nicht.
- **Medikation über eine Verlegung:** Ab R5 kann der neue Abteilungskontakt (Kardiologie) per `basedOn` auf die laufende Verordnung zeigen. Das ist ein Rückweg, den R4 nicht hat. `basedOn` heißt aber „dieser Kontakt erfüllt diesen Auftrag“; ob das für „Verordnung läuft hier weiter“ passt, wäre zu diskutieren (A14).
- **Abwesenheit (Bsp 2):** ISiK und MII nutzen R4-`onleave`. Nach R5/R6 migriert wird daraus `in-progress` + `subjectStatus = on-leave`, oder ein `businessStatus` mit `effectiveDate`. Letzteres würde auch A12 (Zeitraum der Abwesenheit) lösen.
- **Entlassung vs. Abteilungswechsel (A2):** `discharged` hilft nur bedingt, denn ein Abteilungskontakt endet auch bei einer Verlegung.
- **Abrechnungsfall (A1):** `Account.covers` in R6 macht den Abrechnungsfall zur Klammer aus Sicht des Accounts. Ein Aufenthalt ist er deshalb immer noch nicht.

## Drei Zuordnungsregeln

| Regel | gilt für | Bezug auf | Begründung |
|---|---|---|---|
| **R1 Ereignis** | MedicationAdministration, Probenentnahme, Procedure, Observation | den Kontakt, **in dem es geschah** (Zeitpunkt der Gabe/Entnahme) | Abrechnung, PpUGV, Dokumentationspflicht der durchführenden Einheit |
| **R2 Anordnung** | ServiceRequest, MedicationRequest, MedicationStatement (Anamnese) | den Kontakt, **in dem angeordnet bzw. erhoben** wurde | Verantwortung liegt bei der anordnenden Abteilung |
| **R3 Ergebnis** | DiagnosticReport, Befund-Observation | den Kontakt **des Auftrags** (über `basedOn`), nicht den zum Befundzeitpunkt | Ein Befund nach Verlegung oder Entlassung gehört zum Auftrag |

Bei R2 und R3 kommt es regelmäßig vor, dass der referenzierte Kontakt **schon beendet** ist, während die Ressource noch läuft oder erst eintrifft.

## Durchgespielt an den vier Beispielen

| Beispiel, Zeitpunkt | Ressource | Regel | ISiK 6 → | MII 2027 → | Problem |
|---|---|---|---|---|---|
| Bsp 1 t1 | Überweisung des Hausarztes (ServiceRequest) | R2 | – (extern, kein Kontakt im Haus) | – | Der Auftrag entsteht **vor** jedem Kontakt im Haus |
| Bsp 1 t2 | Röntgenbefund (DiagnosticReport) | R3 | ak-1 (Radiologie, ambulant) | ak-1 | – |
| Bsp 1 t3 | TB-Diagnostik: Sputum, PCR, **Kultur** | R2/R3 | ak-2 | ak-2 bzw. ek-2 | Das Kulturergebnis kommt nach Wochen, **nach der Entlassung** (t7). Dann gehört es zu einem beendeten AK, und der Entlassbrief ist schon raus |
| Bsp 1 t3 | Medikationsanamnese / Hausmedikation (MedicationStatement) | R2 | ak-2 | **ek-2** | Gilt für den ganzen Aufenthalt, hängt in ISiK aber an der Abteilung, in der sie erhoben wurde |
| Bsp 1 t4 | Breitband-Antibiose (MedicationRequest) | R2 | ak-2 | ak-2 | Läuft nach der **Verlegung in die Kardiologie (t6)** weiter. Hängt die Verordnung dann an einem beendeten AK, oder wird sie bei der Verlegung neu angelegt bzw. übernommen? |
| Bsp 1 t4–t7 | Antibiotika-Gaben (MedicationAdministration) | R1 | ak-2 bis t6, danach ak-4 | ebenso | Die Gaben derselben Verordnung hängen an zwei Kontakten |
| Bsp 1 t7 | Entlassmedikation / Medikationsplan (List) | R2 | ak-4 (letzter AK) | **ek-2** | Entlassmedikation gehört zum Aufenthalt, nicht zur Kardiologie |
| Bsp 2 t2 | Hausmedikation, AMTS-Bewertung (Sturz) | R2 | ak-a | ak-a | – |
| Bsp 2 t3–t5 | geplante Gaben während der Verbringung | R1 | ak-a mit Status `onleave` | ebenso | Gabe als `not-done` mit Grund „abwesend“ dokumentieren, oder Gabe aussetzen? Wenn in KH B etwas gegeben wird (z. B. Kontrastmittel), hängt es an **dessen** Kontakt ak-b |
| Bsp 2 t3 | CT-Auftrag von KH A an KH B | R2 | ak-a (in KH A) | ak-a | KH B legt einen eigenen Auftrag und Befund an (ak-b). Der Befund muss als Fremdbefund in KH A an ak-a zurück, eine Verknüpfung dafür gibt es nicht |
| Bsp 3 t4 | Narkosemedikation in der OP (MedicationAdministration) | R1 | ak-3 | **vk-op1** | In ISiK sieht man nicht, dass die Gabe im OP stattfand |
| Bsp 3 t4 | Auftrag an die Pathologie (Präparat) | R2 | ak-3 | vk-op1 | – |
| Bsp 3 t5 | Pathologiebefund R1 | R3 | ak-3 (über den Auftrag) | vk-op1 bzw. ak-3 | In MII hängt der Befund am beendeten VK; Suche auf AK-Ebene braucht `partOf` |
| Bsp 4 t2 | Tox-Auftrag der Polizei, Befund | R2/R3 | ak-4 | ak-4 | Auftraggeber ist eine Behörde. Der Befund geht nach außen, Sichtbarkeit im Haus ist zu regeln |

## Was das für die Kontaktstruktur heißt

| # | Anforderung | warum |
|---|---|---|
| A13 | **Ziel „Aufenthalt“ für langlaufende Ressourcen** (Verordnung, Medikationsliste, Anamnese) | In ISiK gibt es nur den AK. Nach einer Verlegung hängt eine laufende Verordnung an einem beendeten AK. Mit einem Einrichtungskontakt (A1) wäre das Ziel eindeutig |
| A14 | **Regel festlegen: Verordnung bei Verlegung** – Bezug behalten, oder neue Verordnung bzw. Übernahme mit `priorPrescription`? | Klinisch ist eine Prüfung bei Verlegung oft Pflicht. Technisch fehlt eine Vorgabe |
| A15 | **Suche „alles zum Aufenthalt“** | Heute geht das in ISiK nur über die Aufnahmenummer, verkettet: `MedicationRequest?encounter.identifier=…\|A-26-1730`, `MedicationAdministration?context.identifier=…`. Das funktioniert nur, wenn **jeder AK die Aufnahmenummer trägt**, wie in unseren Bundles. Das sollte verbindlich sein |
| A16 | **Kontaktbezug verpflichtend für Ereignisse (R1)** | Eine Gabe ohne Kontakt ist für PpUGV, Abrechnung und AMTS unbrauchbar. Bei Condition ist der Bezug Pflicht (`isik-con1`), bei der Medikation nicht |
| A17 | **Befunde zu beendeten Kontakten** müssen eine Benachrichtigung auslösen (Nachbefund nach Entlassung) | Topic `DiagnosticReport` gibt es. Der Konsument muss aber erkennen, dass der Kontakt schon beendet ist und das Entlassmanagement nachfassen muss |

Die Anforderungen A1–A12 stehen in [anwendungsfaelle.md](anwendungsfaelle.md).
