# Encounter-Workshop – Gesamtdokumentation

Diese Datei dient der zentralen Dokumentation der Workshop-Ergebnisse. Sie wird im Verlauf und im Nachgang des Workshops gemeinsam ausgefüllt und ergänzt.

Ergänzende Beiträge der einzelnen Teilnehmergruppen finden sich in den jeweiligen Ordnern unter [content/](content/) bzw. den Gruppenordnern [Teilnehmergruppe-01](Teilnehmergruppe-01/README.md) bis [Teilnehmergruppe-10](Teilnehmergruppe-10/README.md).

## Zusammenfassung und Workshop-Ergebnisse

### Administrativer Fokus von Encounter-Kontext-Abfragen

These: Encounter-Abfragen entsprächen einem administrativen Bedarf. In klinischen Abfragen sei der Fallkontext zum Teil weniger relevant.

### Vorgaben zu Referenzen auf Encounter

These: Die Spezifikation von Referenzen zwischen Diagnosen und den verschiedenen Kontaktebenen im Sinne spezifischer Anforderungen (nach dem Muster: 1) Eine bestimmte Diagnose MUSS immer einem Abteilungskontakt zugeordnet sein. 2) Eine Prozedur MUSS immer einem Versorgungsstellenkontakt zugeordnet sein.) gehe für die Schnittstellenspezifikation zu weit.

Bei solchen Vorgaben sei die notwendige Flexibilität für Individualanpassungen in den Systemen zu beachten.

Die Schnittstelle kann ggf. durch andere Mechanismen (z. B. geeignete Suchfunktionen über den gesamten Encounter-Tree) sicherstellen, dass entsprechende Ressourcen, die auf Encounter referenzieren, dennoch in Encounter-Kontexten auffindbar sind.

### Relevanz von Transitphasen

These: Transitphasen zwischen Versorgungsstellen bzw. Abteilungen seien möglicherweise relevant. U. a. bei Verlegungen zwischen Abteilungen bzw. Stationen können unvorhergesehene Ereignisse (ggf. bei Abwesenheit von Leistungserbringern) eintreten, wobei Unklarheiten in der Zuständigkeit auch Auswirkungen auf die Dokumentation bzw. die Zuordnung in den Daten haben können.

### Methodische Hinweise

- Eine genauere Einordnung in eine Domäne (z. B. administrativ vs. klinisch) wäre zielführend gewesen.

- Die erarbeiteten Journeys und Sequenz-Modelle sollten durch IT-Verantwortliche aus Kliniken geprüft werden.

- Bei der Modellierung von Sequenzen sollte auf Einheitlichkeit der Syntax geachtet werden.

## Gesammelte Versorgungsszenarien und Journey-Kategorien

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Ausgewählte Journeys und Journey-Skizzen

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Zuordnungsversuche zu Kontaktebenen und Kontaktarten

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Offene Fragen, Unsicherheiten und nicht eindeutige Zuordnungen

- Die Frage (Prüfhypothese) nach der Redundanz von Kontaktebenen gegenüber Standort und Organisation konnte nicht beantwortet werden.

## Mögliche Modellierungsimplikationen

- Es sollten nicht zu viele Constraints auf die Form der Relationen zwischen Kontaktebenen gelegt werden.

## Nächste Schritte

- Prüfung der Journeys im Hinblick auf die Abdeckung relevanter Szenarien (ggf. durch Klinik-IT-Verantwortliche).

- Weitere Auswertung der Journeys sowie Clustering bzw. Typisierung.

- Verallgemeinernde Modellierung der Journeys als Prozessmodell.

- Weitere Modellierung der Journeys als (domänenspezifische) Informationsmodelle.

- Nutzung der Journeys für Beispiel- und ggf. auch Testszenarien.

- Richtungsweisende (nicht abschließende) Beantwortung der fachlichen Fragen im [Zielbild](https://github.com/gematik/spec-ISiK-Basismodul/blob/main-stufe-6/Material/Basis/Zielbild-Encounter-Fallmodell-2027.md).
