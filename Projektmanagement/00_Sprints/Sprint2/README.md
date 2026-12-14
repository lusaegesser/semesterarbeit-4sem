# Sprint 2

[Jira-Board](https://lukas-saegesser.atlassian.net/jira/software/projects/SEM4/boards/67/backlog) · [Projektmanagement](../../README.md)

## Inhaltsverzeichnis

- [Sprint Planning](#sprint-planning)
- [Epics, User Stories und Tasks](#epics-user-stories-und-tasks)
- [Bewertung mit MoSCoW](#bewertung-mit-moscow)
- [Erwartetes Commitment und Definition of Done](#erwartetes-commitment-und-definition-of-done)
- [Sprint Review](#sprint-review)
- [Sprint Retrospektive](#sprint-retrospektive)

## Sprint Planning

**Thema:** Geprüfte Container-Images und isolierte Helm-Zielumgebung.\
**Geplanter Zeitraum:** 16.11.2026 bis 13.12.2026.\
**Planning-Status:** Am 15.11.2026 über Teams abgegeben.\
**Sprintstatus:** Abgeschlossen am 13.12.2026; Jira-Start am 16.11.2026.\
**Verantwortlich:** Lukas Sägesser.\
**Projektmanagementdozent:** Corrado Parisi. **Fachdozent:** Armin Dörzbach.

Sprint 1 lieferte die geprüfte Testbasis und sieben neue Passwortfälle; insgesamt
27 Tests bestanden. MVP `v0.1.0` ist veröffentlicht. Anwendung, ursprüngliche Tests
und bestehender Testworkflow bleiben Vorleistungen. Sprint 2 erweitert die
Pipeline um GHCR und bereitet Kubernetes/Helm isoliert vor.

### Sprint Goal

**Nur getestete Images landen in GHCR und laufen isoliert per Helm.**

### Pipeline-Übersicht

![Pipeline von Code über Tests, Build und GHCR zur isolierten Helm-Installation; Testfehler verhindert Publish](../../02_Bilder/2026-11-25-sprint2-pipeline.png)

Quelle: Eigenerstellung mit [Codex](https://openai.com/codex/), programmatisch auf Basis der Sprintplanung.

*Abbildung 01: Geplanter Ablauf von CI/Registry (P07) und isolierter Helm-Installation (P08).*

Die Abbildung zeigt das Zielbild des Sprints. P07 ist bereits nachgewiesen;
die isolierte Helm-Installation folgt mit P08. P13 nutzt die Pipeline optional
für eine echte App-Änderung und ist kein Bestandteil des Sprintziels.

### Kapazität, Schätzung und Priorität

In Sprint 1 wurden **12 SP** abgeschlossen. Für Sprint 2 steht gemäss Einschätzung
der Projektleitung ungefähr **doppelt so viel Zeit** zur Verfügung wie in Sprint 1.
Eine belastbare Stundenangabe oder Zeiterfassung liegt dafür nicht vor.
Der Vergleich ist eine grobe Kapazitätsschätzung und keine feste SP-Stunden-Umrechnung.

**Commitment: 16 SP Must** (P07/P08). Gegenüber den 12 SP aus Sprint 1 sind das
rund 33 % mehr Umfang bei geschätzt doppelter verfügbarer Zeit. Damit erscheint
der Pflichtumfang als Planungsannahme realistisch; die neue Kubernetes-/Helm-
Umgebung bleibt eine Unsicherheit. P07 mit 8 SP ist am 23.11.2026 abgeschlossen.

**Optional: 5 SP Could** (P13), insgesamt höchstens **21 SP**. Das sind 75 % mehr
als in Sprint 1. P13 folgt nur nach den Must-Zielen und bei verbleibender Kapazität;
bei Engpässen wird die Story zurückgestellt. Review, Retrospektive und Nachweise
werden im verbleibenden Zeitbudget berücksichtigt. Task-Aufwand ist in den Stories enthalten.

### Planning-Präzisierung vom 25.11.2026

Aufgrund des Dozentenfeedbacks wurden Kapazitätsvergleich, ein einzeiliges
Sprintziel und eine Pipeline-Übersicht ergänzt. Der ursprünglich abgegebene
Planning-Stand vom 15.11.2026 bleibt zeitlich ausgewiesen. Umfang und Prioritäten
bleiben unverändert. Die fachliche Abstimmung zu Helm, GHCR und Pipeline mit
Armin Dörzbach steht noch aus.

### Übernahme aus Sprint 1

Vor dem ersten Testlauf Interpreter, Abhängigkeiten und temporären Schreibpfad
prüfen und im Testprotokoll festhalten (P07.1). Status und Checklisten bei jedem
Story-Abschluss gemeinsam nachführen.

### Umfangsänderung vom 11.11.2026

P13 umfasst zusätzlich BPM-Bereiche wie `127–150`. Bestehende Einzelwerte und
mehrere Genres per Kommatrennung bleiben erhalten. Wegen Datenverträglichkeit,
Validierung und Tests steigt die vorläufige Schätzung von 3 auf 5 SP.
Die Story bleibt Could und dient als reale App-Änderung zur Pipeline-Erprobung.

## Epics, User Stories und Tasks

Tabelle 01: Epics und Sprintumfang.

| Epic | Jira | Umfang |
| --- | --- | --- |
| B – Automatisierte Tests und versionierte Images | SEM4-4 | P07, P13 |
| C – Kontrollierte Bereitstellung und Datenerhalt | SEM4-5 | P08 |

### User Story P07 – Tests mit versioniertem GHCR-Publish verbinden

**Jira:** [SEM4-10](https://lukas-saegesser.atlassian.net/browse/SEM4-10) · **Story Points:** 8 · **MoSCoW:** Must.

Als Entwickler möchte ich geprüfte Commit-Images automatisch veröffentlichen, damit deploybare Versionen eindeutig nachvollziehbar sind.

Akzeptanzkriterien:

- [x] Test-Vorabcheck für Interpreter, Abhängigkeiten und beschreibbaren Temp-Pfad ist dokumentiert.
- [x] pytest/HTTPX deckt die Antragsfälle einschliesslich Passwortprüfung und Uploadbegrenzung ab.
- [x] Publish erfolgt nur nach erfolgreichen Hauptbranch-Tests; Commit-Tag und Digest sind nachvollziehbar.
- [x] Drei erfolgreiche CI-/Publish-Läufe sind verlinkt.
- [x] Ein absichtlicher Testfehler verhindert die Veröffentlichung; negativer Nachweis ohne produktive Beeinträchtigung.

Tabelle 02: Tasks P07.

| Task | Beschreibung | Jira |
| --- | --- | --- |
| P07.1 | **Test-Vorabcheck und Abdeckung prüfen:** Interpreter, gepinnte Abhängigkeiten und beschreibbaren Temp-Pfad prüfen; A02 mit den 27 vorhandenen Tests abgleichen und nötige Upload-Grenzfälle ergänzen. | SEM4-36 |
| P07.2 | **Tests als Publish-Sperre verknüpfen:** GitHub-Workflow so erweitern, dass Publish nur nach erfolgreichen Tests und ausschliesslich für vertrauenswürdige Hauptbranch-Läufe erfolgt; minimale Berechtigungen und getrennte PR-Tests. | SEM4-37 |
| P07.3 | **Versionierte Images und drei Läufe nachweisen:** Commit-gekennzeichnete Images in GHCR veröffentlichen; Commit, Lauf, Image-Tag und Digest für drei erfolgreiche Durchläufe protokollieren. | SEM4-38 |
| P07.4 | **Fehlerfall und gesperrten Publish belegen:** Einen absichtlichen Testfehler in einem kontrollierten, publish-fähigen Testpfad auslösen und fehlende Veröffentlichung nachweisen; kein blosser PR-Lauf ohne Publish-Berechtigung. Fehler anschliessend zurücknehmen. | SEM4-39 |

### User Story P08 – Lokale Kubernetes- und Helm-Zielumgebung vorbereiten

**Jira:** [SEM4-11](https://lukas-saegesser.atlassian.net/browse/SEM4-11) · **Story Points:** 8 · **MoSCoW:** Must.

Als Betreiber möchte ich eine begründete lokale Zielumgebung, damit SetFlow reproduzierbar bereitgestellt werden kann.

Akzeptanzkriterien:

- [x] Cluster-Variante und Ressourcen sind begründet; Architektur und Wiederaufbau sind dokumentiert.
- [x] Helm-Chart parametrisiert Image, Konfiguration und persistente Daten; keine Secrets im Git.
- [x] Separater Projekt-Namespace und Kollisionsprüfung schützen den bestehenden Compose-Betrieb.
- [x] Isolierte Helm-Installation und Health-Prüfung sind protokolliert; Kubernetes-API bleibt privat.

Tabelle 03: Tasks P08.

| Task | Beschreibung | Jira |
| --- | --- | --- |
| P08.1 | **Zielumgebung und Ressourcen festlegen:** Lokale Cluster-Variante anhand vorhandener Hardware begründen; benötigte Ressourcen, Wiederaufbau und Trennung vom Compose-Betrieb dokumentieren. | SEM4-40 |
| P08.2 | **Helm-Chart erstellen und prüfen:** Image/Tag oder Digest, Konfiguration, Service und persistente Daten parametrieren; keine Secrets im Git; Chart mit lint und gerenderten Manifesten prüfen. | SEM4-41 |
| P08.3 | **Isolierte Installation vorbereiten:** Eigenen Namespace, Volumes und Ports vor Installation auf Kollisionen prüfen; synthetische Daten und begrenzte Zugriffe verwenden; Kubernetes-API nicht öffentlich freigeben. | SEM4-42 |
| P08.4 | **Installation und Health nachweisen:** Geprüftes Image in der isolierten Umgebung mit Helm installieren; Health und Persistenzkonfiguration kontrollieren, Installations-/Wiederaufbauschritte dokumentieren. | SEM4-43 |

### User Story P13 – App weiterentwickeln: Orange-Schwarz-Design und BPM-Bereiche über die CI-/Registry-Pipeline veröffentlichen

**Jira:** [SEM4-34](https://lukas-saegesser.atlassian.net/browse/SEM4-34) · **Story Points:** 5 · **MoSCoW:** Could.

Als Nutzer möchte ich eine lesbare Orange-Schwarz-Oberfläche und BPM-Bereiche für meine Sets, damit SetFlow besser bedienbar ist und die neue Pipeline mit einer echten App-Änderung geprüft wird.

Akzeptanzkriterien:

- [x] Orange-Schwarz-Design mit lesbaren Texten, Statusmeldungen und Fokuszuständen auf Desktop und Smartphone; SetFlow-Titelbild bleibt erhalten.
- [x] Einzelne BPM-Werte und aufsteigende Bereiche wie 127–150 lassen sich erfassen, speichern, bearbeiten und anzeigen; ungültige/umgekehrte Bereiche werden abgewiesen.
- [x] Bestehende Sets und BPM-Einzelwerte bleiben erhalten; mehrere Genres per Kommatrennung bleiben nutzbar.
- [x] Regressionstests prüfen BPM-Werte, Bereiche, ungültige Eingaben und bestehende Bedienabläufe.
- [x] Die reale App-Änderung durchläuft Tests, Build und GHCR-Publish; Commit, Lauf und Image-Digest sind dokumentiert.

Tabelle 04: Tasks P13.

| Task | Beschreibung | Jira |
| --- | --- | --- |
| P13.1 | **Orange-Schwarz-Oberfläche gestalten:** Vorhandenes SetFlow-Titelbild beibehalten; Farbschema, Lesbarkeit, Fokuszustände und mobile Bedienung prüfen. | SEM4-44 |
| P13.2 | **BPM-Einzelwert und Bereich ermöglichen:** Einzelwerte sowie Bereiche wie 127–150 erfassen, speichern, bearbeiten und anzeigen; aufsteigende Werte validieren und vorhandene Datensätze erhalten. Mehrere Genres per Komma bleiben nutzbar. | SEM4-45 |
| P13.3 | **Regression und Datenverträglichkeit prüfen:** Einzelwert, Bereich, umgekehrte/ungültige Eingabe und bestehende Datensätze testen; Upload, Wiedergabe und Freigabe weiter prüfen. | SEM4-46 |
| P13.4 | **App-Änderung über Pipeline veröffentlichen:** Tests, Build und GHCR-Publish mit der realen Änderung durchlaufen; Commit, Digest und Resultate dokumentieren. Prüfung der vollständigen Deploymentkette folgt in Sprint 3. | SEM4-47 |

### Reihenfolge und Abgrenzung

P07.1 → P07.2 → P07.3/P07.4. P08.1/P08.2 können parallel vorbereitet werden;
P08.4 verwendet ein geprüftes Image aus P07. P13 folgt den Must-Zielen P07/P08.
Der negative Publish-Nachweis muss denselben grundsätzlich publish-fähigen
Triggerpfad prüfen; ein ohnehin nicht veröffentlichender PR allein genügt nicht.

Tests und Helm-Installation verwenden eigene Daten, Namespaces, Volumes und Ports.
Der bisherige Compose-Betrieb bleibt erhalten. Lokaler Runner, automatisches
Deployment, Rollback und vollständiger Datenerhalt-/Restore-Nachweis folgen in
Sprint 3. Das Helm-Experiment ist noch kein produktives Deployment.

## Bewertung mit MoSCoW

Tabelle 05: Priorisierung.

| Umfang | Kategorie | Begründung |
| --- | --- | --- |
| P07 – Tests und GHCR-Publish | Must | Erfüllt den CI-/Image-Nachweis A02/A03. |
| P08 – Kubernetes und Helm | Must | Schafft die isolierte Grundlage für A04 und Sprint 3. |
| Ergänzende Pipeline-Übersicht | Should | Erleichtert das Verständnis nach Erfüllung der Pflichtnachweise. |
| P13 – Design und BPM-Bereiche | Could | Reale App-Weiterentwicklung zur Erprobung der neuen Pipeline. |
| Mitwirkendenkonten / automatisches Produktivdeployment | Won’t in Sprint 2 | P14 und vollständige CI/CD-Nachweise gehören zu Sprint 3. |

## Erwartetes Commitment und Definition of Done

- A02-Testfälle sind abgeglichen; nötige Ergänzungen und CI bestehen.
- Drei erfolgreiche GHCR-Veröffentlichungen sind mit Commit, Tag und Digest belegt.
- Ein kontrollierter Testfehler verhindert Publish nachvollziehbar.
- Ein geprüftes Image läuft per Helm in einer getrennten Zielumgebung; Health,
  Konfiguration und Wiederaufbau sind dokumentiert.
- Review und Retrospektive vergleichen Soll/Ist und bestimmen eine Massnahme für Sprint 3.
- P13 liefert nur bei verbleibender Kapazität Design-/BPM-Verbesserungen mit Pipeline-Nachweis.

Es gilt die gemeinsame [Definition of Done](../../Definition-of-Done.md).
Erreichter Mehrwert: **MLP**, [Release v0.2.0](Release-v0.2.0.md). Kommunikation erfolgt
über Teams; Nachrichtentexte werden nicht im Repository gesammelt.

## Sprint Review

**Status:** Review am 13.12.2026 abgeschlossen.
Technischer Nachweisstand: 10.12.2026. Sprintabschluss und Ergebnisse sind bestätigt;
die Teams-Abgabe folgt separat. Eine Dozierenden-Abnahme wird daraus nicht abgeleitet.

Tabelle 06: Review-Rahmen.

| Datum | Form | Git-Stand / Release |
| --- | --- | --- |
| 13.12.2026 | Abgeschlossenes Eigenreview auf Basis der technischen Nachweise | MLP `v0.2.0`; P13-App-Image aus `a9e1688` |

Tabelle 07: Soll-Ist-Vergleich.

| Story | Erwartetes Ergebnis | Ist / Akzeptanzkriterien | Nachweis |
| --- | --- | --- | --- |
| P07 / SEM4-10, 8 SP Must | Geprüfte GHCR-Images und Publish-Sperre | Erledigt. 29 Tests und Container-Test bestanden; drei echte Veröffentlichungen desselben Commits mit Tags/Digests belegt. Absichtlicher Testfehler sperrt Publish; kein neuer Image-Tag. Test-Vorabcheck aus Sprint 1 angewendet. | [P07-Prüfprotokoll](../../../Fachlich/Nachweise/2026-11-23-P07-tests-ghcr.md) |
| P08 / SEM4-11, 8 SP Must | Isolierte Kubernetes-/Helm-Installation | Erledigt. Eigener kind-Cluster und Namespace, separater PVC, P07-Image per Digest installiert. Lint, Server-Dry-Run, Health, Zugriffsprüfung und Helm-Test erfolgreich. Wiederaufbau dokumentiert. | [P08-Prüfung](../../../Fachlich/Nachweise/2026-12-09-P08-kubernetes-helm.md) |
| P13 / SEM4-34, 5 SP Could | Optionale Design-/BPM-Änderung über Pipeline | Erledigt. Orange-Schwarz-Design und BPM-Einzelwerte/-Bereiche umgesetzt. 45 Tests, Desktop-/Mobilansicht und Container-Test erfolgreich; bestehende Daten/Genres erhalten. Reale Änderung über CI und GHCR veröffentlicht. | [P13-Prüfung und Publish](../../../Fachlich/Nachweise/2026-12-10-P13-design-bpm.md) |

Alle drei Stories und zwölf Unteraufgaben wurden am 10.12.2026 in Jira als
«Erledigt» zurückgelesen. **16/16 SP Must und 5/5 SP Could sind umgesetzt.**

### Rückmeldungen und Folgeaufgaben

Zwischenfeedback von Corrado Parisi vom 12.12.2026: laufende Jira-Pflege,
identischer DoD-Block pro Story, Burndown-Screenshot, regelmässigere Commits und
Sprint 3 mit höchstens vier Wochen. Die Dokumentation wird entsprechend nachgeführt.

Armin Dörzbach lobte in der Woche vor dem Review die klare Repository-Struktur,
Formulierungen, Anforderungsmatrix und Bestandsaufnahme. Eine direkte gemeinsame
Prüfung von Helm, GHCR oder Pipeline fand nicht statt; das Feedback ist eine
positive Orientierung zum Projektstand und keine technische Abnahme.


Das Planning-Feedback des PM-Dozenten wurde am 25.11.2026 eingearbeitet:
Kapazitätsvergleich, kurzes Sprintziel und Pipeline-Abbildung. Das Zwischenfeedback vom 12.12. und Armins Rückmeldung sind oben erfasst.
Eine direkte fachliche Durchsicht der technischen Lösungen steht weiterhin aus.

Für Sprint 3 bleiben begrenzter lokaler Runner (P09), automatisiertes Deployment
mit Smoke-Test/Rollback (P10) sowie Datenerhalt und isolierter Restore (P11).
P14 ist optional. Vor einem App-Upgrade sind Sicherung, Schema-Verträglichkeit
und Rückfall zu prüfen: Die P08-Installation verwendet noch das geprüfte P07-Image.

### Burndown Chart

![Sprint-2-Burndown mit 21 erledigten und 0 ausstehenden Story Points](../../02_Bilder/2026-12-12-sprint2-burndown.png)

Quelle: [Jira Sprint 2](https://lukas-saegesser.atlassian.net/jira/software/projects/SEM4/boards/67/reports/burndown?sprint=333).

*Abbildung 02: Jira-Sprint-Burndown, bereitgestellter Stand vom 12.12.2026.*

Der Report weist 21 erledigte und 0 ausstehende Story Points aus. Die blaue
Linie sinkt zunächst und fällt gegen Sprintende auf null. Die verbundenen
Messpunkte belegen keinen gleichmässigen täglichen Arbeitsfortschritt.
Stories und Subtasks wurden gemäss Dozentenfeedback erst am Abschlusstag auf
«In Arbeit» und kurz danach auf «Erledigt» gesetzt. Die verspätete Statuspflege
wird in der Retro aufgegriffen; die Historie wird nicht rückdatiert.

### Ergebnis-Demo: tatsächliche Umsetzung

Ergänzung vom 14.12.2026 nach dem Review-Feedback: Die folgenden Screenshots
zeigen die umgesetzten Ergebnisse direkt. Die ursprünglichen Prüfprotokolle
bleiben die Detailnachweise; die Aufnahmen ergänzen das abgeschlossene Review.

![Erfolgreiche Tests, Containerprüfung und GHCR-Veröffentlichung](../../02_Bilder/2026-12-14-p07-pipeline-erfolgreich.png)

Quelle: [GitHub Actions, P07 – erfolgreicher Lauf](https://github.com/lusaegesser/semesterarbeit-4sem/actions/runs/45261648515), eigener Screenshot, bereitgestellt am 14.12.2026.

*Abbildung 03: Erfolgreiche Tests, Containerprüfung und GHCR-Veröffentlichung.*

Tests, Containerprüfung und Publish sind erfolgreich. Der Workflow zeigt Commit `f577beb` und den veröffentlichten Image-Digest.

![Absichtlicher Testfehler verhindert GHCR-Publish](../../02_Bilder/2026-12-14-p07-publish-gesperrt.png)

Quelle: [GitHub Actions, P07 – negativer Lauf](https://github.com/lusaegesser/semesterarbeit-4sem/actions/runs/45263101902), eigener Screenshot, bereitgestellt am 14.12.2026.

*Abbildung 04: Absichtlicher Testfehler verhindert GHCR-Publish.*

Der absichtliche Testfehler setzt den Lauf auf rot. Publish wird übersprungen; der grüne Kontrolljob bestätigt den fehlenden Versuchstag. Das ist das erwartete Ergebnis des Negativtests.

![Laufende Helm-Installation und erfolgreicher Health-Test](../../02_Bilder/2026-12-14-p08-helm-health.png)

Quelle: [Lokale P08-Umgebung – dokumentierter Prüfablauf](https://github.com/lusaegesser/semesterarbeit-4sem/blob/main/Fachlich/Betrieb/kubernetes-helm.md#health-und-datenerhalt), eigener Screenshot, bereitgestellt am 14.12.2026.

*Abbildung 05: Laufende Helm-Installation und erfolgreicher Health-Test.*

Die Aufnahme vom 14.12.2026 zeigt Release `setflow-p08` mit Status `deployed`, den App-Pod `1/1 Running`, den PVC `Bound` und den erneut erfolgreichen Helm-Test mit HTTP 200. Sie ergänzt den ursprünglichen Nachweis vom 09.12.; es wurde kein Upgrade ausgeführt.

![Orange-Schwarz-Oberfläche nach der Admin-Anmeldung](../../02_Bilder/2026-12-14-p13-oberflaeche.png)

Quelle: [SetFlow P13 – veröffentlichter Anwendungsstand](https://github.com/lusaegesser/semesterarbeit-4sem/tree/a9e1688bfcced68128b3aeb505cc7d69bf4215fb/Fachlich/Anwendung), eigener Screenshot, bereitgestellt am 14.12.2026.

*Abbildung 06: Orange-Schwarz-Oberfläche nach der Admin-Anmeldung.*

Die lokale Testansicht zeigt das Orange-Schwarz-Design mit SetFlow-Titelbild und angemeldetem Administrationsbereich.

![Erfassungsformular mit BPM-Einzelwert oder Bereich](../../02_Bilder/2026-12-14-p13-bpm-formular.png)

Quelle: [SetFlow P13 – veröffentlichter Anwendungsstand](https://github.com/lusaegesser/semesterarbeit-4sem/tree/a9e1688bfcced68128b3aeb505cc7d69bf4215fb/Fachlich/Anwendung), eigener Screenshot, bereitgestellt am 14.12.2026.

*Abbildung 07: Erfassungsformular mit BPM-Einzelwert oder Bereich.*

Das Formular bietet einen BPM-Einzelwert oder einen aufsteigenden Bereich und mehrere kommagetrennte Genres an.

![Gespeichertes Testset mit 128–152 BPM](../../02_Bilder/2026-12-14-p13-bpm-bereich.png)

Quelle: [SetFlow P13 – veröffentlichter Anwendungsstand](https://github.com/lusaegesser/semesterarbeit-4sem/tree/a9e1688bfcced68128b3aeb505cc7d69bf4215fb/Fachlich/Anwendung), eigener Screenshot, bereitgestellt am 14.12.2026.

*Abbildung 08: Gespeichertes Testset mit 128–152 BPM.*

Das gespeicherte Bereich-Testset zeigt `128–152 BPM` sowie `House, Techno`. Die Aufnahme stammt aus der isolierten lokalen Testansicht vom 14.12.2026; diese Version wurde nicht in P08 oder produktiv ausgerollt.

### Reflexion und Learnings

Die Must-Ziele wurden vollständig erfüllt; zusätzlich konnte die Could-Story
als echte Pipeline-Erprobung veröffentlicht werden. Die Testsuite wuchs von
27 Fällen nach Sprint 1 auf 29 in P07 und 45 in P13. Erfolgreiche Veröffentlichung
und tatsächlich laufende Version sind getrennt nachgewiesen: Die neue
Design-/BPM-Version wurde nicht produktiv oder in P08 ausgerollt.

Die geschätzt doppelte Zeit und das Ergebnis von 21 SP gegenüber 12 SP in
Sprint 1 stützen die Umfangsentscheidung im Rückblick. Ohne erfasste Stunden
lässt sich daraus keine tatsächliche Arbeitsgeschwindigkeit oder SP-Stunden-
Umrechnung ableiten. Die Testfälle allein messen keine vollständige Coverage.

### Verbesserungsideen für kommende Sprints

Den Test-Vorabcheck um einen Deployment-Vorabcheck erweitern: Zielkontext,
Namespace, Rechte, Image-Digest, gerenderte Konfiguration und Rückfallplan prüfen.
Zahlenwerte und unabhängige CI-Kontrolljobs bereits vor dem ersten Lauf testen.

### Gesamtbeurteilung des Sprints

**Technisches Sprintziel erreicht: 3/3 Stories und 21/21 SP erledigt.** Getestete
Images liegen in GHCR; ein geprüftes Image läuft isoliert per Helm. Die neue
App-Version hat die CI-/Registry-Pipeline erfolgreich durchlaufen. Produktiver
Betrieb und dessen Daten blieben unberührt. Review und Retro sind abgeschlossen;
Sprint 2 wurde am 13.12.2026 geschlossen. Die Teams-Abgabe folgt separat.

## Sprint Retrospektive

**Status:** Retrospektive am 13.12.2026 abgeschlossen. Die Massnahmen für Sprint 3
sind übernommen; Grundlage sind die Sprint-Nachweise und das Dozentenfeedback.

![Starfish-Retrospektive zu Sprint 2: Beginnen, Mehr davon, Beibehalten, Weniger davon und Stoppen](../../02_Bilder/2026-12-12-sprint2-starfish.png)

Quelle: Eigenerstellung mit [Codex](https://openai.com/codex/), programmatisch auf Basis der Sprint-Nachweise.

*Abbildung 09: Starfish-Retrospektive zu Sprint 2 mit abgeleiteten Verbesserungsvorschlägen.*

### Was lief gut

- Der Test-Vorabcheck aus Sprint 1 wurde angewendet und wiederverwendbar umgesetzt.
- Drei echte Veröffentlichungen und der kontrollierte Fehlerlauf belegen die
  Publish-Sperre; Commit, Image und Digest bleiben nachvollziehbar.
- Eigener Cluster, Namespace und PVC ermöglichten die Helm-Prüfung ohne Eingriff
  in den Produktivbetrieb.
- P13 prüfte die Pipeline mit einer nutzbaren App-Änderung; Datenverträglichkeit
  und Sicherungsfehler sind mit synthetischen Alt-Daten getestet.

### Was lief weniger gut

- Stories und Subtasks wurden erst am Abschlusstag auf «In Arbeit» gesetzt.
  Zwischenstände waren damit in Jira kaum sichtbar.
- Zwischen 25.11. und 09.12. wurde kein neuer Commit veröffentlicht. Dadurch
  waren Entwicklung und Fortschritt über längere Zeit nicht nachvollziehbar.
  Ob lokal gearbeitet wurde, lässt sich daraus nicht ableiten.
- P13 war in Jira bereits erledigt, während die veröffentlichte Sprint-Dokumentation
  noch offene AK und eine leere Ergebniszeile zeigte. Der lokale Review-Entwurf
  war noch nicht integriert.


- Der erste P07-Kontrolljob scheiterte am geerbten Arbeitsordner ohne Checkout;
  die Korrektur nutzte einen verfügbaren Temp-Pfad, danach gelang der Gegenversuch.
- Helm renderte das Uploadlimit zunächst als `1e+09`; die App erwartete eine
  Ganzzahl. Eine explizite Konvertierung korrigierte den Startfehler.
- Das erste Planning liess Kapazität offen und bündelte Optionales im Sprintziel;
  Kapazitätsbegründung und Visualisierung wurden erst nach Feedback ergänzt.

### Verbesserungsideen

Tabelle 08: Vereinbarte Massnahmen für Sprint 3.

| Beobachtung | Massnahme | Verantwortlich | Termin | Jira |
| --- | --- | --- | --- | --- |
| Statuswechsel erst am Abschlusstag | Story und aktiven Subtask direkt bei Arbeitsbeginn auf «In Arbeit» setzen; nach jeder Arbeitssitzung prüfen | Lukas Sägesser | Ab Sprint 3 | Alle Sprint-3-Stories |
| Lange Commit-Pause | Nach jeder Arbeitssitzung geprüfte, fachlich sinnvolle Zwischenstände committen; keine künstlichen Leeränderungen | Lukas Sägesser | Ab Sprint 3 | Alle Sprint-3-Stories |
| Unterschiedlicher Stand in Jira und README | AK, DoD und Soll-Ist vor «Erledigt» gemeinsam nachführen | Lukas Sägesser | Bei jedem Story-Abschluss | Gemeinsame DoD |
| CI-/Helm-Startfehler durch Umgebung und Typen | Deployment-Vorabcheck und negative Werteprüfungen vor Installation dokumentieren | Lukas Sägesser | Vor erstem Deployment in Sprint 3 | P09/P10, SEM4-12/SEM4-13 |
| P13 erweitert das SQLite-Schema | Upgrade, Sicherung und Rückfall mit Alt-Daten isoliert prüfen; Image-Rollback und Datenrestore getrennt bewerten | Lukas Sägesser | Vor Upgrade-/Rollback-Nachweis | P10/P11, SEM4-13/SEM4-14 |
| Kapazitätsdarstellung musste nachgebessert werden | Sprint-3-Planning mit Vergleichswerten und verfügbarer Kapazität begründen; Could getrennt halten | Lukas Sägesser | Sprint-3-Planning | P12, SEM4-15 |

### Fazit

Isolation, wiederholbare Tests und konkrete Artefaktnachweise werden beibehalten.
Für Sprint 3 vom 14.12.2026 bis 10.01.2027 liegt der Schwerpunkt auf kontrollierter Auslieferung und einem
geprüften Rückfall. Die vorgeschlagenen Massnahmen werden beim Sprint-3-Planning konkretisiert.

## Abbildungsverzeichnis

- Abbildung 01: Geplanter Ablauf von CI/Registry (P07) und isolierter Helm-Installation (P08).
- Abbildung 02: Jira-Sprint-Burndown, Stand 12.12.2026.
- Abbildung 03: Erfolgreiche Tests, Containerprüfung und GHCR-Veröffentlichung.
- Abbildung 04: Absichtlicher Testfehler verhindert GHCR-Publish.
- Abbildung 05: Laufende Helm-Installation und erfolgreicher Health-Test.
- Abbildung 06: Orange-Schwarz-Oberfläche nach der Admin-Anmeldung.
- Abbildung 07: Erfassungsformular mit BPM-Einzelwert oder Bereich.
- Abbildung 08: Gespeichertes Testset mit 128–152 BPM.
- Abbildung 09: Starfish-Retrospektive zu Sprint 2 mit abgeleiteten Verbesserungsvorschlägen.

## Tabellenverzeichnis

- Tabelle 01: Epics und Sprintumfang.
- Tabelle 02: Tasks P07.
- Tabelle 03: Tasks P08.
- Tabelle 04: Tasks P13.
- Tabelle 05: Priorisierung.
- Tabelle 06: Review-Rahmen.
- Tabelle 07: Soll-Ist-Vergleich.
- Tabelle 08: Vereinbarte Massnahmen für Sprint 3.

## Weitere Unterlagen

[Backlog](../../Backlog.md) · [Jira-Zuordnung](../../Jira-Abbildung.md)
