<!-- generiert von austausch.py -->
### UC01 (Atemprobleme)

- t3: `GET Encounter?location=Location/loc-iso&status=in-progress` → **nicht unterstützt** (Suchparameter location fehlt in ISiK 6)
- t3: `GET Encounter?status=in-progress&class=IMP&_include=Encounter:patient` → 2 Treffer: Encounter/ak-2, Encounter/ak-3, Patient/pat-1 (include), Patient/pat-2 (include)
- t5: `GET Encounter?status=in-progress&class=IMP&_include=Encounter:patient` → 1 Treffer: Encounter/ak-2, Patient/pat-1 (include)

### UC01b (Verbringung)

- t3: `GET Encounter?status=onleave&_include=Encounter:patient` → 1 Treffer: Encounter/ak-a, Patient/pat-a (include)

### UC02 (Brustkrebs-OP)

- t4: `GET Encounter?patient=Patient/pat-3&status=in-progress&_include=Encounter:patient` → 1 Treffer: Encounter/ak-3, Patient/pat-3 (include)

### UC03 (Atemprobleme)

`POST Subscription` – Topic `Condition`, Filter `Condition?patient=Patient/pat-1,Patient/pat-2`, Inhalt `id-only`

| # | t | Ereignis im Fallbeispiel | Fokus | Version | Was der Konsument ableiten muss |
|---|---|---|---|---|---|
| 1 | t3 | Direktaufnahme Isolierstation (Patientin + Ehemann) | cond-tb-1 | v1 | neu angelegt |
| 2 | t3 | Direktaufnahme Isolierstation (Patientin + Ehemann) | cond-tb-2 | v1 | neu angelegt |
| 3 | t4 | TB ausgeschlossen, Ehemann entlassen, Pneumonie | cond-tb-1 | v2 | Verifikationsstatus → refuted |
| 4 | t4 | TB ausgeschlossen, Ehemann entlassen, Pneumonie | cond-tb-2 | v2 | Verifikationsstatus → refuted |
| 5 | t4 | TB ausgeschlossen, Ehemann entlassen, Pneumonie | cond-pneu | v1 | neu angelegt |

- t4: `GET Condition?encounter=Encounter/ak-2,Encounter/ak-3&_include=Condition:encounter` → 3 Treffer: Condition/cond-tb-1, Condition/cond-tb-2, Condition/cond-pneu, Encounter/ak-2 (include), Encounter/ak-3 (include)

### UC04 (Verbringung)

- t2: `GET Encounter?patient=Patient/pat-a&status=in-progress` → 1 Treffer: Encounter/ak-a
- t2: `GET Condition?patient=Patient/pat-a&encounter=Encounter/ak-a` → 2 Treffer: Condition/cond-ckd, Condition/cond-ich

### UC05 (Verbringung)

`POST Subscription` – Topic `Encounter`, Filter `Encounter?patient=Patient/pat-a`, Inhalt `id-only`

| # | t | Ereignis im Fallbeispiel | Fokus | Version | Was der Konsument ableiten muss |
|---|---|---|---|---|---|
| 1 | t1 | Elektive Aufnahme Nephrologie | ak-a | v1 | Aufnahme bzw. neuer Abteilungskontakt (A01/A04, bei Abteilungswechsel A02) |
| 2 | t2 | Nächtlicher Sturz, V. a. Hirnblutung | ak-a | v2 | Diagnosen am Kontakt geändert (A08) |
| 3 | t3 | Verbringung nach KH B | ak-a | v3 | Abwesenheit beginnt (A21) |
| 4 | t5 | Rückverbringung nach KH A (Annahme) | ak-a | v4 | Rückkehr aus Abwesenheit (A22) |


### UC06 (Atemprobleme)

`POST Subscription` – Topic `Encounter`, Filter `Encounter?patient=Patient/pat-1`, Inhalt `id-only`

| # | t | Ereignis im Fallbeispiel | Fokus | Version | Was der Konsument ableiten muss |
|---|---|---|---|---|---|
| 1 | t1 | Termin radiologische Ambulanz | ak-1 | v1 | Aufnahme bzw. neuer Abteilungskontakt (A01/A04, bei Abteilungswechsel A02) |
| 2 | t2 | Röntgen Thorax, Entlassung nach Hause | ak-1 | v2 | ambulanter Kontakt beendet (A03) |
| 3 | t3 | Direktaufnahme Isolierstation (Patientin + Ehemann) | ak-2 | v1 | Aufnahme bzw. neuer Abteilungskontakt (A01/A04, bei Abteilungswechsel A02) |
| 4 | t4 | TB ausgeschlossen, Ehemann entlassen, Pneumonie | ak-2 | v2 | Diagnosen am Kontakt geändert (A08) |
| 5 | t5 | Verlegung auf internistische Normalstation | ak-2 | v3 | Ortswechsel in derselben Abteilung (A02) |
| 6 | t6 | Herzinsuffizienz, Verlegung Kardiologie | ak-2 | v4 | AK beendet ohne Entlassungsgrund: Abteilungswechsel, nicht Entlassung (A02) |
| 7 | t6 | Herzinsuffizienz, Verlegung Kardiologie | ak-4 | v1 | Aufnahme bzw. neuer Abteilungskontakt (A01/A04, bei Abteilungswechsel A02) |
| 8 | t7 | Abschluss, Entlassung, Überweisung an Kardiologen | ak-2 | v5 | Diagnosen am Kontakt geändert (A08) |
| 9 | t7 | Abschluss, Entlassung, Überweisung an Kardiologen | ak-4 | v2 | Entlassung (A03): AK mit Entlassungsgrund beendet |


### UC06b (Brustkrebs-OP)

`POST Subscription` – Topic `Encounter`, Filter `Encounter?patient=Patient/pat-3`, Inhalt `id-only`

| # | t | Ereignis im Fallbeispiel | Fokus | Version | Was der Konsument ableiten muss |
|---|---|---|---|---|---|
| 1 | t1 | Elektive Aufnahme Frauenheilkunde | ak-3 | v1 | Aufnahme bzw. neuer Abteilungskontakt (A01/A04, bei Abteilungswechsel A02) |
| 2 | t7 | Entlassung (Annahme) | ak-3 | v2 | Entlassung (A03): AK mit Entlassungsgrund beendet |


### UC07 (Atemprobleme)

- t7: `GET Encounter?account:identifier=https://fhir.klinikum-beispielstadt.de/sid/abrechnungsnummer|F-2026-17300` → 2 Treffer: Encounter/ak-2, Encounter/ak-4
- t7: `GET Condition?encounter=Encounter/ak-2,Encounter/ak-4` → 3 Treffer: Condition/cond-tb-1, Condition/cond-pneu, Condition/cond-hi

### UC08 (Brustkrebs-OP)

- t7: `GET Procedure?patient=Patient/pat-3&_include=Procedure:encounter` → 3 Treffer: Procedure/proc-mark, Procedure/proc-op1, Procedure/proc-op2, Encounter/ak-3 (include)

### UC09 (Atemprobleme)

- t7: `GET Account?patient=Patient/pat-1` → 2 Treffer: Account/acc-amb-1, Account/acc-2

### UC10 (Rechtsmedizin)

- t2: `GET Encounter?patient=Patient/pat-4&status=in-progress&_include=Encounter:patient` → 1 Treffer: Encounter/ak-4, Patient/pat-4 (include)

