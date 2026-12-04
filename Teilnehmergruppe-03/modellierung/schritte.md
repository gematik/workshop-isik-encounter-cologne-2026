<!-- generiert von generate.py -->
### Beispiel 1: Atemprobleme – TB-Verdacht, Isolation, Pneumonie, Herzinsuffizienz – ISiK 6.0.0

| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |
|---|---|---|---|---|
| t1 | 02.11. 09:10 | Termin radiologische Ambulanz | pat-1, cov-1, acc-amb-1, ak-1, loc-rad-amb, org-a-3751 | – |
| t2 | 02.11. 09:45 | Röntgen Thorax, Entlassung nach Hause | proc-1 | ak-1 v2 (location, period, status) |
| t3 | 02.11. 17:30 | Direktaufnahme Isolierstation (Patientin + Ehemann) | pat-2, cov-2, acc-2, ak-2, cond-tb-1, acc-3, ak-3, cond-tb-2, loc-iso, loc-iso-01, org-a-0100, loc-iso-02 | – |
| t4 | 04.11. 11:00 | TB ausgeschlossen, Ehemann entlassen, Pneumonie | cond-pneu | ak-2 v2 (diagnosis)<br>cond-tb-1 v2 (clinicalStatus, verificationStatus)<br>acc-3 v2 (status)<br>ak-3 v2 (hospitalization, location, period, status)<br>cond-tb-2 v2 (clinicalStatus, verificationStatus) |
| t5 | 04.11. 14:00 | Verlegung auf internistische Normalstation | loc-inn-3, loc-inn-3-12 | ak-2 v3 (location) |
| t6 | 11.11. 10:00 | Herzinsuffizienz, Verlegung Kardiologie | cond-hi, ak-4, loc-kar-1, loc-kar-1-04, org-a-0300 | ak-2 v4 (diagnosis, location, period, status) |
| t7 | 18.11. 11:00 | Abschluss, Entlassung, Überweisung an Kardiologen | – | acc-2 v2 (extension)<br>ak-2 v5 (diagnosis)<br>ak-4 v2 (hospitalization, location, period, status) |

### Beispiel 1: Atemprobleme – TB-Verdacht, Isolation, Pneumonie, Herzinsuffizienz – MII KDS 2027.0.0-ballot

| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |
|---|---|---|---|---|
| t1 | 02.11. 09:10 | Termin radiologische Ambulanz | pat-1, ek-1, ak-1 | – |
| t2 | 02.11. 09:45 | Röntgen Thorax, Entlassung nach Hause | proc-1 | ek-1 v2 (period, status)<br>ak-1 v2 (location, period, status) |
| t3 | 02.11. 17:30 | Direktaufnahme Isolierstation (Patientin + Ehemann) | pat-2, ek-2, ak-2, cond-tb-1, ek-3, ak-3, cond-tb-2 | – |
| t4 | 04.11. 11:00 | TB ausgeschlossen, Ehemann entlassen, Pneumonie | cond-pneu | ak-2 v2 (diagnosis)<br>cond-tb-1 v2 (clinicalStatus, verificationStatus)<br>ek-3 v2 (hospitalization, period, status)<br>ak-3 v2 (location, period, status)<br>cond-tb-2 v2 (clinicalStatus, verificationStatus) |
| t5 | 04.11. 14:00 | Verlegung auf internistische Normalstation | – | ak-2 v3 (location) |
| t6 | 11.11. 10:00 | Herzinsuffizienz, Verlegung Kardiologie | cond-hi, ak-4 | ak-2 v4 (diagnosis, location, period, status) |
| t7 | 18.11. 11:00 | Abschluss, Entlassung, Überweisung an Kardiologen | – | ek-2 v2 (diagnosis, hospitalization, period, status)<br>ak-2 v5 (diagnosis)<br>ak-4 v2 (location, period, status) |

### Beispiel 2: Verbringung zur nächtlichen CT-Diagnostik – ISiK 6.0.0

| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |
|---|---|---|---|---|
| t1 | 09.11. 10:00 | Elektive Aufnahme Nephrologie | pat-a, cov-a, acc-a, ak-a, cond-ckd, loc-nep-2, loc-nep-2-07, loc-nep-2-07-b, org-a-0400 | – |
| t2 | 12.11. 02:10 | Nächtlicher Sturz, V. a. Hirnblutung | cond-ich | ak-a v2 (diagnosis) |
| t3 | 12.11. 02:40 | Verbringung nach KH B | pat-b, cov-b, acc-b, ak-b, loc-b-ct, org-b-3751 | ak-a v3 (location, status) |
| t4 | 12.11. 03:20 | CT Schädel in KH B, Kontakt KH B beendet | proc-ct | ak-b v2 (location, period, status) |
| t5 | 12.11. 03:50 | Rückverbringung nach KH A (Annahme) | – | ak-a v4 (location, status)<br>cond-ich v2 (clinicalStatus, verificationStatus) |

