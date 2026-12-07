# Encounter-Workshop – Gesamtdokumentation

Diese Datei dient der zentralen Dokumentation der Workshop-Ergebnisse. Sie wird im Verlauf und im Nachgang des Workshops gemeinsam ausgefüllt und ergänzt.

Ergänzende Beiträge der einzelnen Teilnehmergruppen finden sich in den jeweiligen Ordnern unter [content/](content/) bzw. den Gruppenordnern – z. B. [Teilnehmergruppe-01](Teilnehmergruppe-01/README.md).

## Zusammenfassung und Workshop-Ergebnisse

Ca. 30 Personen haben in sechs Kleingruppen verschiedene Journeys im Krankenhaus identifiziert. Jenseits der geforderten Analyse zum Encounter und dessen Instanziierung haben die Gruppen auf Grundlage der zahlreichen Journeys fachlich und spezifikatorisch relevante Fragen konkretisiert.

Es wurde darauf hingewiesen, dass die Abfrage-Perspektive nicht vernachlässigbar sei und dass insbesondere dafür ITler und Praktiker aus der Klinik einzubinden seien (vgl. auch den Vorschlag, Datennutzer wie RKI, MII-Datenintegrationszentren und Register als eigene Anforderungsquelle einzubinden, in [Teilnehmergruppe-05/offene_punkte.md](Teilnehmergruppe-05/offene_punkte.md)).

### Administrativer Fokus von Encounter-Kontext-Abfragen

These aus dem Workshop: Encounter-Abfragen entsprächen einem administrativen Bedarf. In klinischen Abfragen sei der Fallkontext zum Teil weniger relevant.

Gegenthese: Die Encounter-basierte Abfrage dient auch einem klinischen Zweck, z.B. im Sinne der Filterung zu bestimmten Standorten und dem Kontakt-Status - vgl. https://gemspec.gematik.de/ig/fhir/isik/organspendeerkennung/6.0.0/ProzesseUndWorkflows.html 

### Vorgaben zu Referenzen auf Encounter

These: Die Spezifikation von Referenzen zwischen Diagnosen und den verschiedenen Kontaktebenen im Sinne spezifischer Anforderungen (nach dem Muster: 1) Eine bestimmte Diagnose MUSS immer einem Abteilungskontakt zugeordnet sein. 2) Eine Prozedur MUSS immer einem Versorgungsstellenkontakt zugeordnet sein.) gehe für die Schnittstellenspezifikation zu weit.

Bei solchen Vorgaben sei die notwendige Flexibilität für Individualanpassungen in den Systemen zu beachten.

Die Schnittstelle kann ggf. durch andere Mechanismen (z. B. geeignete Suchfunktionen über den gesamten Encounter-Tree) sicherstellen, dass entsprechende Ressourcen, die auf Encounter referenzieren, dennoch in Encounter-Kontexten auffindbar sind.

### Relevanz von Transitphasen

These: Transitphasen zwischen Versorgungsstellen bzw. Abteilungen seien möglicherweise relevant. U. a. bei Verlegungen zwischen Abteilungen bzw. Stationen können unvorhergesehene Ereignisse (ggf. bei Abwesenheit von Leistungserbringern) eintreten, wobei Unklarheiten in der Zuständigkeit auch Auswirkungen auf die Dokumentation bzw. die Zuordnung in den Daten haben können.

Konkretes Beispiel ist die Frage „Wozu gehört der Flur?" aus der Journey „Angiographie mit tödlichem Zwischenfall" (Reanimation und Tod auf dem Krankenhausflur während der Verlegung auf die Intensivstation; [Gruppe 2](Teilnehmergruppe-02/Gruppe2-Journey-Fragestellung.md)).

### Methodische Hinweise

- Eine genauere Einordnung in eine Domäne (z. B. administrativ vs. klinisch) wäre zielführend gewesen.

- Die erarbeiteten Journeys und Sequenz-Modelle sollten durch IT-Verantwortliche aus Kliniken geprüft werden.

- Bei der Modellierung von Sequenzen sollte auf Einheitlichkeit der Syntax geachtet werden. Ggf. ist auch ein Überblick der Systemlandschaft notwendig, um die Abfrage-Perspektive abzubilden.

- Ein detaillierter, formaler Rahmen zur schriftlichen Präsentation der Ergebnisse hätte bei der Auswertung geholfen. Besonders eine Aufforderung zur Dokumentation offener Fragen und Hinweise gewährleistet substanzielle Beiträge (dafür war die hier gewählte Form im README.md offensichtlich ungeeignet).

