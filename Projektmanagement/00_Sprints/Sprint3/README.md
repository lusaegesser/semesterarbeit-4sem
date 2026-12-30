# Sprint 3

[Jira-Board](https://lukas-saegesser.atlassian.net/jira/software/projects/SEM4/boards/67/backlog) · [Projektmanagement](../../README.md)

## Inhaltsverzeichnis

- [Sprint Planning](#sprint-planning)
- [Epics, User Stories und Tasks](#epics-user-stories-und-tasks)
- [Bewertung mit MoSCoW](#bewertung-mit-moscow)
- [Erwartetes Commitment und Definition of Done](#erwartetes-commitment-und-definition-of-done)
- [Sprint Review](#sprint-review)
- [Sprint Retrospektive](#sprint-retrospektive)

## Sprint Planning

**Thema:** Geschützte Auslieferung, Rückfall und Datenerhalt.\
**Zeitraum:** 14.12.2026–10.01.2027 (vier Wochen).\
**Planning-Stand:** 14.12.2026; geprüft und abgeschlossen, noch nicht abgegeben.\
**Sprintstatus:** In Jira aktiv seit 14.12.2026; am 18.12.2026 verifiziert.\
**Verantwortlich:** Lukas Sägesser.\
**Projektmanagementdozent:** Corrado Parisi. **Fachdozent:** Armin Dörzbach.

### Sprint Goal

**Geprüfte SetFlow-Versionen werden geschützt per Helm ausgeliefert; Smoke-Test, Rollback, Datenerhalt und isolierter Restore sind nachgewiesen.**

### Ausgangslage und Abgrenzung

Sprint 2 ist abgeschlossen: 21 SP, GHCR-Publish mit Testsperre, isolierte
kind-/Helm-Umgebung und App-Weiterentwicklung mit 45 Tests. Das MLP ist als
`v0.2.0` veröffentlicht. Zu Sprintbeginn verwendete die P08-Installation noch
das geprüfte P07-Image. Der aktuelle P13-Auslieferungsstand ist unter P10 und
im laufenden Review nachgewiesen.

Sprint 3 ergänzt die geschützte Deploymentkette und die Datenprüfungen A04–A07.
Der bestehende Compose-Betrieb bleibt ausserhalb der Testumgebung. Verwendet
werden synthetische Daten, begrenzte Zugänge und getrennte Volumes/Namespaces.
Die direkte technische Rückmeldung von Armin Dörzbach steht noch aus und wird
frühzeitig eingeholt; sein bisheriges Strukturfeedback ist keine technische Abnahme.

### Übersicht der geplanten Lösung

![Geplante Deploymentkette mit geschütztem lokalem Runner, Helm, Smoke-Test, Rollback und isoliertem Restore](../../02_Bilder/2026-12-13-sprint3-pipeline.png)

Quelle: Eigenerstellung mit [Codex](https://openai.com/codex/), programmatisch auf Basis der Sprintplanung.

*Abbildung 01: Geplante CI/CD-Kette und Prüfungen in Sprint 3; noch kein Umsetzungsnachweis.*

### Kapazität, Schätzung und Commitment

Sprint 1 erreichte **12 SP**, Sprint 2 **21 SP**, davon 16 SP Must und 5 SP Could.
Für Sprint 3 sind **5–6 Stunden pro Woche**, insgesamt **20–24 Stunden** über
vier Wochen eingeplant. Dies ist die bestätigte Schätzung für den Zeitraum
inklusive Ferien und Feiertagen, keine gemessene Arbeitszeit.

**Commitment: 26 SP Must** (21 SP Technik und 5 SP begleitender Abschluss).
Das sind rund **24 % mehr als die erreichten 21 SP in Sprint 2**. Die Projektleitung
schätzt den Umfang mit der verfügbaren Zeit und der vorhandenen Helm-/GHCR-Basis
als umsetzbar ein. Für Sprint 2 fehlen gemessene Stunden; eine belastbare
SP-Stunden-Umrechnung lässt sich daraus nicht ableiten. Runner-Schutz, Upgrade
und Restore bleiben Unsicherheiten; Fortschritt und Restkapazität werden
wöchentlich geprüft. Bei Engpässen entfällt zuerst P14.

**Optional: 8 SP Could** für P14, insgesamt höchstens 34 SP. Diese 34 SP sind
kein Commitment. P14 beginnt erst nach den Must-Zielen und einer erneuten
Kapazitätsprüfung. Bei Engpässen bleibt P14 offen; Pflichtnachweise, Review und
Retro haben Vorrang. Tasks sind in den Story Points enthalten und werden nicht
zusätzlich geschätzt. Story Points werden nicht in feste Stunden umgerechnet.

### Übernahme aus der Retrospektive von Sprint 2

- Story und aktiven Subtask bei Arbeitsbeginn auf «In Arbeit» setzen; nach jeder Sitzung aktualisieren.
- Geprüfte, sinnvolle Zwischenstände regelmässig committen; AK, DoD und Doku vor «Erledigt» abgleichen.
- Vor Deployment Zielkontext, Namespace, Rechte, Image-Digest, Konfiguration und Rückfall prüfen.
- Vor dem P13-Upgrade Sicherung und Schema-Verträglichkeit prüfen; Image-Rollback und Datenrestore trennen.

### Terminrahmen

Die technische Umsetzung und der dokumentierte Sprintabschluss sind bis
10.01.2027 geplant. Der äussere Antragstermin 21.01.2027 wird damit vorgezogen.
Vom 11.–27.01.2027 folgen Endredaktion und endgültige Abgabe/Präsentation;
das ist kein verlängerter Sprint. P12 liefert bis Sprintende die vorbereiteten
Unterlagen und den MMP-Nachweis, keine vorweggenommene Schlussabgabe.

## Epics, User Stories und Tasks

Tabelle 01: Sprintumfang und Priorität.

| Plan-ID | Jira | Story | Story Points | MoSCoW |
| --- | --- | --- | ---: | --- |
| P09 | [SEM4-12](https://lukas-saegesser.atlassian.net/browse/SEM4-12) | Lokalen Deployment-Runner begrenzen | 5 | Must |
| P10 | [SEM4-13](https://lukas-saegesser.atlassian.net/browse/SEM4-13) | Deployments mit Smoke-Test und Rollback nachweisen | 8 | Must |
| P11 | [SEM4-14](https://lukas-saegesser.atlassian.net/browse/SEM4-14) | Datenerhalt und isolierten Restore nachweisen | 8 | Must |
| P12 | [SEM4-15](https://lukas-saegesser.atlassian.net/browse/SEM4-15) | MMP und Abschlussunterlagen vorbereiten | 5 | Must |
| P14 | [SEM4-35](https://lukas-saegesser.atlassian.net/browse/SEM4-35) | App weiterentwickeln: Mitwirkendenkonten über die vollständige CI/CD-Pipeline ausliefern | 8 | Could |

P09–P11 und P14 gehören zu Epic C (SEM4-5), P12 zu Epic A (SEM4-3).

### User Story P09 – Lokalen Deployment-Runner begrenzen

**Jira:** SEM4-12 · **Story Points:** 5 · **MoSCoW:** Must.

Als Betreiber möchte ich nur vertrauenswürdige Deployments zulassen, damit Runner und Cluster geschützt bleiben.

Akzeptanzkriterien:

- [x] Nur geschützte Hauptbranch-Deployment-Jobs laufen lokal; keine Pull-Request-Jobs.
- [x] Kubernetes-Rechte sind auf den Projekt-Namespace begrenzt und nachvollziehbar geprüft.
- [x] Secrets und Runner-Betrieb sind geschützt dokumentiert; öffentliche API-Freigabe ist nicht erforderlich.
- [x] Tarif-/Branchschutzgrenzen sind geprüft und wirksame Umsetzung belegt.

Tabelle 02: Tasks P09.

| Task | Beschreibung | Jira |
| --- | --- | --- |
| P09.1 | **Runner-Grenzen und Schutzregeln festlegen:** GitHub-Tarif, Branch-/Environment-Schutz und tatsächlich wirksame Zulassungsregeln prüfen. Ausführungsgrenze für den lokalen Runner, getrennte Arbeitsumgebung und erlaubte Hauptbranch-Deployment-Jobs festlegen; keine PR-Jobs oder Zugriffe auf produktive Daten. | [SEM4-48](https://lukas-saegesser.atlassian.net/browse/SEM4-48) |
| P09.2 | **Namespace-Rechte und Zugangsdaten begrenzen:** Eigene Deployment-Identität mit minimal nötigen Rechten im Projekt-Namespace vorbereiten. Clusterweite Einrichtung separat ausführen; erlaubte und verweigerte Zugriffe mit der Deployment-Identität prüfen. Secrets und Kubeconfig ausserhalb des Git verwalten. | [SEM4-49](https://lukas-saegesser.atlassian.net/browse/SEM4-49) |
| P09.3 | **Lokalen Deployment-Runner isoliert einrichten:** Runner für vertrauenswürdige Deployment-Jobs in einer getrennten Arbeitsumgebung konfigurieren. Tests und Build bleiben auf GitHub-gehosteten Runnern; Zugang zur privaten Kubernetes-API sowie Start, Stopp und Bereinigung dokumentieren. | [SEM4-50](https://lukas-saegesser.atlassian.net/browse/SEM4-50) |
| P09.4 | **Schutz mit Negativfällen nachweisen:** Nachweisen, dass Pull Requests und nicht zugelassene Branches keinen lokalen Deployment-Job erhalten und Namespace-Grenzen wirksam sind. Keine fremden Beiträge lokal ausführen. Konfiguration, sichere Prüfungen und verbleibende Grenzen mit Git-Stand dokumentieren. | [SEM4-51](https://lukas-saegesser.atlassian.net/browse/SEM4-51) |

Ergebnis 18.12.2026: Alle vier P09-Unteraufgaben umgesetzt und geprüft.
Geschütztes privates Steuerrepository, einmaliger lokaler Runner und positive/
negative Jobzulassung nachgewiesen; 18 Rechtefälle und API-/PodSecurity-Prüfungen
bestanden. [Abschlussnachweis](../../../Fachlich/Nachweise/2026-12-18-P09-runner-abschluss.md).
Runner nach Prüfung entfernt; App-Deployments folgen P10.

### User Story P10 – Deployments mit Smoke-Test und Rollback nachweisen

**Jira:** SEM4-13 · **Story Points:** 8 · **MoSCoW:** Must.

Als Betreiber möchte ich geprüfte Releases und einen Rückfall, damit Änderungen kontrolliert ausgeliefert werden.

Akzeptanzkriterien:

- [x] Drei aufeinanderfolgende Helm-Deployments verwenden geprüfte Images und bestehen automatischen /health-Smoke-Test.
- [x] Commit, Image-Digest, Helm-Revision und Ergebnis jedes Laufs sind verlinkt.
- [x] Eine frühere Version wird per Helm-Rollback wiederhergestellt und erfolgreich geprüft.
- [x] Fehlerreaktion und Rückfall sind dokumentiert; Produktionsdaten bleiben geschützt.

Tabelle 03: Tasks P10.

| Task | Beschreibung | Jira |
| --- | --- | --- |
| P10.1 | **Deployment mit geprüfter Image-Referenz verbinden:** Geschützten Deployment-Job an erfolgreiche Tests, Containerprüfung und GHCR-Publish anbinden. Exakt den geprüften Image-Digest an Helm übergeben; keine unabhängige Neuauflösung eines veränderlichen Tags. Parallele Deployments begrenzen. | [SEM4-52](https://lukas-saegesser.atlassian.net/browse/SEM4-52) |
| P10.2 | **Deployment-Vorabcheck und Upgrade prüfen:** Kube-Kontext, Namespace, Rechte, Erreichbarkeit, Image-Digest und gerenderte Konfiguration vor Installation prüfen. Vor dem P13-Upgrade synthetische Bestandsdaten sichern sowie additive Schemaänderung und Rückfallgrenzen beachten; Produktivbetrieb ausnehmen. | [SEM4-53](https://lukas-saegesser.atlassian.net/browse/SEM4-53) |
| P10.3 | **Drei aufeinanderfolgende Deployments belegen:** Drei erfolgreiche Helm-Deployments über den geschützten Workflow mit automatischem /health-Smoke-Test durchführen. Je Lauf Commit, CI-URL, Image-Digest, Helm-Revision und Ergebnis sichern; Fehler und Wiederholungen transparent ausweisen. | [SEM4-54](https://lukas-saegesser.atlassian.net/browse/SEM4-54) |
| P10.4 | **Helm-Rollback und Fehlerreaktion prüfen:** Auf eine bekannte gesunde Helm-Revision zurückrollen und Health/Funktion prüfen. Fehlerreaktion und Abbruchkriterien dokumentieren; Image-Rollback und notwendigen Datenrestore getrennt behandeln. Keine produktiven Daten ändern. | [SEM4-55](https://lukas-saegesser.atlassian.net/browse/SEM4-55) |

Ergebnis 22.12.2026: Alle vier P10-Unteraufgaben umgesetzt und geprüft.
Drei geschützte Helm-Upgrades mit automatischem Health-Test, expliziter
Versionsrückfall und automatische Fehlerreaktion nachgewiesen.
[Abschlussprotokoll](../../../Fachlich/Nachweise/2026-12-22-P10-deployments-rollback.md).
Die isolierte Zielumgebung steht gesund auf P13, Revision 9; produktiver
Compose-Betrieb und Daten bleiben unverändert.

### User Story P11 – Datenerhalt und isolierten Restore nachweisen

**Jira:** SEM4-14 · **Story Points:** 8 · **MoSCoW:** Must.

Als Nutzer möchte ich meine Sets und Freigaben behalten, damit Pod-Wechsel und Wiederherstellung keine Daten verlieren.

Akzeptanzkriterien:

- [x] Testset, synthetische Audiodatei, Kommentar und Freigabelink bleiben nach Pod-Ersatz erhalten.
- [x] Sicherung wird geprüft und in getrenntem Namespace/Volume wiederhergestellt.
- [x] DB-Integrität, Datensatzanzahlen und Audio-SHA-256 stimmen mit der Sicherung überein.
- [x] Nachweis und Rückfallplan sind dokumentiert; keine privaten Daten oder Backup-Archive im Git.

Tabelle 04: Tasks P11.

| Task | Beschreibung | Jira |
| --- | --- | --- |
| P11.1 | **Synthetischen Datenbestand und Vergleich erfassen:** Testset, synthetische Audiodatei, Kommentar und Freigabelink in der isolierten Helm-Umgebung erstellen. DB-Integrität, relevante Datensatzanzahlen, Funktionsprüfung und Audio-SHA-256 als Ausgangsstand erfassen; keine privaten Medien nutzen. | [SEM4-56](https://lukas-saegesser.atlassian.net/browse/SEM4-56) |
| P11.2 | **Datenerhalt nach Pod-Ersatz prüfen:** App-Pod kontrolliert ersetzen und Wiederanbindung des bestehenden PVC prüfen. Set, Audio, Kommentar und Freigabelink erneut prüfen und mit dem Ausgangsstand vergleichen; PVC und Namespace nicht löschen. | [SEM4-57](https://lukas-saegesser.atlassian.net/browse/SEM4-57) |
| P11.3 | **Konsistente Sicherung vorbereiten und prüfen:** Datenbank und Uploads konsistent sichern, bei Bedarf Schreibzugriffe stoppen. Inhalt und Lesbarkeit prüfen, Wiederherstellungsschritte dokumentieren und Sicherung ausserhalb des Repositorys ablegen; keine Archive oder Zugangsdaten committen. | [SEM4-58](https://lukas-saegesser.atlassian.net/browse/SEM4-58) |
| P11.4 | **Restore in separater Umgebung vergleichen:** Sicherung in getrenntem Namespace und eigenem Volume wiederherstellen. SQLite-Integrität, Datensatzanzahlen, Audio-SHA-256 und Funktionsfähigkeit gegen die Sicherung prüfen; Ergebnis, Grenzen und sichere Bereinigung dokumentieren. | [SEM4-59](https://lukas-saegesser.atlassian.net/browse/SEM4-59) |

Ergebnis 26.12.2026: Alle vier P11-Unteraufgaben umgesetzt und geprüft.
Zwei synthetische Sets, Audio, Kommentare und Freigaben überstehen Pod-Ersatz.
Sicherung auf neuem PVC/PV wiederhergestellt; Daten und Funktionen identisch,
Schreibprobe auf die Kopie begrenzt. Restore-Metadatenfehler korrigiert und
mit Regressionstest abgesichert. [Prüfprotokoll](../../../Fachlich/Nachweise/2026-12-26-P11-pod-restore.md).

### User Story P12 – MMP und Abschlussunterlagen vorbereiten

**Jira:** SEM4-15 · **Story Points:** 5 · **MoSCoW:** Must.

Als Projektverantwortlicher möchte ich Zielerreichung und Erkenntnisse nachvollziehbar abschliessen, damit die Arbeit beurteilt werden kann.

Akzeptanzkriterien:

- [ ] Sprint-3-Planning, Review, Release und Retro werden nach tatsächlicher Durchführung nachgeführt; Sprint 2 ist abgeschlossen.
- [ ] Soll/Ist aller Antragsziele, Testnachweise, Betrieb, Wiederaufbau und Risiken sind nachvollziehbar dokumentiert; Screenshots zeigen die tatsächlichen Ergebnisse direkt im Sprint Review.
- [ ] Vollständiger Dokumentationsentwurf und Präsentationsgliederung sind bis 10.01.2027 vorbereitet; Abgabeform, Quellen und erforderliche Hilfsmitteldeklaration sind nach gültigen Schulvorgaben geprüft.
- [ ] Aktueller öffentlicher Dateistand und Release-Inhalte sind geprüft; keine Secrets, privaten Medien oder Betriebsdaten werden veröffentlicht.

Tabelle 05: Tasks P12.

| Task | Beschreibung | Jira |
| --- | --- | --- |
| P12.1 | **Antragsziele und fachliche Rückmeldung abgleichen:** Soll/Ist aller Antragsziele anhand der Prüfprotokolle nachführen; offene technische Rückmeldung zu Helm, GHCR und Pipeline bei Armin Dörzbach einholen beziehungsweise transparent offen ausweisen. Risiken und Betriebsanleitungen abgleichen. | [SEM4-60](https://lukas-saegesser.atlassian.net/browse/SEM4-60) |
| P12.2 | **MMP-Demo und Übergabe vorbereiten:** Reproduzierbare Demo für geschützte Deployments, Smoke-Test, Rollback, Pod-Datenerhalt und Restore zusammenstellen. Versionen, Voraussetzungen, Nachweise und Wiederaufbau dokumentieren; tatsächliche Ergebnisse mit beschrifteten Screenshots und Quellen direkt im Sprint Review zeigen. Vorleistungen klar zuordnen. | [SEM4-61](https://lukas-saegesser.atlassian.net/browse/SEM4-61) |
| P12.3 | **Sprint-3-Abschluss und MMP-Release dokumentieren:** Am tatsächlichen Sprintende Soll/Ist, Jira-Burndown, Review und Retro mit realen Ergebnissen abschliessen. MMP-Release v0.3.0 nach erfüllter DoD und ausdrücklichem Release-Auftrag vorbereiten; keine geplanten Prüfungen als bestanden ausweisen. | [SEM4-62](https://lukas-saegesser.atlassian.net/browse/SEM4-62) |
| P12.4 | **Abschlussunterlagen für Januar bereitstellen:** Bis 10.01. vollständigen Dokumentationsentwurf und Präsentationsgliederung vorbereiten; Quellen, Hilfsmitteldeklaration, Abgabeform und aktuellen öffentlichen Release-Dateistand prüfen. Endredaktion und endgültige Abgabe bis 27.01. liegen ausserhalb des Sprints. | [SEM4-63](https://lukas-saegesser.atlassian.net/browse/SEM4-63) |

Teilstand 30.12.2026: P12 bleibt **in Arbeit**. Diese Etappe umfasst P12.1 und
die Vorbereitung von P12.2, keine Vorwegnahme des Sprintabschlusses.
P12.1 ist abgeglichen; P12.2 bleibt wegen fehlender echter Ergebnis-Screenshots
in Arbeit. P12.3 und P12.4 bleiben offen und unbegonnen.
[Soll/Ist und Rückmeldungen](../../../Fachlich/Nachweise/2026-12-30-P12-soll-ist.md) ·
[MMP-Demo und Übergabe](MMP-Demo.md).

### User Story P14 – App weiterentwickeln: Mitwirkendenkonten über die vollständige CI/CD-Pipeline ausliefern

**Jira:** SEM4-35 · **Story Points:** 8 · **MoSCoW:** Could.

Als Betreiber möchte ich persönliche Mitwirkendenkonten über die vollständige Pipeline ausliefern, damit die Weiterentwicklung von der Codeänderung bis zum laufenden Dienst nachvollziehbar geprüft wird.

Akzeptanzkriterien:

- [ ] Drei persönliche Konten können administrativ angelegt werden; keine öffentliche Registrierung.
- [ ] Mitwirkende können eigene Sets hochladen, bearbeiten, löschen und mit widerrufbaren Links freigeben.
- [ ] Sets anderer Konten können ohne Freigabe weder eingesehen noch verändert werden; das Administratorkonto kann alle Sets verwalten.
- [ ] Passwörter werden sicher gehasht gespeichert; Tests prüfen Anmeldung, Eigentumsrechte und Freigaben.
- [ ] Bestehende Sets bleiben bei der Datenmodelländerung erhalten; Sicherung und Migration sind geprüft.
- [ ] Tests, Image-Publish, Helm-Deployment und Smoke-Test durchlaufen die vollständige Pipeline; Commit, Digest und Helm-Revision sind nachvollziehbar.
- [ ] Datenerhalt und Rückfall auf die vorherige Version sind mit der Datenmodelländerung isoliert geprüft; Helm-Rollback und nötiger Datenrückfall sind getrennt beschrieben.

Tabelle 06: Tasks P14.

| Task | Beschreibung | Jira |
| --- | --- | --- |
| P14.1 | **Persönliche Konten und Rollen ergänzen:** Drei administrativ angelegte Mitwirkendenkonten ohne öffentliche Registrierung ermöglichen. Anmeldung, sicher gehashte Passwörter und Administratorrolle implementieren; keine echten Zugangsdaten ins Git übernehmen. | [SEM4-64](https://lukas-saegesser.atlassian.net/browse/SEM4-64) |
| P14.2 | **Eigene Sets und widerrufbare Freigaben ermöglichen:** Eigentumsrechte für Upload, Bearbeiten, Löschen und Freigabe durchsetzen. Fremde Sets ohne Freigabe sperren, Administratorzugriff erhalten und widerrufbare Links prüfen. | [SEM4-65](https://lukas-saegesser.atlassian.net/browse/SEM4-65) |
| P14.3 | **Migration und Rechte mit Tests absichern:** Bestehende Sets mit dokumentierter Zuordnung erhalten; Sicherung und Datenmigration isoliert prüfen. Regressionen für Anmeldung, Zugriff auf fremde Sets, CRUD und Freigabe/Widerruf ergänzen; Datenrückfall separat prüfen. | [SEM4-66](https://lukas-saegesser.atlassian.net/browse/SEM4-66) |
| P14.4 | **Weiterentwicklung durch die gesamte Pipeline ausliefern:** Nur nach den Must-Zielen und Kapazitätsfreigabe: reale Änderung durch Tests, GHCR-Publish, Helm-Deployment und Smoke-Test führen. Commit, Digest und Revision dokumentieren; Datenerhalt, Image-Rollback und ggf. Datenrestore isoliert nachweisen. | [SEM4-67](https://lukas-saegesser.atlassian.net/browse/SEM4-67) |

### Reihenfolge und geplante Prüfpunkte

Tabelle 07: Arbeitsfolge ohne zusätzliche Sprintgrenzen.

| Zeitraum | Schwerpunkt | Prüfpunkt |
| --- | --- | --- |
| 14.–20.12. | P09; P10 vorbereiten | Runner-Zulassung und Namespace-Rechte geprüft; Rückmeldung bei Armin angefragt |
| 21.–27.12. | P10 nach P09 | Geschützte Deployments, Smoke-Test und Rollback; Feiertagskapazität beachten |
| 28.12.–03.01. | P11 nach P10 | Pod-Ersatz und isolierter Restore mit Datenvergleich |
| 04.–10.01. | Pflichtnachweise abschliessen, P12; P14 nur bei Kapazität | MMP-Demo, Review/Retro und Release-Vorbereitung |

Die Zeitfenster sind Planungsannahmen. P12 begleitet alle Wochen; Nachweise
werden jeweils beim Arbeitsfortschritt ergänzt. P09 → P10 → P11 bilden die
technische Abhängigkeit. P14 folgt den Must-Zielen und nutzt die fertige
Deploymentkette für eine reale App-Änderung einschliesslich Datenmigration.

## Bewertung mit MoSCoW

Tabelle 08: Priorisierung und Abgrenzung.

| Umfang | Kategorie | Begründung |
| --- | --- | --- |
| P09–P11 | Must | Geschützter Runner, Deployments/Rollback, Datenerhalt und Restore aus dem Antrag |
| P12 | Must | Nachvollziehbarer MMP-Abschluss und vorbereitete Abschlussunterlagen |
| Ergänzende Übersicht für die Demonstration | Should | Verständlichkeit verbessern, sobald die Pflichtnachweise stehen; in P12 enthalten |
| P14 – Mitwirkendenkonten | Could | App-Weiterentwicklung als zusätzlicher Test der vollständigen CI/CD-Kette |
| Öffentliche Registrierung, öffentliche Kubernetes-API, automatischer Umbau des Compose-Produktivbetriebs | Won’t in Sprint 3 | Ausserhalb des geplanten Nachweises |

### Geplante visuelle Ergebnisnachweise

Gemäss Review-Feedback zu Sprint 2 werden die tatsächlichen Ergebnisse direkt
im Sprint-3-Review gezeigt und zusätzlich fachlich dokumentiert:

- P09: wirksame Runner-Zulassung und erlaubte/verweigerte Namespace-Zugriffe.
- P10: erfolgreiche Deployment-Pipeline, laufende Helm-Revision mit Health-Test sowie geprüfter Rollback.
- P11: Testset vor/nach Pod-Ersatz und Restore-Vergleich mit Integrität, Anzahlen und Audio-Prüfsumme.
- P14, falls umgesetzt: Mitwirkenden-Anmeldung, eigene Sets und Freigabe sowie zugehöriger Deployment-Lauf.

Screenshots enthalten Datum/Version, Bildbeschriftung und Quellenlink. Sie
zeigen keine Zugangsdaten. Die vorhandene Planungsgrafik beschreibt das Zielbild;
Ergebnisaufnahmen entstehen während der Umsetzung. Der Jira-Burndown wird zum
Review als originaler Screenshot ergänzt.

## Erwartetes Commitment und Definition of Done

Commitment: **26 SP Must** bei **20–24 Stunden** geplanter Kapazität; P14 mit 8 SP bleibt optional.

- Nur zugelassene Hauptbranch-Deployments erreichen den lokalen Runner; Namespace-Rechte sind positiv und negativ geprüft.
- Drei aufeinanderfolgende Deployments bestehen den automatischen Health-Test; Commit, Digest und Revision sind belegt.
- Helm-Rollback auf eine bekannte gesunde Revision ist geprüft; Datenrückfall ist gesondert beschrieben.
- Synthetische Sets, Audio, Kommentar und Freigabe überstehen Pod-Ersatz; isolierter Restore stimmt bei Integrität, Anzahlen und SHA-256 überein.
- Soll/Ist, Betriebsanleitung, MMP-Demo, Review/Retro und Abschlussentwurf sind nachgeführt.

Es gilt die gemeinsame [Definition of Done](../../Definition-of-Done.md);
der identische Checkbox-Block steht in jeder Jira-Story. Vorgesehener Mehrwert:
**MMP**, Release-Vorschlag `v0.3.0` nach tatsächlicher Prüfung und separatem
Release-Auftrag. Keine Veröffentlichung oder erfolgreiche Prüfung durch das Planning.

## Sprint Review

### Soll-Ist-Vergleich

Laufender Ergebnisstand vom 30.12.2026, noch kein abgeschlossenes Sprint Review:
**P09, P10 und P11 sind fachlich abgeschlossen (21 SP Must)**; deren zwölf
Unteraufgaben sind umgesetzt. P12 (5 SP Must) ist teilweise bearbeitet und in
Arbeit; P14 (8 SP Could) bleibt offen. Teilaufgaben ergeben keine anteilig
erledigten Story Points.

| P09-Prüfpunkt | Tatsächliches Ergebnis |
| --- | --- |
| Zulässiger main-Lauf | Lokaler Einmal-Runner erfolgreich; eigene Deployment-Identität erreicht private API |
| Eigener Pull Request | Lokaler Job übersprungen; nur GitHub-gehostete Prüfung |
| Anderer Branch | Lokaler Job übersprungen; main-only-Environment verweigert Ausführung |
| Schutz und Rechte | Direkter main-Commit mit HTTP 409 verweigert; sechs lokale Hook-Fälle sowie 18 Namespace-Rechtefälle bestanden |
| Fehler und Bereinigung | Erster positiver Versuch wegen Hook-Dateiformat fehlgeschlagen, nach Korrektur neuer Lauf erfolgreich; danach Container und Registrierung entfernt |

Tabelle 09: P09-Ergebnisse vom 18.12.2026.

[Abschlussprotokoll mit Lauf-Links](../../../Fachlich/Nachweise/2026-12-18-P09-runner-abschluss.md) ·
[Positiver Lauf](../../../Fachlich/Nachweise/2026-12-18-P09-runner.json) ·
[Schutz-/Negativbeleg](../../../Fachlich/Nachweise/2026-12-18-P09-schutz.json).
Die privaten Actions-Links benötigen Berechtigung; bereinigte Ergebnisse liegen
im Projekt. Die P09-Zugangsprüfung änderte keine Helm-App-Revision. P10 hat die
isolierte Helm-App wie folgt aktualisiert; der produktive Compose-Betrieb bleibt
ausgenommen:

| P10-Prüfpunkt | Tatsächliches Ergebnis |
| --- | --- |
| CI-/Digest-Bindung | Erfolgreiche test/container/publish-Läufe und echte Publish-Artefakte; Chart aus geprüftem Commit; keine Tag-Neuauflösung |
| Drei Deployments | [Lauf 1](../../../Fachlich/Nachweise/2026-12-22-P10-deploy-1.json): Revision 3/P07; [Lauf 2](../../../Fachlich/Nachweise/2026-12-22-P10-deploy-2.json): Revision 4/P13; [Lauf 3](../../../Fachlich/Nachweise/2026-12-22-P10-deploy-3.json): Revision 5/P13; alle mit automatischem HTTP 200/status=ok |
| Expliziter Versionsrückfall | Revision 6 stellt gesunde Revision 3/P07 wieder her; Health und Set/Audio/Kommentar/Freigabe funktionieren |
| Fehlerreaktion | Nach Wiederherstellung von P13 (Revision 7) absichtlicher Datenpfadfehler: Revision 8 failed/Timeout, Atomic-Rückfall zu gesunder Revision 9; neue Health-/Funktionsprüfung bestanden |
| Quell-CI-Sperre | Fehlgeschlagener P07-Quelllauf verweigert: gehosteter Gate rot, lokaler Deployment-Job skipped, kein lokaler Runner zugewiesen |
| Daten und Endstand | Offline-Sicherung vor Schemawechsel verifiziert; additive Migration mit Altschema-Sicherung; Set/Genres/Kommentar/Freigabe/Audio erhalten; gleicher PVC, final P13 bereit, Runner entfernt |

Tabelle 10: Tatsächliche P10-Ergebnisse vom 22.12.2026.

```mermaid
flowchart LR
  R3["3 · P07<br/>Health OK"] --> R4["4 · P13<br/>Health OK"]
  R4 --> R5["5 · P13<br/>Health OK"]
  R5 -->|Rollback auf 3| R6["6 · P07<br/>Health OK"]
  R6 --> R7["7 · P13<br/>Health OK"]
  R7 --> R8["8 · Fehlerprobe<br/>Timeout"]
  R8 -->|atomic| R9["9 · P13<br/>Health OK"]
  style R8 fill:#7f1d1d,color:#fff
  style R9 fill:#14532d,color:#fff
```

Abbildung 02: Tatsächlicher Revisionsverlauf aus der [Helm-Historie](../../../Fachlich/Nachweise/2026-12-22-P10-status.json), eigene Darstellung; keine Bildschirmaufnahme.

[P10-Abschlussprotokoll mit Commit-, Digest- und Lauf-Links](../../../Fachlich/Nachweise/2026-12-22-P10-deployments-rollback.md).
P10 führte keinen Datenrestore aus. Der ergänzende P11-Nachweis folgt hier:

| P11-Prüfpunkt | Tatsächliches Ergebnis |
| --- | --- |
| Synthetischer Ausgangsbestand | 2 Sets (128 und 127–150 BPM), 2 Kommentare, 2 Freigaben, 2 stille WAV-Dateien; SQLite `ok` |
| Pod-Ersatz | Neue Pod-UID, gleicher Quell-PVC; logische Daten, Audio und beide Freigaben unverändert |
| Sicherung | Offline erstellt, 3 Dateien verifiziert, Archiv ausserhalb Git behalten |
| Getrennte Kopie | Eigener Namespace `setflow-p11-restore`, anderer PVC und anderes PV; gleiches geprüftes Image |
| Restore-Vergleich | SQLite `ok`, Anzahlen und logische Daten identisch, beide Audio-SHA-256 identisch; Helm-Test, Freigaben und HTTP-Range bestanden |
| Schreibprobe | HTTP 201 nur in Kopie: 3 statt 2 Kommentare; Quelle unverändert |
| Fehler und Bereinigung | PVC-Metadatenfehler im übernommenen Werkzeug behoben; 46 Tests bestanden; frisches Ziel erneut geprüft und eigener Restore-Namespace entfernt |

Tabelle 11: P11-Ergebnisse vom 26.12.2026; lokale technische Prüfung im selben Cluster.

[Prüfprotokoll mit Grenzen und Fehlversuchen](../../../Fachlich/Nachweise/2026-12-26-P11-pod-restore.md) ·
[Pod-/PVC-Beleg](../../../Fachlich/Nachweise/2026-12-26-P11-pod-ersatz.json) ·
[Restore-Vergleich](../../../Fachlich/Nachweise/2026-12-26-P11-restore.json) ·
[Schreibisolation](../../../Fachlich/Nachweise/2026-12-26-P11-isolation.json).
Die Quelle bleibt gesund auf Helm-Revision 9; der produktive Compose-Betrieb
bleibt unberührt. Bildschirmaufnahmen für die abschliessende MMP-Demo und der
Jira-Burndown folgen im Rahmen von P12; dieses Review bleibt ein laufender Stand.

### P12 – laufende Abschlussvorbereitung

| Teilaufgabe | Ergebnis vom 30.12.2026 | Status |
| --- | --- | --- |
| P12.1 / SEM4-60 | A01–A07 mit Originalbelegen abgeglichen; Betriebs-/Risikogrenzen aktualisiert; technische Rückmeldung weiterhin offen ausgewiesen | Erledigt |
| P12.2 / SEM4-61 | Demo, Versionen, Voraussetzungen und Wiederaufbau zusammengestellt; Quelle/Fixture/Archiv lesend geprüft; neue Screenshots ausstehend | In Arbeit |
| P12.3 / SEM4-62 | Kein Sprintabschluss, Burndown-Abschluss, Retro oder MMP-Release durchgeführt | Offen |
| P12.4 / SEM4-63 | Schlussunterlagen, Präsentationsgliederung und abschliessende Form-/Release-Dateiprüfung noch nicht bearbeitet | Offen |

Tabelle 12: P12-Teilstand; keine abgeschlossene Story und kein abgeschlossenes Sprint Review.

[Lesender Vorabcheck](../../../Fachlich/Nachweise/2026-12-30-P12-vorabcheck.json):
Revision 9 bereit, gleicher PVC, Daten wie nach P11, beide Freigaben und Audio
funktionsfähig, aufbewahrtes Archiv erneut verifiziert; keine neuen Deployments,
Pod-Ersatz- oder Restore-Läufe. [Soll/Ist](../../../Fachlich/Nachweise/2026-12-30-P12-soll-ist.md)
und [Demoablauf](MMP-Demo.md) sind vorbereitet. Die Uploadgrenzen sind API-basiert
geprüft; die fachliche Bestätigung dieser Ausprägung bleibt offen.

Die neuen P09–P11-Bildschirmaufnahmen fehlen noch: Fenstersteuerung am 30.12.
zweimal mit `failed to activate captured window` gescheitert, kein separater
Browserzugang verbunden. Keine nachgestellten Bilder als Screenshots ergänzt.
P12.2 bleibt deshalb in Arbeit. Originalbelege und bisherige Ergebnisdarstellungen
oben bleiben zugänglich; sie ersetzen die ausstehenden Aufnahmen nicht.

### Burndown Chart

### Reflexion und Learnings

### Gesamtbeurteilung

## Sprint Retrospektive

### Was lief gut

### Was lief weniger gut

### Verbesserungsideen

### Fazit

## Abbildungsverzeichnis

- Abbildung 01: Geplante CI/CD-Kette und Prüfungen in Sprint 3.
- Abbildung 02: Tatsächlicher P10-Revisionsverlauf aus der Helm-Historie.

## Tabellenverzeichnis

- Tabelle 01: Sprintumfang und Priorität.
- Tabelle 02: Tasks P09.
- Tabelle 03: Tasks P10.
- Tabelle 04: Tasks P11.
- Tabelle 05: Tasks P12.
- Tabelle 06: Tasks P14.
- Tabelle 07: Arbeitsfolge ohne zusätzliche Sprintgrenzen.
- Tabelle 08: Priorisierung und Abgrenzung.
- Tabelle 09: P09-Ergebnisse vom 18.12.2026.
- Tabelle 10: P10-Ergebnisse vom 22.12.2026.

- Tabelle 11: P11-Ergebnisse vom 26.12.2026.

- Tabelle 12: P12-Teilstand vom 30.12.2026.
