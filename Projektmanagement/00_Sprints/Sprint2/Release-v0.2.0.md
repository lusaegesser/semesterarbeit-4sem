# Release v0.2.0

Semesterarbeits-MLP zum Abschluss von Sprint 2 am 13.12.2026.
[GitHub-Release v0.2.0](https://github.com/lusaegesser/semesterarbeit-4sem/releases/tag/v0.2.0).

## Änderungen

- P07: Tests mit versioniertem GHCR-Publish und nachgewiesener Publish-Sperre verbunden.
- P08: Isolierte kind-/Helm-Zielumgebung mit eigenem Namespace und persistentem Volume erstellt.
- P13: Orange-Schwarz-Oberfläche und BPM-Einzelwerte/-Bereiche ergänzt; bestehende Genres erhalten.
- Review und Retro abgeschlossen: drei Stories, 21 SP, inklusive Burndown und Massnahmen für Sprint 3.

## Prüfungen und Artefakte

45 Tests, Browserprüfung und Container-Smoke-Test erfolgreich. Drei echte
GHCR-Veröffentlichungen und der kontrollierte negative Publish-Nachweis sind
in P07 dokumentiert. Helm-Lint, Server-Dry-Run, Health und Helm-Test bestanden.
Die technischen Prüfungen wurden nicht für den Dokumentationsabschluss neu ausgeführt.

Das veröffentlichte P13-App-Image stammt aus Commit `a9e1688bfcced68128b3aeb505cc7d69bf4215fb`:

- Image: `ghcr.io/lusaegesser/semesterarbeit-4sem`
- Digest: `sha256:2739b7864ffd81b38e324bd22b643b87a4ba2b240d5f7ff4cd352ede63d18902`

Die Detailnachweise sind im [Sprint Review](README.md#sprint-review) verlinkt.
Der Release-Tag kennzeichnet den integrierten Stand inklusive Abschlussdokumentation;
er ist kein zusätzlicher Container-Tag.

## Betrieb und Grenzen

Kein automatisches Deployment durch das Release. Die P08-Installation verwendet
weiterhin das geprüfte P07-Image; die P13-Version wurde dort nicht ausgerollt.
Vor einem späteren Upgrade sind Datenbank, Uploads und Konfiguration zu sichern.
Die additive BPM-Schemaerweiterung ist dokumentiert; ein Image-Rollback ersetzt
keinen Datenrestore. Lokaler Runner, automatisierte Deployments, Rollback und
vollständiger Datenerhalt-/Restore-Nachweis folgen in Sprint 3.
