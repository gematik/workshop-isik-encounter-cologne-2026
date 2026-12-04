# Teilnehmergruppe 03 – Modellierung der Fallbeispiele: ISiK 6 vs. MII KDS 2027

Für jeden Zeitpunkt der vier [Sequenzdiagramme](../sequenzdiagramme/README.md) gibt es ein Snapshot-Bundle (`type = collection`). Es zeigt den Zustand aller Ressourcen zu diesem Moment, mit `meta.versionId` und `meta.lastUpdated`. Jedes Bundle gibt es zweimal:

- **ISiK 6.0.0** (`de.gematik.isik#6.0.0`): was ein KIS den Subsystemen im Haus bereitstellt.
- **MII KDS 2027.0.0-ballot** (`de.medizininformatikinitiative.kerndatensatz.base`, Modul Fall): wie dasselbe Geschehen im Kerndatensatz für die Forschung aussieht.

Wer die Kontakte im Haus nutzt und welche Systeme Daten austauschen, steht in [austauschszenarien.md](austauschszenarien.md). Konkrete Anwendungsfälle (PDMS, CDS, PROMs, Bettenmanagement …) mit ISiK-Requests, Subscriptions und den daraus folgenden Anforderungen an die Kontaktstruktur stehen in **[anwendungsfaelle.md](anwendungsfaelle.md)**. Wie Aufträge, Befunde und Medikation einem Kontakt zugeordnet werden, steht in [encounter-zuordnung.md](encounter-zuordnung.md). Welche KHZG-Fördertatbestände an diesen Anforderungen hängen, steht in [khzg-screening.md](khzg-screening.md). Wie das in einem realen Brustzentrum mit rund 15 Expertensystemen aussieht, steht in [brustzentrum-softwarestack.md](brustzentrum-softwarestack.md).

## Die wichtigsten Unterschiede

| Thema | ISiK 6.0.0 | MII KDS 2027.0.0-ballot |
|---|---|---|
| Kontaktebenen | **nur Abteilungskontakt.** `type:Kontaktebene` ist 1..1 und auf `abteilungskontakt` fixiert. EK und VK sind nicht abbildbar | alle drei Ebenen, `Kontaktebene` 0..1, Hierarchie über `partOf` |
| Klammer um den Aufenthalt | Account (Abrechnungsfall, Fallnummer) und die Aufnahmenummer an jedem AK | Einrichtungskontakt; der Account ist nur logische Referenz am EK |
| Abteilungswechsel | neuer AK; die Ortshistorie steht in `location.status` | neuer AK `partOf` EK |
| Ortswechsel in derselben Abteilung | nur `location` am AK ändert sich (neue Version) | ebenso |
| Konsil / Untersuchung ohne Verlegung (Bsp. 3) | nicht abbildbar; die Prozedur hängt am AK | VK mit Kontaktart `konsil`, `ub` oder `operation` |
| Abwesenheit / Verbringung (Bsp. 2) | `status = onleave`, Ort `reserved` | ebenso, an AK **und** EK |
| Diagnosen am Kontakt | `diagnosis.use`: Diagnosetyp Pflicht (Einweisung/Behandlung) | Diagnosetyp, Diagnose-Subtyp oder `diagnosis-role` (z. B. `DD`) |
| Krankenhaus-Hauptdiagnose | am Account (Extension `AbrechnungsDiagnoseProzedur`) | kein Account-Profil; Entlassdiagnose am EK |
| Account, Coverage, Location, Organization | eigene Profile | keine Profile im Basismodul, nur logische Referenzen |
| Kostenträger „Institution“ (KH A, Polizei) | kein passender Code in `versicherungsart-de-basis`; Behelf: **Selbstzahler** mit Organisation als `payor` | entfällt |
| Radiologie als Fachabteilung | 3751 gibt es nur im **erweiterten** Fachabteilungsschlüssel | ebenso |

## Lifecycle-Grafiken

