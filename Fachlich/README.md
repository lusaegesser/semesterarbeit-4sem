# Fachlicher Teil

[Startseite](../README.md) · [Projektmanagement](../Projektmanagement/README.md)

## Ausgangslage und Vorleistungen

SetFlow ist eine FastAPI-Anwendung mit SQLite, Audio-Uploads, Administrator-Anmeldung,
Freigabelinks und zeitbezogenen Kommentaren. Anwendung, Tests, bestehende CI,
Docker-Betrieb und Backup-/Restore-Verfahren stammen aus dem Vorprojekt.

Die Semesterarbeit ergänzt die durchgängige Verbindung von Prüfung, versioniertem
Image und kontrollierter Bereitstellung. Neue Leistungen werden getrennt nachgewiesen.

## Anforderungen und Abnahme

Der Antrag ist abgelegt. Die Anforderungsmatrix ordnet Ziele und Nachweise zu.

| Bereich | Nachweis | Termin |
| --- | --- | --- |
| Tests und Images | Antragsfälle mit pytest/HTTPX, drei Publish-Läufe und Publish-Sperre bei Testfehler | 13.12.2026 |
| Deployment | Drei Helm-Deployments mit Smoke-Test und erfolgreicher Rollback | 21.01.2027 |
| Daten | Pod-Datenerhalt und isolierter Restore mit Integritäts-, Anzahl- und SHA-256-Vergleich | 21.01.2027 |

*Tabelle 01: Technische Abnahmebereiche.*

## Struktur und Architektur

Die technische Ablage liegt vollständig unter `Fachlich/`.

| Ordner | Inhalt |
| --- | --- |
| `Anwendung/` | App, Oberfläche, Tests, Skripte und Containerdateien |
| `Betrieb/` | Betriebs- und Sicherungsanleitungen |
| `Ausgangslage/` | Vorprojekt und historische Protokolle |
| `Nachweise/`, `Medien/` | Neue Prüfprotokolle und bereinigte Abbildungen |

*Tabelle 02: Fachliche Ablage.*

Ist: Compose-Betrieb mit bestehenden Tests und Sicherungswerkzeugen.
Ziel: GitHub Actions prüft Änderungen und veröffentlicht Commit-Images in GHCR.
Ein lokaler Runner deployt mit Helm in einen eigenen Kubernetes-Namespace.
Die Kubernetes-API bleibt privat; der Runner verarbeitet keine PR-Jobs.

## Umsetzung nach Epics

| Epic | Stories | Stand |
| --- | --- | --- |
| A – Projektgrundlagen | P02: Ziele und Nachweise | Matrix vorbereitet |
| B – Tests und Images | P03: Bestandsprüfung; P04: Testergänzung; P07: CI/GHCR | P03/P04/P07/P13 nachgewiesen |
| C – Bereitstellung und Daten | P08: Kubernetes/Helm; P09: Runner; P10: Deployment/Rollback; P11: Datenerhalt/Restore | P08–P11 nachgewiesen |

*Tabelle 03: Umsetzungsschwerpunkte.*

Anwendung und Testwerkzeuge liegen gemeinsam unter `Anwendung/`. Die CI verwendet
diesen Arbeitsordner. Docker-Buildkontext und relative App-Pfade bleiben konsistent.

## Tests und Nachweise

Tests verwenden isolierte Daten und Umgebungen. Protokolle enthalten Datum,
Commit, Voraussetzung, Schritte, Soll/Ist, Ergebnis und Grenzen.
Private Aufnahmen, Zugangsdaten und Backup-Archive gehören nicht ins Repository.

[P03-Bestandsprüfung vom 27.10.2026](Nachweise/2026-10-27-P03-tests-ci.md):
20 bestehende Tests und Container-Smoke-Test bestanden; GitHub-Jobs desselben
Commits erfolgreich. Direkte Passwort-Unit-Tests sind als Lücke für P04 begründet.
Die bestehenden Tests bleiben Vorleistung.

