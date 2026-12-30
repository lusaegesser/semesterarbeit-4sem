# Geprüfte Deployments und Helm-Rollback

Stand 22.12.2026. Gilt ausschliesslich für `setflow-sem4-p08`, Namespace
`setflow-p08`, Release `setflow-p08` und dessen bestehenden PVC.
Der produktive Compose-Betrieb wird damit nicht umgestellt.
[P10-Nachweis](../Nachweise/2026-12-22-P10-deployments-rollback.md).

## Herkunft und Freigabe

```mermaid
flowchart LR
  CI[App-main: Tests und Containerprüfung] --> Publish[GHCR-Publish mit Digest-Beleg]
  Publish --> Gate[Privater Steuerworkflow: CI-Zulassung]
  Gate --> Freigabe[Lokale Freigabe der Lauf-ID und Eingaben]
  Freigabe --> Runner[Einmal-Runner ohne Host-Mounts]
  Runner --> Helm[Vorabcheck und Helm-Upgrade]
  Helm --> Health[Automatischer interner Health-Test]
  Helm --> Rollback[Expliziter oder automatischer Rückfall]
```

Abbildung 01: Umgesetzter P10-Ablauf; [Zugang und Grenzen](runner-betrieb.md).

`source_run_id` benennt einen erfolgreichen öffentlichen main-Lauf mit
`test`, `container` und `publish`. `chart_run_id` benennt den ebenfalls
erfolgreich geprüften Chart-Commit. Der lokale Launcher prüft zusätzlich
Repository, Workflow-Pfad und main-Abstammung, lädt dessen tatsächliches
Publish-Artefakt und bindet Commit, Digest und Chart an die lokale Freigabe.
Das Chart wird aus genau diesem Git-Commit gelesen. Es gibt keine neue
Auflösung eines veränderlichen Image-Tags. GitHub-Credentials bleiben auf dem Host.

Der GitHub-gehostete `control-policy`-Job prüft die CI-Abhängigkeiten vor
Zuweisung des lokalen Jobs. Fehlgeschlagene CI verhindert dessen Ausführung.
Eine gemeinsame Concurrency-Gruppe serialisiert alle Operationen;
`cancel-in-progress=false` verhindert den Abbruch eines laufenden Deployments.
Mehrere Dispatches trotzdem nacheinander auslösen, damit GitHub keine überzähligen
wartenden Läufe ersetzt. Der Containername pro Lauf verhindert doppelte lokale
Instanzen; die Bereinigung entfernt nur eine selbst erstellte Instanz.

## Vorabcheck und Sicherung

Vor dem ersten Schema-Upgrade: Zielkontext, Namespace und eigene Rechte prüfen,
synthetischen Bestand erfassen, Schreibzugriffe stoppen und DB/Uploads konsistent
sichern. Das Archiv ausserhalb des Git-Arbeitsbaums aufbewahren und verifizieren.
Für P10 erfolgte dies mit einem administrativ angelegten temporären Backup-Pod
am vorhandenen Test-PVC; der Runner erhält dafür keine exec- oder PVC-Schreibrechte.
Backup-Pod danach entfernen und App wieder starten. Keine produktiven Volumes verwenden.

Der Runner prüft eingeschränkte Identität, private API, Namespace-Einstellung,
PVC-Bindung und gesunde Ausgangsrevision. Deployment/Service müssen bereits
administrativ installiert sein. Für das bestehende Deployment wurde nur `watch`
ergänzt; keine neuen clusterweiten Rechte oder PVC-Verwaltungsrechte.
Gerendert wird mit den vorhandenen vollständigen Werten und dem geprüften
Digest. Helm-Lint und Kubernetes-Server-Dry-Run müssen bestehen. Der bestehende
Claim wird ausdrücklich referenziert; die gerenderten Ressourcen enthalten keinen PVC.

## Ausführung

Vom öffentlichen Repository-Hauptordner das aktuelle Runner-Image bauen:

```powershell
docker build -t setflow-p09-runner:local Fachlich/Anwendung/deploy/runner
```

Im privaten Steuerrepository **P09 Deployment access** auf `main` manuell starten:
`operation=deploy`, numerische `source_run_id` und `chart_run_id`,
`probe_environment=false`. Wenn `control-policy` grün ist und der lokale Job wartet:

```powershell
.venv/Scripts/python.exe Fachlich/Anwendung/scripts/run_deployment_runner.py `
  --run-id <Steuerlauf-ID> --operation deploy `
  --source-run-id <Image-CI-ID> --chart-run-id <Chart-CI-ID> `
  --admin-kubeconfig .venv/p08-state/kubeconfig `
  --output <bereinigter-Deployment-Beleg.json>
```

Eingaben im Dispatch und im lokalen Aufruf müssen übereinstimmen; der
nicht beschreibbare Start-Hook prüft sie vor den Jobschritten.
Das Upgrade verwendet die zuvor gerenderten Werte sowie `--reset-values`,
`--atomic --wait --timeout 45s`; die bisherigen Einstellungen bleiben durch
die vollständige Werteübernahme erhalten. Ein anschliessender `helm test --logs`
prüft automatisch den internen Service mit HTTP 200 und `status=ok`.
PVC-UID, Revision und tatsächlich konfigurierte Image-Referenz werden abgeglichen.
Ein Helm-Upgrade allein zählt ohne erfolgreichen Health-Test nicht als Erfolg.

Der Beleg enthält App-/Chart-Commit, beide CI-IDs, Image-Digest, Steuerlauf-URL,
Helm-Revision, Health-Ergebnis und Bereinigung. Er steht zusätzlich in der
Actions-Zusammenfassung. Abgelaufene Publish-Artefakte müssen durch einen neuen
erfolgreichen main-Publish ersetzt werden; nicht auf eine Tag-Neuauflösung ausweichen.

## Rückfall und Fehlerreaktion

Nur eine explizit bekannte gesunde Revision wählen. Im Dispatch `operation=rollback`,
`rollback_revision` und den CI-Beleg des damaligen Images angeben. Lokal dieselben
Werte mit `--operation rollback --rollback-revision <Revision>` übergeben.
Der Runner verlangt, dass der gespeicherte Digest dem geprüften Beleg entspricht
und auch die Zielrevision den vorhandenen Claim referenziert. Danach folgen
`helm rollback --wait --timeout 90s` und derselbe automatische Health-Test.

Bei Upgrade-Timeout übernimmt `--atomic` den Rückfall. Bleibt der Release
ungesund oder schlägt der anschliessende Health-Test fehl: Lauf als fehlgeschlagen
behandeln, keine weiteren Deployments starten, History/Readiness prüfen und eine
bekannte gesunde Revision ausdrücklich freigeben. Der Vorabcheck bricht bei
falscher Herkunft, falschem Kontext, ungültigem Rendering oder fehlenden Rechten ab.

`operation=failure-probe` ist ausschliesslich ein kontrollierter Negativfall im
fest vorgegebenen Test-Namespace. Ein unzugänglicher Datenpfad `/root/p10-denied`
lässt das Upgrade scheitern; der Test verlangt Fehler, wiederhergestellte vorherige
Werte und einen erfolgreichen Health-Test nach dem Atomic-Rückfall. Das ist kein
reguläres Deployment und wird nicht zu den drei Erfolgsläufen gezählt.

Ein Image-Rollback stellt keine Datenbank zurück. Die additive P13-Spalte bleibt
bei Rückkehr zu P07 erhalten; P07 zeigt einen Bereich nur als Startwert an.
Vor anderen Migrationen Kompatibilität erneut prüfen. Ein DB-Restore würde spätere
Änderungen verlieren und benötigt gestoppte Schreibzugriffe, eigene Sicherung
und gesonderte Freigabe. Isolierter Restore und Pod-Datenerhalt sind inzwischen
in [P11](pod-restore.md) nachgewiesen; das produktive Volume bleibt ausgenommen.

Nachweise für bestehendes Set, Freigabe, Kommentar, Audio/Teilabruf und UI können
mit `scripts/check_deployment_function.py` und der privaten synthetischen Fixture
über eine temporäre Loopback-Weiterleitung geprüft werden. Die Weiterleitung
wird danach beendet. Start/Stopp und Bereinigung des Einmal-Runners:
[Runner-Betrieb](runner-betrieb.md#start-stopp-und-bereinigung).