### Beispiel 2: Verbringung zur nächtlichen CT-Diagnostik – MII KDS 2027.0.0-ballot

| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |
|---|---|---|---|---|
| t1 | 09.11. 10:00 | Elektive Aufnahme Nephrologie | pat-a, ek-a, ak-a, cond-ckd | – |
| t2 | 12.11. 02:10 | Nächtlicher Sturz, V. a. Hirnblutung | cond-ich | ak-a v2 (diagnosis) |
| t3 | 12.11. 02:40 | Verbringung nach KH B | pat-b, ek-b, ak-b | ek-a v2 (status)<br>ak-a v3 (location, status) |
| t4 | 12.11. 03:20 | CT Schädel in KH B, Kontakt KH B beendet | proc-ct | ek-b v2 (period, status)<br>ak-b v2 (location, period, status) |
| t5 | 12.11. 03:50 | Rückverbringung nach KH A (Annahme) | – | ek-a v3 (status)<br>ak-a v4 (location, status)<br>cond-ich v2 (clinicalStatus, verificationStatus) |

### Beispiel 3: Elektive Brustkrebs-OP mit Reoperation – ISiK 6.0.0

| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |
|---|---|---|---|---|
| t1 | 16.11. 07:30 | Elektive Aufnahme Frauenheilkunde | pat-3, cov-3, acc-3, ak-3, cond-ca, loc-gyn-1, loc-gyn-1-03, org-a-2400 | – |
| t2 | 16.11. 09:30 | Anästhesieaufklärung | – | – |
| t3 | 16.11. 14:00 | Radionuklidmarkierung des Tumors | proc-mark | – |
| t4 | 17.11. 09:30 | Operation (brusterhaltend) | proc-op1 | – |
| t5 | 19.11. 12:00 | Pathologie: R1, Reoperation geplant | – | cond-ca v2 (note) |
| t6 | 20.11. 09:00 | Reoperation | proc-op2 | – |
| t7 | 23.11. 10:00 | Entlassung (Annahme) | – | acc-3 v2 (extension)<br>ak-3 v2 (diagnosis, hospitalization, location, period, status) |

### Beispiel 3: Elektive Brustkrebs-OP mit Reoperation – MII KDS 2027.0.0-ballot

| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |
|---|---|---|---|---|
| t1 | 16.11. 07:30 | Elektive Aufnahme Frauenheilkunde | pat-3, ek-3, ak-3, cond-ca | – |
| t2 | 16.11. 09:30 | Anästhesieaufklärung | vk-ana | – |
| t3 | 16.11. 14:00 | Radionuklidmarkierung des Tumors | vk-ir, proc-mark | – |
| t4 | 17.11. 09:30 | Operation (brusterhaltend) | vk-op1, proc-op1 | – |
| t5 | 19.11. 12:00 | Pathologie: R1, Reoperation geplant | – | cond-ca v2 (note) |
| t6 | 20.11. 09:00 | Reoperation | vk-op2, proc-op2 | – |
| t7 | 23.11. 10:00 | Entlassung (Annahme) | – | ek-3 v2 (diagnosis, hospitalization, period, status)<br>ak-3 v2 (diagnosis, location, period, status) |

### Beispiel 4: Polizeiliche Zuführung in die Rechtsmedizin – ISiK 6.0.0

| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |
|---|---|---|---|---|
| t1 | 21.11. 23:40 | Zuführung durch die Polizei | pat-4, cov-4, acc-4, ak-4, loc-rm-u1, org-a-3700 | – |
| t2 | 21.11. 23:55 | Blutentnahme für Substanz-/Drogentest | proc-blut | – |
| t3 | 22.11. 00:20 | Entlassung | – | acc-4 v2 (status)<br>ak-4 v2 (location, period, status) |

### Beispiel 4: Polizeiliche Zuführung in die Rechtsmedizin – MII KDS 2027.0.0-ballot

| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |
|---|---|---|---|---|
| t1 | 21.11. 23:40 | Zuführung durch die Polizei | pat-4, ek-4, ak-4 | – |
| t2 | 21.11. 23:55 | Blutentnahme für Substanz-/Drogentest | proc-blut | – |
| t3 | 22.11. 00:20 | Entlassung | – | ek-4 v2 (period, status)<br>ak-4 v2 (location, period, status) |
