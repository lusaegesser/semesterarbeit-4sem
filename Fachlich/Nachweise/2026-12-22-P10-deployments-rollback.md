# P10: Deploymentkette, drei Health-Nachweise und Rückfall

Am 22.12.2026 wurden drei aufeinanderfolgende geschützte Helm-Upgrades mit
automatischem Health-Test ausgeführt. Der Rückfall auf eine gesunde ältere
Version, die anschliessende Rückkehr zu P13 und die automatische Reaktion auf
einen kontrollierten Upgrade-Fehler bestehen. Produktiver Compose-Betrieb und
Daten blieben unberührt. [Betriebsanleitung](../Betrieb/deployment-rollback.md).

## Voraussetzung und neue Leistung

Basis: `3115907dda6e3c6f40dca382e5e7109cbb88bcae`, sauberer Arbeitsbaum.
P08/P09 liefern Cluster, Chart, eingeschränkte Identität und Einmal-Runner.
P10 ergänzt CI-/Artefaktbindung, sequentielle Operationen, Vorabcheck,
Helm-Upgrade/Rollback, automatische Ergebnisbelege und Funktionsprüfung.

Der private Steuerworkflow wurde über [PR #3](https://github.com/lusaegesser/setflow-deploy-control/pull/3)
integriert: Commit `b37a4608358dc028be7bee3598045bacde728a6e`.
Die öffentliche Workflow-Kopie ist bytegleich. Die privaten Actions-Links
benötigen Berechtigung; bereinigte Job-, Quellen- und Revisionsdaten liegen hier.

## Geprüfte Quellen

| Referenz | App-Commit | CI-Lauf | Digest |
| --- | --- | --- | --- |
| P07 | 1f11eaff3f4e7ed9392564623a55d238fd3ca550 | [45262807133](https://github.com/lusaegesser/semesterarbeit-4sem/actions/runs/45262807133) | sha256:808356800158441198f5c4b939a19064e9c338973fd05d638db27b143dd75293 |
| P13-haltiger Stand | 3115907dda6e3c6f40dca382e5e7109cbb88bcae | [50359613928](https://github.com/lusaegesser/semesterarbeit-4sem/actions/runs/50359613928) | sha256:d22fce7d5898002c83038a51f819bc9d1a9f129ac447a7eefe73b7836a89fec5 |

Tabelle 01: Tatsächlich verwendete Images unter ghcr.io/lusaegesser/semesterarbeit-4sem.

Beide Läufe bestanden test/container/publish. Der Chart-Stand stammt für alle
Operationen aus dem zweiten Commit und dessen erfolgreicher CI. Die
[Original-Publish-Belege](2026-12-22-P10-quellen.json) wurden aus den Laufartefakten
gelesen; keine unabhängige Neuauflösung eines Commit-Tags.

## Vorabcheck und Schema

Die isolierte Alt-Datenbank enthielt zunächst 0 Sets und keine BPM-Endspalte.
Bei gestoppter Test-App wurden ein synthetisches Einzelwert-Set mit 128 BPM,
`House, Techno`, WAV, Kommentar und Freigabe angelegt. Das vollständige Archiv
liegt mit privatem Dateizugriff ausserhalb des Git-Arbeitsbaums; Integrität und
Inhalt wurden mit dem bestehenden Backup-Werkzeug verifiziert.
[Bereinigter Sicherungsbeleg](2026-12-22-P10-sicherung.json).

Kube-Kontext, private API, eigene Identität, PVC-Bindung, Werte, Rendering,
Server-Dry-Run und Helm-Lint wurden vor jedem Upgrade geprüft. Nur ein Watch-Recht
am bekannten Deployment wurde administrativ ergänzt; kein Runner erhielt
exec-, Cluster- oder PVC-Verwaltungsrechte. Der bestehende Claim blieb unter
UID `2644f31e-f952-4b9b-aaed-a69b7b922fae` erhalten.

Beim P13-Upgrade entstand die nullable Endspalte. Ihre automatische
Altschema-Sicherung ist integer und enthält weiterhin das synthetische Set;
DB-Integrität sowie Set-/Kommentar-/Freigabeanzahlen bleiben korrekt.
[Tatsächlicher Schema-Nachweis](2026-12-22-P10-schema.json).

## Drei aufeinanderfolgende Deployments

| Lauf | Geprüftes Image | Helm-Revision | Automatisches Ist | Beleg |
| --- | --- | --- | --- | --- |
| [51151110694](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/51151110694) | P07 | 3 | deployed; HTTP 200, status=ok | [Deployment 1](2026-12-22-P10-deploy-1.json) |
| [51151579298](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/51151579298) | P13-haltiger Stand | 4 | deployed; HTTP 200, status=ok | [Deployment 2](2026-12-22-P10-deploy-2.json) |
| [51151919092](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/51151919092) | P13-haltiger Stand | 5 | deployed; HTTP 200, status=ok | [Deployment 3](2026-12-22-P10-deploy-3.json) |

Tabelle 02: Drei echte sequentielle Helm-Upgrades; kein fehlgeschlagener Lauf dazwischen.

Deployment 1 referenziert den bestehenden Claim ausdrücklich und schafft die
gesunde P07-Rückfallrevision. Deployment 2 führt P13 ein; Deployment 3 wiederholt
den geprüften Digest. Es wurden keine künstlichen App-Änderungen für eine Anzahl
erzeugt. Die Runner-Image-IDs sind pro Lauf erfasst; die Werteübernahme wurde für
Deployment 3 auf explizite vollständige Bestandswerte vereinheitlicht.

## Rückfall, Fehler und Endstand

| Prüfung | Tatsächliches Ergebnis | Beleg |
| --- | --- | --- |
| Rollback von 5 auf gesunde Revision 3 | Neue Revision 6; alter P07-Digest, automatischer Health-Test und Funktion erfolgreich | [Rollback-Lauf 51152205242](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/51152205242), [JSON](2026-12-22-P10-rollback.json) |
| Wiederherstellung von P13 | Revision 7 mit geprüftem P13-Digest, Health und Funktion erfolgreich | [Lauf 51152776996](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/51152776996), [JSON](2026-12-22-P10-restore.json) |
| Kontrollierter Datenpfad-Fehler | Revision 8 failed/context deadline exceeded; --atomic rollt auf Werte von Revision 7 zurück, neue Revision 9 deployed; Health/Funktion erfolgreich | [Lauf 51153095688](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/51153095688), [JSON](2026-12-22-P10-fehlerprobe.json) |
| Fehlgeschlagene Quell-CI | Gehostete Zulassung scheitert; lokaler Deployment-Job skipped, kein lokaler Runner zugewiesen | [Erwartet roter Lauf 51153528668](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/51153528668) |

Tabelle 03: Rückfall und Negativfälle. Die kontrollierte Fehlerprobe zählt nicht als reguläres Erfolgsdeployment.

Nach Deployment 2/3 und nach dem Rollback wurden das vorhandene Set, Genres,
Kommentar, Freigabe, Audio-SHA-256, HTTP-206-Teilabruf und SetFlow-Startseite
über temporäres Loopback geprüft. Die P13-Oberfläche ist vorhanden, nach dem
P07-Rollback fehlt die BPM-Bereichsoberfläche wie erwartet, nach Wiederherstellung
ist sie wieder vorhanden. Funktionsbelege:
[Deployment 2](2026-12-22-P10-function-deploy-2.json),
[Deployment 3](2026-12-22-P10-function-deploy-3.json),
[Rollback](2026-12-22-P10-function-rollback.json),
[Wiederherstellung](2026-12-22-P10-function-restore.json),
[nach Fehlerprobe](2026-12-22-P10-function-fehlerprobe.json).

[Abschliessender Status](2026-12-22-P10-status.json): Revision 9 deployed,
App 1/1 bereit; tatsächliches Runtime-Image gegen den freigegebenen OCI-Digest
abgeglichen. PVC unverändert, keine Runner-Registrierung oder Portweiterleitung
verblieben. Produktive Container e83c09495c81/eee508f4e78f samt Portbindungen
blieben erhalten. Die öffentliche Compose-Domain wurde nicht umgestellt.

Die drei Erfolgsläufe und der explizite Rollback bestanden ohne fehlgeschlagenen
Deployment-Versuch. Rot sind nur der beabsichtigte Upgrade-Timeout in der
Helm-Historie sowie der absichtlich nicht zugelassene Quell-CI-Test. Ein reiner
Image-Rückfall wurde gezeigt; kein Datenrestore ausgeführt. Der vollständige
Pod-/Restore-Nachweis bleibt P11. App-Code und vorhandene App-Tests sind unverändert;
die abschliessenden PR-/CI-Prüfungen bleiben im zugehörigen GitHub-PR verlinkt.
