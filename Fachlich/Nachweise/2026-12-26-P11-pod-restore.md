# P11 – Pod-Datenerhalt und isolierter Restore

[Nachweise](README.md) · [Betriebsanleitung und Rückfall](../Betrieb/pod-restore.md) ·
[Jira SEM4-14](https://lukas-saegesser.atlassian.net/browse/SEM4-14)

## Prüfgrundlage

Am 26.12.2026 wurde ausschliesslich im bestehenden kind-Testcluster geprüft.
Ausgangspunkt war der saubere Hauptbranch nach P10 (`6d54ac9`). App, 45 bestehende
Tests und Helm-Chart sind Vorleistungen. `archive_backup.py` wurde übernommen
und für den hier festgestellten PVC-Metadatenfehler gezielt korrigiert. Neu sind der
Pod-/PVC-Vergleich, die Restore-Vorlagen, der Prüftreiber und die folgenden
Kubernetes-Nachweise. Das verwendete P13-Image ist derselbe geprüfte Digest wie
im [P10-Endstand](2026-12-22-P10-status.json); keine unabhängige Tag-Auflösung.

Die Quelle `setflow-p08` enthält das synthetische P10-Set (128 BPM) sowie ein
neues P11-Set (127–150 BPM), jeweils kommagetrennte Genres, einen Kommentar und
eine gültige Freigabe. Beide WAV-Dateien enthalten ausschliesslich synthetische
Stille. Tokens und Archive bleiben ausserhalb des Repositorys.

## Soll und tatsächliches Ergebnis

| Prüfung | Erwartung | Tatsächliches Ergebnis |
| --- | --- | --- |
| Ausgangsdaten | Integrität und Funktionen nachweisbar | SQLite `ok`; 2 Sets, 2 Kommentare, 2 Freigaben, 0 Admin-Sitzungen; beide Freigaben, BPM/Genres, Kommentare und Audio-Abrufe bestanden |
| Pod-Ersatz | Neuer Pod, gleicher PVC, gleiche Daten | Pod-UID geändert; Quell-PVC unverändert; logische Zeilen und beide Audio-SHA-256 identisch; Funktionen erneut bestanden |
| Offline-Sicherung | Konsistent, lesbar, ausserhalb Git | App gestoppt; 3 Dateien im Archiv; Manifest/Integrität/Prüfsummen verifiziert; privates Archiv lokal behalten |
| Getrennter Restore | Neuer Namespace und eigener PVC/PV | `setflow-p11-restore`, neuer Claim `setflow-p11-data`; PVC-UID und PV verschieden von der Quelle |
| Vergleich vor Schreibprobe | Entspricht Sicherung | Integrität `ok`, alle vier Anzahlen, logischer Zeilenfingerabdruck und beide Audio-SHA-256 identisch |
| Funktionsprüfung der Kopie | Nutzbare Wiederherstellung | Helm-Lint/-Test bestanden; Health, Startseite, beide Freigaben, BPM/Genres, Kommentare und vollständige Audio-Abrufe bestanden; Range-Abruf HTTP 206 |
| Schreibisolation | Änderung nur auf neuem Volume | Neuer Kommentar HTTP 201; Kopie 3 Kommentare, Quelle weiter 2 und vollständig unverändert |
| Bereinigung | Quelle bleibt gesund | Eigener Restore-Namespace entfernt; Quelle und Quell-PVC erhalten; temporäre HTTP-Weiterleitungen beendet |

Tabelle 01: Ausgeführte P11-Prüfungen; die maschinenlesbaren Belege enthalten die exakten UIDs und SHA-256.

## Belege

- [Ausgangsvergleich](2026-12-26-P11-baseline.json)
- [Pod-Ersatz mit UIDs und erneuter Funktionsprüfung](2026-12-26-P11-pod-ersatz.json)
- [Verifizierte Sicherung mit Archiv-SHA-256](2026-12-26-P11-sicherung.json)
- [Restore mit getrennten PVC-/PV-Kennungen](2026-12-26-P11-restore.json)
- [Schreibprobe und unveränderte Quelle](2026-12-26-P11-isolation.json)
- [Abschlusszustand](2026-12-26-P11-abschluss.json)
- [Umgebungsprüfung: entferntes Restore-PV, Revision 9 und produktive Container](2026-12-26-P11-umgebung.json)

Der erste Restore kopierte die Daten, scheiterte jedoch anschliessend beim
Übertragen der Metadaten des temporären Wurzelverzeichnisses auf den root-eigenen
PVC-Mount. Eine manuelle Fortsetzung bestätigte die Datenidentität und die
Funktionen; zwei fehlende Python-Namen in diesen Aufrufen wurden korrigiert.
Ein erneuter Restore in das nicht leere Ziel wurde korrekt verweigert.
Der anschliessende vollständige Wiederholungslauf reproduzierte den
Metadatenfehler und galt damit als fehlgeschlagen.

Die Korrektur kopiert die verifizierten Einträge mit ihren Metadaten, lässt aber
die Eigentümerschaft und Metadaten des vorhandenen Mount-Wurzelverzeichnisses
unverändert. Ein neuer Regressionstest bildet genau diese Berechtigungsgrenze
ab. Der Treiber führt die versionierte Fassung des Sicherungswerkzeugs per
Standard-Eingabe im Hilfspod aus; das App-Image bleibt der geprüfte P10-Digest.
Das fehlgeschlagene Ziel wurde anhand seiner UID/Laufkennung bereinigt und die
Prüfung auf einem frischen PVC vollständig und erfolgreich wiederholt. Alle
fünf PASS-Abschnitte des Treibers wurden erreicht. Lokal bestanden 46 pytest-
Fälle; Python-/JSON-Syntax, lokale Dokumentlinks und der veröffentlichbare
Dateistand wurden geprüft. Keine zusätzlichen Sets oder
künstlichen App-Änderungen für Wiederholungen.

## Abgrenzung und Rückfall

Es handelt sich um eine lokale technische Prüfung, keine externe Abnahme.
Die produktiven Compose-Container und der alte Checkout wurden nicht verändert.
Es wurden weder private Medien noch Sicherungsarchive oder Freigabetokens
versioniert. Der eingeschränkte Deployment-Runner erhielt keine Restore-Rechte.

Die Kopie nutzt ein eigenes Volume im selben Cluster. Hostverlust,
Offsite-Sicherung und produktive Umschaltung sind nicht nachgewiesen. Der
Testbestand hat keinen Admin-Passworthash; die Gleichheit betrifft die hier
vorhandenen DB-/Upload-Daten. Historische Schema-Sicherungen sind nicht Bestandteil
des aktuellen Backupumfangs. Vor einem Datenrückfall ist das Archiv erneut zu
prüfen und immer zuerst auf ein leeres getrenntes Ziel wiederherzustellen;
Quelle und Sicherung bleiben bis zur Abnahme erhalten. Vorgehen und
Abbruch-/Bereinigungsregeln stehen in der [Betriebsanleitung](../Betrieb/pod-restore.md).

## Versionierung und CI

Umsetzung und bereinigte Clusterbelege: Commit `8aadcb9`,
[Pull Request #25](https://github.com/lusaegesser/semesterarbeit-4sem/pull/25).
Die [Branch-CI](https://github.com/lusaegesser/semesterarbeit-4sem/actions/runs/51940279396)
und die [PR-CI dieses Commits](https://github.com/lusaegesser/semesterarbeit-4sem/actions/runs/51940363245)
sind erfolgreich: pytest und isolierter Container-Smoke-Test bestanden;
Publish bleibt auf Branch/PR planmässig übersprungen. Der abschliessende
Integrations- und Hauptbranch-Publish-Status ist am Pull Request und im
Jira-Abschluss verlinkt. Dieser Nachweis löst kein App-Deployment aus.