Die Grafiken folgen dem Aufbau der Übersicht des [CodeX Radiation Therapy IG](https://build.fhir.org/ig/HL7/codex-radiation-therapy/en/overview.html):

- **Spalten und Zeitachse:** oben eine Zeitachse, darunter eine Spalte pro Zeitpunkt mit gestrichelter Hilfslinie.
- **Zeilen:** eine Swimlane pro Ressource, gruppiert nach Ressourcentyp. Die Kontakte sind nach Hierarchie eingerückt.
- **Zellen:** In jeder Zelle stehen `meta.versionId` und der Status. Rot heißt „in diesem Schritt geändert“, darunter stehen die geänderten Elemente.
- **Schraffierte Zellen:** Das Objekt gibt es fachlich, im Standard aber nicht.

| Beispiel | ISiK 6 | MII 2027 |
|---|---|---|
| 1 Atemprobleme | ![](lifecycle/beispiel-1-isik6.svg) | ![](lifecycle/beispiel-1-mii2027.svg) |
| 2 Verbringung | ![](lifecycle/beispiel-2-isik6.svg) | ![](lifecycle/beispiel-2-mii2027.svg) |
| 3 Brustkrebs-OP | ![](lifecycle/beispiel-3-isik6.svg) | ![](lifecycle/beispiel-3-mii2027.svg) |
| 4 Rechtsmedizin | ![](lifecycle/beispiel-4-isik6.svg) | ![](lifecycle/beispiel-4-mii2027.svg) |

Die Location- und Organization-Ressourcen der ISiK-Bundles fehlen in den Grafiken, weil sie sich nicht ändern. Welche Ressource zu welchem Zeitpunkt neu entsteht oder sich ändert, steht tabellarisch in [schritte.md](schritte.md).

## Annahmen

- Die Codes sind Beispielcodes. Alle ICD-10-GM- und OPS-Codes (Version 2026) wurden per `$lookup` auf tx.fhir.de geprüft.
- Bsp. 1: Die Isolierstation ist eine Station der Inneren Medizin. Die Verlegung auf die Normalstation ist deshalb nur ein Ortswechsel, der Wechsel in die Kardiologie ein neuer AK.
- Bsp. 1: Die ambulante Radiologie ist ein eigener ambulanter Fall (Abrechnungsart `KV`). Wäre sie vorstationär, hinge sie am stationären Account.
- Bsp. 2: Das Fallbeispiel bricht ab; die Rückverbringung (t5) ist angenommen. KH B rechnet als „Konsil für externe Krankenhäuser“ (`KEK`) mit KH A als Kostenträger ab.
- Bsp. 3: Die Entlassung (t7) ist angenommen.
- Bsp. 4: Die Identität ist unbekannt (Name „Unbekannt“). Abrechnung als `IA` (Gutachten, Institutsabrechnung).

## Validierung

HL7-Validator 6.7.7, Terminologieserver `https://tx.fhir.de/fhir` (Ontoserver), `-locale de-DE`:

| Satz | Fehler | Bemerkung |
|---|---|---|
| ISiK 6.0.0 (22 Bundles) | **0** | nur Warnungen: fehlende Narrative, `VN`/`AN`/SNOMED-Identifier-Typ außerhalb des Kern-ValueSets |
| MII 2027.0.0-ballot (22 Bundles) | 53, alle ValueSet-Zugehörigkeit | tx.fhir.de führt die MII-ValueSets nicht, der Validator sendet sie mit. Sie schließen ICD-10-GM 2009–2026 und OPS 2010–2026 ein, der Server hat nur 2025/2026. Das SNOMED-ValueSet für Prozeduren ist auf die International Edition 20260701 fixiert, die der Server nicht hat. Die Codes selbst sind gültig (siehe oben) |

Die ValueSet-Zugehörigkeit habe ich deshalb getrennt geprüft:

| Code-Art | Prüfung | Ergebnis |
|---|---|---|
| ICD-10-GM, OPS | `$lookup` Version 2026 auf tx.fhir.de | alle 10 Codes gültig, Displays stimmen |
| SNOMED Prozedur-Codes `399208008`, `82078001` | `$validate-code` auf dem lokalen Snowstorm gegen `isa/71388002`, International Edition **20260701** (exakt die Bindung des MII-ValueSets `procedures-sct`) | beide `true` |
| SNOMED Kategorien `363679005`, `387713003`, `165197003` | Abgleich mit den expliziten Listen `procedures-category-sct` (MII) und `ProzedurenKategorieSCT` (ISiK) | alle enthalten |

Damit sind alle 53 MII-Fehler auf die fehlenden ValueSets bzw. Code-System-Versionen auf tx.fhir.de zurückgeführt.

Ein Fund dabei: `103693007` (Diagnostic procedure) steht in keiner der beiden Kategorie-Listen. Die Listen folgen den OPS-Kapiteln: `165197003` steht für Kapitel 1 (Diagnostische Maßnahmen), `363679005` für Kapitel 3 (Bildgebende Diagnostik). Die Radionuklidmarkierung (OPS 3-709.0) ist deshalb als `363679005` kategorisiert, die Blutentnahme als `165197003`.

Gegen tx.fhir.org scheiterte die Terminologieprüfung vollständig an einem serverseitigen Cache-Fehler.

## Neu erzeugen und prüfen

```bash
python3 generate.py      # schreibt bundles/, lifecycle/, schritte.md
java -jar validator_cli.jar -version 4.0.1 -tx https://tx.fhir.de/fhir -locale de-DE \
  -ig de.gematik.isik#6.0.0 bundles/isik6/*/*.json
java -jar validator_cli.jar -version 4.0.1 -tx https://tx.fhir.de/fhir -locale de-DE \
  -ig de.medizininformatikinitiative.kerndatensatz.base#2027.0.0-ballot bundles/mii2027/*/*.json
```

- `szenarien.py`: neutrales Ablaufmodell (Kontaktebene, Status, Orte, Diagnosen) pro Zeitpunkt
- `fhir_render.py`: Abbildung auf die ISiK- bzw. MII-Profile; `None` heißt „im Standard nicht abbildbar“
- `generate.py`: Versionierung, Bundles, SVGs, Schritt-Tabellen
