Fachliches Subsystem im Bereich Augen

Das System bekommt über V2 PV1 immer die aktuellen Zuordnungen zu Fachabteilung, Station und hält den nur den aktuellen Stand. Versorgungsstellenkontakte innerhalb der Augenklinik erfolgen im Subsystem und werden niemals ans KIS kommuniziert.
In der Regel werden MDM mit PDF zurückgeschickt, manchmal Diagnosen und Prozeduren. Immer mit dem PV1 des aktuellen Standes. Manchmal mit statischer Abteilung. 

Herausforderung:
- Versorgungsstellenkontakte kann das KIS gar nicht kennen aufgrund der Rückübermittlungen
- Bei ambulanter Nachversorgung muss das System fragen, an welchen Fall die Rückübermittlung gehängt werden soll

---

Das Subsystem orchestriert Aufträge für Geräte im Haus. Die sind alleine im Subsystem persistiert.

---

Die Sicht im Subsystem ist eine Patientensicht. Die Fälle werden markiert, aber nicht in eine fallgetrennte Sicht überführt. Ein EpisodeOfCare äquivalent ist aber auch nicht vorhanden.