## Gesammelte Versorgungsszenarien und Journey-Kategorien

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Ausgewählte Journeys und Journey-Skizzen

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Zuordnungsversuche zu Kontaktebenen und Kontaktarten

Siehe die Individuallösungen in den Ordnern der Teilnehmergruppen.

## Offene Fragen, Unsicherheiten und nicht eindeutige Zuordnungen

### Kontaktebenen, Hierarchie und Verlegungen

- Die Frage (Prüfhypothese) nach der Redundanz von Kontaktebenen gegenüber Standort und Organisation konnte nicht beantwortet werden.

- Wie werden Verlegung, vorübergehende Abwesenheit, Rückkehr, Abteilungswechsel und Entlassung unterscheidbar dargestellt?

- Soll die Überweisung von einem MVZ in eine Fachabteilung des Hauses in ISiK wie eine Einweisung von extern betrachtet werden? Gilt für Encounter, Diagnose und ggf. mehr.

- Hat ein MVZ als Einrichtung einen übergeordneten Einrichtungskontakt, oder stehen die Abteilungskontakte für sich? Wie wird eine Überweisung innerhalb des MVZ abgebildet: als `ServiceRequest`, `Encounter.basedOn` oder gar nicht? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Müssen Kontakte stets einen übergeordneten Einrichtungskontakt referenzieren – und wann wird dieser erzeugt? (vgl. [Analyse des Beispiels Notaufnahme/ambulant](content/Notaufnahme-Ambulant/Notaufnahme-Ambulant-Analyse-Beispiele.md))

- Wie ist ein Versorgungsstellenkontakt definiert? Vgl. https://medizininformatik-initiative.github.io/kerndatensatz-basis/2027.0.0-ballot/de/StructureDefinition-mii-pr-fall-kontakt-gesundheitseinrichtung.html 
- SOLL ein Versorgungsstellenkontakt möglichst feingranular einen Standort dokumentieren?


- Betrifft ein Stationswechsel nur die **Versorgungsstelle**? ([Gruppe 3](Teilnehmergruppe-03/modellierung/README.md), [Gruppe 6](Teilnehmergruppe-06/WeitereCases))
    - Wird die feingranulare Beschreibung des Standorts eines Patienten nur über den Versorgungsstellenkontakt abgebildet?
    - Wird bei einem Stationswechsel ein neuer Versorgungsstellenkontakt angelegt, oder wird nur `Encounter.location` mit `period` und `status` fortgeschrieben? Wo steht der Verlegungsgrund (z. B. Bettenmangel)? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))
    - Wird die Isolation als eigener Versorgungsstellenkontakt geführt oder nur als Location- bzw. Bettenwechsel? ([Gruppe 5](Teilnehmergruppe-05/README.md), [Gruppe 6](Teilnehmergruppe-06/WeitereCases))
    - Ist ein Standortwechsel eine notwendige Bedingung für eine (neue) Instanz auf Ebene Versorgungsstelle? Vgl. Beispiel EEG am Bett ([Gruppe 4](Teilnehmergruppe-04/README.md)).
    - Wie gewährleistet man die Rückübermittlung von Versorgungsstellenkontakten aus Subsystemen, wenn das KIS diese Kontakte aufgrund der Rückübermittlungswege gar nicht kennen kann? Bei ambulanter Nachversorgung muss das Subsystem zudem erfragen, an welchen Fall die Rückübermittlung gehängt werden soll. ([Gruppe 1](Teilnehmergruppe-01/Notizen%20AP3.md))

- Müssen Wechsel der Kontakt-Klasse gekennzeichnet werden – z. B. `AMB`/`EMER` → `IMP` bei stationärer Aufnahme: Wird die bestehende Instanz rückwirkend mutiert oder ein neuer Kontakt angelegt? ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md), [Gruppe 6](Teilnehmergruppe-06/WeitereCases))

### Notaufnahme (ZNA)

- Ist die ZNA ein Abteilungskontakt, ein Versorgungsstellenkontakt oder nur eine `Location`? Mangels eigenem §-301-Fachabteilungsschlüssel entsteht je nach KIS ein eigener ZNA-Abteilungskontakt, oder die ZNA-Stunden werden rückwirkend dem stationären Abteilungskontakt zugeschlagen. ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md))