[P04-Ergänzung vom 04.11.2026](Nachweise/2026-11-04-P04-passworttests.md):
sieben direkte Passwort-Testfälle ergänzt; insgesamt 27 Tests lokal bestanden.
Die Ergänzung ist versioniert; der verlinkte GitHub-CI-Lauf ist erfolgreich.

[P07-Umsetzung vom 23.11.2026](Nachweise/2026-11-23-P07-tests-ghcr.md):
Test-Vorabcheck, zwei Upload-Grenzfälle und GHCR-Publish nach erfolgreichen Tests
umgesetzt. 29 Tests und Container-Smoke-Test bestehen; drei echte Veröffentlichungen
und die negative Publish-Sperre auf `main` sind mit Tags/Digests nachgewiesen.

[P13-Prüfung vom 10.12.2026](Nachweise/2026-12-10-P13-design-bpm.md):
Orange-Schwarz-Oberfläche und BPM-Bereiche lokal umgesetzt. 45 Tests,
Browserprüfung auf zwei Bildschirmbreiten und Container-Smoke-Test bestanden.
Über PR #19 integriert; GitHub-Tests, Containerprüfung und GHCR-Publish
erfolgreich. Commit, Lauf und bestätigter Registry-Digest stehen im Nachweis.

## Betrieb und Rückfall

[P09-Abschluss vom 18.12.2026](Nachweise/2026-12-18-P09-runner-abschluss.md):
geschütztes privates Steuerrepository und einmaliger lokaler Runner eingerichtet.
Positiver main-Lauf, PR-/Branch-Sperren, Rechte und Bereinigung nachgewiesen.
Die App-Deployments sind im [P10-Nachweis vom 22.12.2026](Nachweise/2026-12-22-P10-deployments-rollback.md)
belegt: drei erfolgreiche Helm-Upgrades, expliziter Versionsrückfall und
automatische Fehlerreaktion. Die isolierte Zielumgebung steht gesund auf P13;
die produktive Compose-Domain bleibt unverändert.

[P08-Prüfung vom 09.12.2026](Nachweise/2026-12-09-P08-kubernetes-helm.md):
eigener kind-Cluster und Namespace, parametrisiertes Helm-Chart, eigener PVC
und geprüftes P07-Image per Digest. Installation, Health und Helm-Test bestanden.
[Betriebsanleitung und Wiederaufbau](Betrieb/kubernetes-helm.md).
Chart und Nachweise werden gemeinsam versioniert; der Compose-Betrieb bleibt erhalten.

Die übernommenen Anleitungen beziehen sich auf den bisherigen Compose-Betrieb.
Installation, Update und Rückfall der neuen Zielumgebung werden mit der Umsetzung
dokumentiert. Der bisherige produktive Checkout bleibt unverändert.

## Soll-Ist-Vergleich und Abschluss

Die Zielerreichung wird abschliessend anhand der Anforderungsmatrix bewertet.
Abweichungen und Einschränkungen werden begründet.

## Unterlagen

- [Anwendung und Tests](Anwendung/README.md)
- [Anforderungsmatrix](Anforderungsmatrix.md)
- [Betrieb](Betrieb/README.md)
- [Entscheidungen](Entscheidungen.md)
- [Nachweise](Nachweise/README.md)

### Quellen und Verzeichnisse

Grundlage sind Antrag, Repository und Bestandsprotokolle. Technische Referenzen
und erforderliche Hilfsmitteldeklarationen werden bei Verwendung ergänzt.

Tabelle 01: Abnahmebereiche. Tabelle 02: Ablage. Tabelle 03: Umsetzungsschwerpunkte.

[P11 vom 26.12.2026](Nachweise/2026-12-26-P11-pod-restore.md): Pod-Ersatz
bei gleichem PVC sowie Restore auf getrenntem PVC/PV geprüft. Integrität,
Anzahlen, logische Daten, Audio und Freigaben stimmen; Schreibprobe blieb in der
Kopie. [Betrieb und Rückfall](Betrieb/pod-restore.md).
