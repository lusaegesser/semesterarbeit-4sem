# Anforderungs- und Nachweismatrix

Grundlage: der abgelegte Antrag unter `Projektmanagement/Antrag/`.
Stand: 30.12.2026. Nachweise sind geplant, sofern nicht ausdrücklich anders bezeichnet.
Die technischen Ziele werden hier zugeordnet; ihre Umsetzung erfolgt in eigenen Aufgaben.

Tabelle 1: Antragsziele, Vorleistungen und geplante Nachweise.

| ID | Messbares Ziel | Vorleistung / neue Leistung | Plan-ID | Nachweis und Termin |
| --- | --- | --- | --- | --- |
| A01 | Drei Sprints; Stories, Akzeptanzkriterien, DoD, Planning, Review, Retro; laufende GitHub-Doku | Grundstruktur vorhanden; konkrete Planung und Durchführung neu | P01, P05, P06, P12 | Teilweise: Sprint 1/2 abgeschlossen, Sprint 3 aktiv; Abschluss und ausstehende Kommunikation offen. [Soll/Ist vom 30.12.](Nachweise/2026-12-30-P12-soll-ist.md); Schlussabgabe 27.01.2027 |
| A02 | pytest/HTTPX: Passwortprüfung und Uploadbegrenzung; API für Login, Rechte, Upload, Audio, Freigaben und Kommentare; isolierte Daten | Testdateien und temporäre Fixtures vorhanden; Ausführung/Abdeckung prüfen, gezielt ergänzen | P02–P04, P07 | [P03-Abdeckung](Nachweise/2026-10-27-P03-tests-ci.md), [P04-Unit-Tests](Nachweise/2026-11-04-P04-passworttests.md), [P07-Uploadgrenzen](Nachweise/2026-11-23-P07-tests-ghcr.md); zuletzt 46 Tests erfolgreich. Uploadgrenzen API-basiert statt separater Unit-Tests; fachliche Bestätigung der Ausprägung offen |
| A03 | Commit-gekennzeichnetes Image nach erfolgreichen Hauptbranch-Tests in GHCR; drei erfolgreiche Läufe; absichtlicher Testfehler verhindert Publish | Test-/Containerworkflow vorhanden; Build-/Publish-Verknüpfung und Registry neu | P07 | Nachgewiesen: [drei Publishes, Receipts und negative Hauptbranch-Sperre](Nachweise/2026-11-23-P07-tests-ghcr.md); 23.11.2026 |
| A04 | Lokaler Kubernetes-Cluster und Helm; lokaler Runner nur für geschützte Hauptbranch-Deployments; Namespace-Rechte; keine öffentliche API | Docker-/Compose-Betrieb vorhanden; Kubernetes, Helm und Runner neu | P08, P09 | Nachgewiesen: [Kubernetes/Helm](Nachweise/2026-12-09-P08-kubernetes-helm.md), [Runner-/Zugriffsschutz](Nachweise/2026-12-18-P09-runner-abschluss.md); 18.12.2026 |
| A05 | Drei aufeinanderfolgende Deployments mit automatischem Health-Smoke-Test; erfolgreicher Helm-Rollback | Docker-Smoke-Test vorhanden; Helm-Deploy-/Rollback-Nachweise neu | P10 | Nachgewiesen am 22.12.2026: [drei Deployment-Läufe, Digests, Health und Rückfall](Nachweise/2026-12-22-P10-deployments-rollback.md); Revisionen 3–5, geprüfter Versionsrückfall und automatische Fehlerreaktion |
| A06 | Testset mit Audio, Kommentar und Freigabelink bleibt nach Pod-Ersatz erhalten | Docker-Datenerhalt und Backup-Verfahren vorhanden; Pod-/PVC-Nachweis neu | P11 | Nachgewiesen am 26.12.2026: [Pod-Ersatz](Nachweise/2026-12-26-P11-pod-ersatz.json), gleicher PVC, identische Daten und funktionierende Freigaben |
| A07 | Restore getrennt; DB-Integrität, Anzahlen und Audio-SHA-256 entsprechen Sicherung | Backup-/Restore-Werkzeuge vorhanden; isolierter Kubernetes-Nachweis neu | P11 | Nachgewiesen am 26.12.2026: [isolierter Restore](Nachweise/2026-12-26-P11-pod-restore.md), neuer PVC/PV, Integrität/Anzahlen/logische Daten/Audio-SHA-256 identisch; Schreibprobe nur in Kopie |

Keine neuen Erfolgsaussagen aus alten Protokollen ableiten. Testprotokolle enthalten
Datum, Commit, Umgebung, Testdaten, Schritte, Soll/Ist, Ergebnis und bereinigten
Nachweislink. Private Audiodateien, Sicherungsarchive und Zugangsdaten bleiben lokal.

Der [P12-Abgleich](Nachweise/2026-12-30-P12-soll-ist.md) trennt technische
Nachweise von offenen Rückmeldungen und Rahmenbedingungen. Externer Backup-
Speicher und Schlussabnahme sind durch den Restore im selben Cluster nicht belegt.
