# Encounter-Workshop – Gesamtdokumentation

Diese Datei dient der zentralen Dokumentation der Workshop-Ergebnisse. Sie wird im Verlauf und im Nachgang des Workshops gemeinsam ausgefüllt und ergänzt.

Ergänzende Beiträge der einzelnen Teilnehmergruppen finden sich in den jeweiligen Ordnern unter [content/](content/) bzw. den Gruppenordnern [Teilnehmergruppe-01](Teilnehmergruppe-01/README.md) bis [Teilnehmergruppe-10](Teilnehmergruppe-10/README.md).

## Zusammenfassung und Workshop-Ergebnisse

Ca. 30 Personen haben in sechs Kleingruppen verschiedene Journeys im Krankenhaus identifiziert. Jenseits der geforderten Analyse zum Encounter und dessen Instanziierung haben die Gruppen auf Grundlage der zahlreichen Journeys fachlich und spezifikatorisch relevante Fragen konkretisiert.

Es wurde darauf hingewiesen, dass die Abfrage-Perspektive nicht vernachlässigbar sei und das insbesondere dafür ITler und Praktiker aus der Klinik einzubinden seien.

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

- Bei der Modellierung von Sequenzen sollte auf Einheitlichkeit der Syntax geachtet werden. Ggf. ist auch ein Überblick der Systemlandschaft notwendig, um die Abfrage-Perspektive abzubilden.

- Ein detaillierter, formaler Rahmen zu schriftlichen Präsentation der Ergebnisse hätte bei der Auswertung geholfen. Besonders eine Aufforderung zur Dokumentation offener Fragen und Hinweise gewährleistet substanzielle Beiträge (dafür war die hier gewählte Form im README.md offensichtlich ungeeignet).

## Gesammelte Versorgungsszenarien und Journey-Kategorien

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Ausgewählte Journeys und Journey-Skizzen

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Zuordnungsversuche zu Kontaktebenen und Kontaktarten

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Offene Fragen, Unsicherheiten und nicht eindeutige Zuordnungen

- Die Frage (Prüfhypothese) nach der Redundanz von Kontaktebenen gegenüber Standort und Organisation konnte nicht beantwortet werden.

- Wie werden Verlegung, vorübergehende Abwesenheit, Rückkehr, Abteilungswechsel und Entlassung unterscheidbar dargestellt?

- Soll die Überweisung von einem MVZ in eine Fachabteilung des Hauses in ISiK wie eine EInweisung von extern betrachet werden? Gilt für Encounter, Diagnose und ggf. mehr.

- Betrifft ein Stationswechsel nur die **Versorgungsstelle**?
    - Wird die feingranulare Beschreibung des Standorts eines Patienten nur über den Versorgungsstellenkontakt abgebildet?
    - Wird die Isolation als eigener Versorgungsstellenkontakt geführt oder nur
     als Location- bzw. Bettenwechsel
     - Ist ein Standortwechsel ein notwendige Bedingung für eine (neue) Instanz auf Ebene Versorgungsstelle? Vgl. Beispiel EEG am Bett (Gruppe 4).
     - Wie gewährleistet man Rückübermittlung von Versorgungsstelenkontakten? (Gruppe 1)

- Müssen wechsel der Kontakt-Klasse gekennzeichnet werden?

### Fachdomänen-spezifische Fragen

- Gesundes Neugeborenes (Neonatologie): Bekommt es überhaupt einen eigenen Abteilungs- und
     Versorgungsstellenkontakt, oder nur einen Einrichtungskontakt

- Onkologie: Die Tumorkonferenz hat keinen Patientenkontakt. Bewusst kein Encounter?

- Infektionsnachweise (Demis/RKI) : "Wie lässt sich ein Erregernachweis einem Kontakt, einer Station oder einer Fachabteilung zuordnen?" (Gruppe 5)

## Mögliche Modellierungsimplikationen

- Es sollten nicht zu viele Constraints auf die Form der Relationen zwischen Kontaktebenen gelegt werden.

## Fazit

Der Workshop hat geholfen fachliche Fragen anhand spezifischer Journeys zu konkretisieren. Diese sind sowohl für die weitere fachliche Ausarbeitung sowie für die Spezifikation (der Profile) direkt relevant.

Zugleich ist unklar, on spezifikatorische Regelungen zwischen den Encounter-Instanz-Referenzen (sowie anderer Ressourcen-Typen zum Encounter) in Hinblick auf die Heterogeneität der Systemlandschaft zielführend sind für die Interoperabilität oder ob nicht viel mehr andere Mechanismen (z.B. in der Suche) der Flexibilität bei den Formen der Instanziierung von Referenzen Rechnung tragen müssen.
Es wäre beispielweise Denkbar, dass der Modus der Referenzen zwischen Diagnosen und Encounter hinsichtlich der Ebene bewusst offen bleibt und zugleich Mechanismen der Abfrage sicherstellen müssen, dass der Kontakt-Kontext einer Diagnose weiterhin ermittelbar ist.

Diese Hinweise sollen in einer weiteren fachlichen Ausarbeitung im Detail aufgegriffen werden.

## Nächste Schritte

- Prüfung der Journeys im Hinblick auf die Abdeckung relevanter Szenarien (ggf. durch Klinik-IT-Verantwortliche).

- Weitere Auswertung der Journeys sowie Clustering bzw. Typisierung.

- Verallgemeinernde Modellierung der Journeys als Prozessmodell.

- Weitere Modellierung der Journeys als (domänenspezifische) Informationsmodelle.

- Nutzung der Journeys für Beispiel- und ggf. auch Testszenarien.

- Richtungsweisende (nicht abschließende) Beantwortung der fachlichen Fragen im [Zielbild](https://github.com/gematik/spec-ISiK-Basismodul/blob/main-stufe-6/Material/Basis/Zielbild-Encounter-Fallmodell-2027.md).
