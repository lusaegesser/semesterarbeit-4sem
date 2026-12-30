# Fachliche Nachweise

[Fachlicher Teil](../README.md) · [Anforderungsmatrix](../Anforderungsmatrix.md)

Hier werden neue Testprotokolle und bereinigte Ergebnisse der Semesterarbeit 4
abgelegt.

- [Prüfung der Repository-Struktur vom 26.10.2026](2026-10-26-repository-struktur.md)
- [P03: bestehende Tests und CI vom 27.10.2026](2026-10-27-P03-tests-ci.md)
- [P04: Passwort-Unit-Tests vom 04.11.2026](2026-11-04-P04-passworttests.md)
- [P07: Tests und GHCR-Pipeline vom 23.11.2026](2026-11-23-P07-tests-ghcr.md)
- [P08: isolierte Kubernetes-/Helm-Installation vom 09.12.2026](2026-12-09-P08-kubernetes-helm.md)
- [P13: Orange-Schwarz-Design und BPM-Bereiche vom 10.12.2026](2026-12-10-P13-design-bpm.md)
- [P09.1/P09.2: Runner-Grenzen und Namespace-Zugang vom 17.12.2026](2026-12-17-P09-grenzen-rechte.md)
- [P09-Abschluss: geschützter Runner und Negativnachweise vom 18.12.2026](2026-12-18-P09-runner-abschluss.md)
- [P10: Deploymentkette, drei Health-Nachweise und Rückfall vom 22.12.2026](2026-12-22-P10-deployments-rollback.md)

Tabelle 01: Geplante Nachweisgruppen.

| Antragsziel | Vorgänge | Erwarteter Nachweis |
| --- | --- | --- |
| A02 | P03/P04/P07 | Test-/Abdeckungsmatrix, tatsächliche Testläufe und neue Ergänzung |
| A03 | P07 | Drei CI-/Publish-Läufe, Image-Tags/Digests und gesperrter Publish bei Testfehler |
| A04/A05 | P08–P10 | Rechte-/Triggerprüfung, Helm-Revisionen, drei Smoke-Tests und Rollback |
| A06/A07 | P11 | Pod-Datenerhalt, isolierter Restore, DB-Integrität, Anzahlen und SHA-256 |

Ein Protokoll enthält Datum, Commit, Umgebung, isolierte Testdaten, Voraussetzung,
Schritte, Soll/Ist, Ergebnis, Grenzen und bereinigte Nachweislinks.
Für Bilder und optionale Demos steht [Medien](../Medien/README.md) zur Verfügung.
Die übernommenen [historischen Protokolle](../Betrieb/README.md#vorprojekt-und-historischer-betrieb)
bleiben als Vorleistung gekennzeichnet.

- [P11: Pod-Datenerhalt und isolierter Restore vom 26.12.2026](2026-12-26-P11-pod-restore.md)

- [P12.1: Soll/Ist, Risiken und offene Rückmeldungen vom 30.12.2026](2026-12-30-P12-soll-ist.md)
- [P12: lesender Demo-Vorabcheck vom 30.12.2026](2026-12-30-P12-vorabcheck.json)