- Beginnt der stationäre Abteilungskontakt mit der Stationsübernahme oder rückwirkend ab ZNA-Eintritt? Hängt die ZNA-Diagnostik am Notaufnahme-Kontakt oder rückwirkend am stationären Kontakt? ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md))

### Konsile, Leistungsstellen und mitbehandelnde Fachabteilungen

- Konsil bzw. Untersuchung (z. B. CT in der Radiologie) während des stationären Aufenthalts: Versorgungsstellenkontakt unter dem fachfremden Abteilungskontakt, Versorgungsstellenkontakt direkt unter dem Einrichtungskontakt (Ebenensprung) oder paralleler Abteilungskontakt? Alle drei Optionen haben dokumentierte Bruchstellen. ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md))

- Braucht das Modell eine explizite Unterscheidung zwischen fallführendem Abteilungskontakt und mitbehandelndem bzw. konsiliarischem Kontakt, inkl. erlaubtem abweichendem `serviceProvider`? ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md))

- Bekommt ein Konsil überhaupt einen eigenen Kontakt, oder reicht ein `ServiceRequest` mit Ergebnisdokument ohne Encounter? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Ist der OP-Saal ein Versorgungsstellenkontakt, oder genügt `Procedure.location`? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Intensivstation: Versorgungsstellenkontakt unter der bettenführenden Fachabteilung oder eigener Abteilungskontakt (interdisziplinäre Intensivmedizin mit eigenem Fachabteilungsschlüssel)? ([Gruppe 4](Teilnehmergruppe-04/README.md), [Gruppe 6](Teilnehmergruppe-06/WeitereCases))

### Vor-/nachstationäre, teilstationäre und wiederkehrende Kontakte

- Vor- und nachstationäre Kontakte (§ 115a SGB V) gehören abrechnungstechnisch zum stationären Fall: eigene Einrichtungskontakte, die über den Account verbunden werden, oder `partOf` unter dem stationären Einrichtungskontakt? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Teilstationäre Zyklen (z. B. Chemotherapie in der Tagesklinik): ein Kontakt pro Zyklustag oder ein Serien- bzw. Quartalskontakt? Gruppierung über `EpisodeOfCare` oder Account? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Darf ein geplanter Encounter (`planned`) ohne gültigen Quartals-Account existieren, z. B. bei mehreren Monaten Terminvorlauf über Quartalsgrenzen hinweg? ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md))

- Fallzusammenführung bei Wiederaufnahme betrifft nur den Account, die Encounter bleiben getrennt – ist diese Trennung allen Implementierern klar? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Für den Längsschnitt über Einrichtungen und Jahre hinweg greifen weder Account noch Einrichtungskontakt; eine Klammer wie `EpisodeOfCare` fehlt, sodass das Modell das „Durchwühlen" von Arztbriefen digital reproduziert. ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md))

### Geburt, Neugeborene, Begleitpersonen und Angehörige

- Ab wann hat das Kind einen eigenen Kontakt – ab Geburt oder ab Aufnahme? Wohin mit den Daten aus den ersten Minuten? ([Gruppe 4](Teilnehmergruppe-04/README.md))

