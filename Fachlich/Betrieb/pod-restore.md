# Pod-Datenerhalt und isolierter Restore

[Betrieb](README.md) · [P11-Prüfprotokoll](../Nachweise/2026-12-26-P11-pod-restore.md)

## Voraussetzung und Grenzen

P11 verwendet ausschliesslich den kind-Kontext `kind-setflow-sem4-p08` mit
Loopback-API und den bestehenden Test-Namespace `setflow-p08`. Die Quelle steht
auf dem geprüften P13-Digest aus dem P10-Endstand. Produktiver Compose-Betrieb
und alter Checkout sind ausgeschlossen. Einrichtung und Restore erfolgen
administrativ; die eingeschränkte P09-Runner-Identität erhält keine zusätzlichen Rechte.

Benötigt werden Python, kubectl, Helm, die private Admin-Kubeconfig sowie die
private synthetische P10-Fixture. Ohne diese Fixture ist zuerst der isolierte
[P10-Ausgangsstand](deployment-rollback.md) herzustellen; echte Daten sind kein Ersatz.
Der Treiber ist für diesen Prüfstand vorgesehen, kein allgemeines Produktionswerkzeug.

## Durchführung

Vom Repository-Hauptverzeichnis, bei gesundem Quell-Deployment mit einer Replik:

```powershell
& .\.venv\Scripts\python.exe Fachlich/Anwendung/scripts/check_pod_restore.py `
  --admin-kubeconfig .venv/p08-state/kubeconfig `
  --helm .venv/p08-tools/windows-amd64/helm.exe `
  --evidence-prefix Fachlich/Nachweise/2026-12-26-P11
```

Für eine neue Prüfung einen eigenen Nachweispräfix verwenden. Das Skript prüft
Kontext, private API, Zwecklabel, Image und Replikanzahl, bevor es Daten ändert.
Es ergänzt den synthetischen P10-Bestand einmalig um einen BPM-Bereich samt
stiller WAV-Datei, Kommentar und Freigabe. Bei Wiederholung verwendet es die
private Fixture weiter und verlangt dieselben zwei Sets ohne Zusatzdaten.

1. SQLite-Integrität, logischen Zeilenfingerabdruck, Anzahlen und Audio-SHA-256
   erfassen; beide Freigaben, BPM/Genres, Kommentare und Audio mit Range-Abruf prüfen.
2. Nur den App-Pod ersetzen. Andere Pod-UID, gleicher PVC und unveränderte Daten
   sowie Funktionen müssen nachgewiesen sein.
3. Quell-App vorübergehend auf null skalieren und auf ihr Ende warten. Ein
   begrenzter Hilfspod mountet den Quell-PVC. Die versionierte Fassung von
   `archive_backup.py` erstellt und verifiziert die Sicherung; die SQLite-Backup-API
   erzeugt zusätzlich einen konsistenten DB-Snapshot. Danach Hilfspod entfernen
   und die Quell-App wieder auf eine gesunde Replik bringen.
4. `deploy/restore/p11-target.json` enthält getrennte Vorlagen für Namespace und
   PVC, die der Treiber nacheinander erzeugt. Die Datei ist kein direkt anwendbares
   Kubernetes-Manifest. `setflow-p11-restore` muss frei sein. Der neue PVC
   `setflow-p11-data` muss eine andere UID und ein anderes PV als die Quelle haben.
5. Archiv im Hilfspod prüfen und ausschliesslich in das leere neue Volume
   restaurieren. Danach die Kopie mit demselben Image-Digest und dem vorhandenen
   Helm-Chart starten. Lint, Helm-Test, Datenvergleich und HTTP-Prüfungen ausführen.
6. Erst nach dem identischen Vergleich einen Kommentar in der Kopie anlegen.
   Quelle erneut vergleichen; nur die Kopie darf einen weiteren Kommentar haben.
7. Eigenen Restore-Namespace anhand gespeicherter UID und Laufkennung löschen.
   Quelle, PVC und abschliessende Funktionen erneut prüfen.

Der Treiber übergibt das Sicherungswerkzeug aus dem aktuellen Checkout per
Standard-Eingabe an Python im Hilfspod. Damit gilt die P11-Korrektur auch bei
dem unveränderten P10-App-Image: Metadaten der wiederhergestellten Einträge
werden übernommen, der root-eigene PVC-Mount selbst wird nicht umgeschrieben.

## Sicherung und Rückfall

Archive, Freigabetokens und die Ziel-UID liegen unter
`%LOCALAPPDATA%/SetFlow/p11-state`, ausserhalb des Git und mit Benutzer-ACL.
Das Archiv bleibt nach der Prüfung erhalten. Vor Wiederverwendung seinen
SHA-256 mit dem Sicherungsbeleg vergleichen und `archive_backup.py verify`
ausführen. Gesichert werden DB, Uploads und ein vorhandener Admin-Passworthash.
Historische Schema-Sicherungen gehören nicht zum aktuellen Archivumfang.
Im Prüfbestand existiert kein Admin-Passworthash; dessen Wiederherstellung ist
hier nicht zusätzlich nachgewiesen.

Bei einem Fehler keine Quelle überschreiben und keinen Quell-PVC löschen.
Zuerst Quell-Replikanzahl, Pod-Bereitschaft und Health prüfen. Das
`mounted_source`-Aufräumen stellt bei regulären Fehlern eine Replik wieder her;
bei hartem Prozessabbruch diesen Schritt gezielt manuell prüfen/nachholen.
Vorhandene Restore-Daten zuerst untersuchen; der Restore verweigert ein nicht
leeres Ziel. Die Quelle bleibt das Referenzsystem. Erst eine geprüfte Kopie
könnte nach gesondertem Auftrag als Wiederanlaufziel dienen.

Für die Bereinigung eines abgebrochenen eigenen Restore-Laufs denselben Befehl
mit `--cleanup-only` verwenden. Er akzeptiert nur den festgelegten Ziel-Namespace
mit passender gespeicherter UID, Zwecklabel und Laufkennung. Bei Abweichung
abbrechen und die Eigentümerschaft klären. Niemals pauschal Namespaces oder
Volumes entfernen. Nachher Namespace-/PV-Abwesenheit und gesunde Quelle prüfen.

Die Prüfung belegt Pod-Wechsel und Wiederherstellung auf einem neuen PVC im
selben lokalen Cluster. Sie ist kein Nachweis für Hostverlust, ein externes
Backupziel oder einen automatischen produktiven Wiederanlauf. Helm-Rollback
ersetzt keinen Datenrestore.