- Wie werden Mutter und Kind(er) miteinander verknüpft (`RelatedPerson`, `Patient.link`, Encounter-Extension)? Wo hängt der Begleitpersonen-Kontakt der Mutter? ([Gruppe 4](Teilnehmergruppe-04/README.md), [Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Kreißsaal: nur ein Ort oder eine eigene Versorgungsstelle? Notsectio und Folge-OP: ein OP-Kontakt oder zwei? Anästhesie: eigene Abteilung oder nur eine Leistung? ([Gruppe 4](Teilnehmergruppe-04/README.md))

- Angehörige: Ist Erste Hilfe im Flur bereits ein Kontakt? Wie wird ein zunächst unbekannter Patient später mit seiner Identität zusammengeführt, und wie werden Angehörige erfasst, bevor sie selbst Patienten sind? ([Gruppe 4](Teilnehmergruppe-04/README.md))

### Fachdomänen-spezifische Fragen

- Gesundes Neugeborenes (Neonatologie): Bekommt es überhaupt einen eigenen Abteilungs- und Versorgungsstellenkontakt oder nur einen Einrichtungskontakt? ([Gruppe 4](Teilnehmergruppe-04/README.md), [Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Onkologie: Die Tumorkonferenz hat keinen Patientenkontakt. Bewusst kein Encounter? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Psychiatrie/MVZ: Wird eine Sekundärdiagnose (z. B. Suizidalität) über `Encounter.diagnosis` am Abteilungskontakt der Psychiatrie oder am Einrichtungskontakt des MVZ referenziert? ([Gruppe 6](Teilnehmergruppe-06/WeitereCases))

- Infektionsnachweise (DEMIS/RKI): „Wie lässt sich ein Erregernachweis einem Kontakt, einer Station oder einer Fachabteilung zuordnen?" ([Gruppe 5](Teilnehmergruppe-05/offene_punkte.md))

### Befunde aus Modellierung und Validierung

- ISiK 6.0.0 lässt in `ISiKKontaktGesundheitseinrichtung` normativ nur die Kontaktebene `abteilungskontakt` zu; Einrichtungs- und Versorgungsstellenkontakte werden bei der Validierung abgewiesen. ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md), [Gruppe 3](Teilnehmergruppe-03/modellierung/README.md))

- Konsil bzw. Untersuchung ohne Verlegung ist in ISiK 6 dadurch nicht abbildbar; die Prozedur hängt am Abteilungskontakt. ([Gruppe 3](Teilnehmergruppe-03/modellierung/README.md))

- `EMER` fehlt in `ISiKEncounterClassDE`; Notaufnahme-Kontakte müssen auf `AMB` ausweichen. ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md))

- Suchlücke: Hängt eine `Procedure` am Versorgungsstellenkontakt (z. B. Radiologie), findet die dokumentierte zweistufige ISiK-Suche über den Abteilungskontakt sie nicht. ([Gruppe 2](Teilnehmergruppe-02/Patient-Journey-Blutdruckentgleisungen.md))

- Kostenträger „Institution" (z. B. anderes Krankenhaus, Polizei) hat keinen passenden Code in `versicherungsart-de-basis`; Behelf: Selbstzahler mit der Organisation als `payor`. ([Gruppe 3](Teilnehmergruppe-03/modellierung/README.md))

- Die Radiologie als Fachabteilung (3751) existiert nur im erweiterten Fachabteilungsschlüssel. ([Gruppe 3](Teilnehmergruppe-03/modellierung/README.md))

## Mögliche Modellierungsimplikationen

- Es sollten nicht zu viele Constraints auf die Form der Relationen zwischen Kontaktebenen gelegt werden.

## Fazit

Der Workshop hat geholfen, fachliche Fragen anhand spezifischer Journeys zu konkretisieren. Diese sind sowohl für die weitere fachliche Ausarbeitung als auch für die Spezifikation (der Profile) direkt relevant.

Zugleich ist unklar, ob spezifikatorische Regelungen zu den Encounter-Instanz-Referenzen (sowie anderer Ressourcen-Typen zum Encounter) im Hinblick auf die Heterogenität der Systemlandschaft für die Interoperabilität zielführend sind oder ob nicht vielmehr andere Mechanismen (z. B. in der Suche) der Flexibilität bei den Formen der Instanziierung von Referenzen Rechnung tragen müssen.
Es wäre beispielsweise denkbar, dass der Modus der Referenzen zwischen Diagnosen und Encounter hinsichtlich der Ebene bewusst offenbleibt und zugleich Mechanismen der Abfrage sicherstellen müssen, dass der Kontakt-Kontext einer Diagnose weiterhin ermittelbar ist.

Diese Hinweise sollen in einer weiteren fachlichen Ausarbeitung im Detail aufgegriffen werden.

## (Mögliche) Nächste Schritte

- Prüfung der Journeys im Hinblick auf die Abdeckung relevanter Szenarien (ggf. durch Klinik-IT-Verantwortliche); insbesondere Abdeckung von Abfrage-  und Kommunikations-Workflows.

- Weitere Auswertung der Journeys sowie Clustering bzw. Typisierung.

- Verallgemeinernde Modellierung der Journeys als Prozessmodell.

- Weitere Modellierung der Journeys als (domänenspezifische) Informationsmodelle.

- Nutzung der Journeys für Beispiel- und ggf. auch Testszenarien.

- Richtungsweisende (nicht abschließende) Beantwortung der fachlichen Fragen im [Zielbild](https://github.com/gematik/spec-ISiK-Basismodul/blob/main-stufe-6/Material/Basis/Zielbild-Encounter-Fallmodell-2027.md).
