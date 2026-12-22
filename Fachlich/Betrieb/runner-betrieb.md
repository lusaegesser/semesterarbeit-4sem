# Einmaliger Deployment-Runner

Stand 22.12.2026. P09 schützt den Zugang zur isolierten P08-Umgebung;
P10 ergänzt [digestgebundene Deployments und Rollback](deployment-rollback.md).
[Abschlussnachweis](../Nachweise/2026-12-18-P09-runner-abschluss.md).

## Vertrauensgrenze

Der Runner ist ausschliesslich am privaten Repository
`lusaegesser/setflow-deploy-control` registriert, niemals am öffentlichen
App-Repository. Nur Lukas hat dort Schreibrechte. Die öffentliche Kopie von
`Anwendung/deploy/runner/access-check.yml` entspricht dem ausgeführten
Steuerworkflow; der Launcher vergleicht beide Dateien bytegenau vor jedem Start.
Externe Leser benötigen für die privaten Actions-Links eine gesonderte
Leseberechtigung; die bereinigten Ergebnisse liegen im öffentlichen Projekt.

Beide Hauptbranches verlangen PRs und erfolgreiche Checks, auch für den
Administrator; Force-Push und Löschen sind gesperrt. Im App-Repository sind
`test`/`container` erforderlich, im Steuerrepository `control-policy`.
Bei Einzelarbeit wird keine unabhängige Zweitfreigabe vorgetäuscht.

Das private Environment `setflow-p09` erlaubt nur den Branch `main`, keine Tags.
Eine tarifabhängige Required-Reviewer-Regel wird nicht vorausgesetzt. Die
Betreiberfreigabe erfolgt durch manuellen Dispatch und anschliessende lokale
Startfreigabe für genau dessen Lauf-ID und Commit. Dafür ist kein Listener
dauerhaft aktiv. Das Environment allein ist keine Runner-Zulassung.

Der öffentliche App-Workflow führt Tests und Image-Build weiterhin auf
GitHub-gehosteten Runnern aus. Im privaten Steuerworkflow laufen PRs und
Branch-Prüfungen ebenfalls nur dort; `deployment-access` wird für diese Ereignisse
übersprungen. Der lokale Launcher verweigert sie zusätzlich vor Tokenausstellung.

## Arbeitsumgebung und Zugangsdaten

Statt einer zusätzlichen Linux-VM wird die vorhandene Docker-Desktop-Linux-VM
mit einem separaten kurzlebigen Runner-Container verwendet. Das erfüllt die
getrennte Arbeitsumgebung bei geringerem Ressourcenbedarf. Es ist keine eigene
VM-Sicherheitsgrenze: Kernel und Docker-Engine werden weiterhin geteilt.
Der Container läuft als UID 1001 ohne zusätzliche Gruppen, mit allen Linux-
Capabilities entfernt, `no-new-privileges`, 768 MiB RAM, einer CPU und PID-Limit.
Er hat keine Host-Mounts, keinen Docker-Socket, keine Windows-Laufwerke und
keine produktiven Daten. Es gibt keinen lokalen Checkout von PR-Code.

Das offizielle Runner-Basisimage ist per Digest fixiert. kubectl 1.36.1 und
Helm 3.22.2 werden gegen die offiziellen SHA-256-Dateien geprüft. Für einen
freigegebenen Lauf wird genau die lokale Image-ID gestartet. Vor späteren
Läufen das Runner-Basisimage auf Aktualität prüfen und Änderungen erneut testen;
`--disableupdate` verhindert Änderungen während des geprüften Einmallaufs.

Die lokale Administration erzeugt einen 20-Minuten-ServiceAccount-Token aus
P09.2. Nur die eingeschränkte Kubeconfig wird per stdin in das flüchtige
Container-Dateisystem geschrieben, nicht in ein Host-Volume oder Git. Die
Admin-Kubeconfig und GitHub-Anmeldung bleiben auf dem Host. GitHub-Registrierung
erfolgt mit kurzlebigem Registrierungstoken; der lokale Runner erhält keinen PAT.
Ein root-eigenes Freigabedokument und nicht beschreibbare Start-Hooks binden
Repo, Ereignis, main-Ref, Workflow, Lauf-ID und Commit vor den Jobschritten.

Der Runner nutzt das bestehende private Netz `kind` und spricht die Cluster-API
über `https://setflow-sem4-p08-control-plane:6443` mit CA-Prüfung an.
Es werden weder Ports veröffentlicht noch Router-Regeln eingerichtet. Die
Windows-API bleibt auf Loopback. Die Netzmitgliedschaft ist keine vollständige
Egress-Firewall; nur freigegebener Betreiber-Code darf hier laufen. RBAC und
Pod Security restricted bleiben zusätzliche Grenzen im Cluster.

## Start, Stopp und Bereinigung

Vom Hauptordner des öffentlichen Projekts; Docker Desktop und P08-Cluster müssen laufen:

```powershell
docker build -t setflow-p09-runner:local Fachlich/Anwendung/deploy/runner
```

Im privaten Steuerrepository den Workflow **P09 Deployment access** auf `main`
manuell starten (`probe_environment=false`). Erst wenn `control-policy` erfolgreich
ist und `deployment-access` wartet, die angezeigte Lauf-ID lokal freigeben:

```powershell
.venv/Scripts/python.exe Fachlich/Anwendung/scripts/run_deployment_runner.py `
  --run-id <freigegebene-Lauf-ID> `
  --admin-kubeconfig .venv/p08-state/kubeconfig `
  --output <bereinigter-Nachweis.json>
```

Der Launcher prüft private Repo-Zuordnung, Branchschutz, Environment-Zulassung,
Hauptbranch-Commit und Workflow-Inhalt, bevor er eine eingeschränkte Identität
erzeugt. Die private API muss bereits vor Registrierung erreichbar sein.
Der Runner ist `--ephemeral`; nach einem Job oder Fehler entfernt der Launcher
Container und gegebenenfalls verbliebene GitHub-Registrierung. Damit verschwinden
Arbeitsverzeichnis und Container-Kubeconfig. Tokens können bis Ablauf gültig bleiben.
Der Launcher wartet höchstens zehn Minuten; Strg+C führt ebenfalls durch den
Bereinigungsblock. Nach einem Host-Absturz die benannte Instanz
`setflow-p09-run-<Lauf-ID>` und deren Registrierung ausdrücklich prüfen und entfernen.

Nachkontrolle: keine P09-Runner in den Repository-Einstellungen und kein
`setflow-p09-run-*`-Container in `docker ps -a`. Das lokale Runner-Image bleibt
für den Wiederaufbau gespeichert. Sperrung der Deployment-Identität und
Namespace-Rechte: [Zugangsverwaltung](deployment-zugang.md#namespace-rechte).

## Quellen und Grenzen

- [GitHub Job-Start-Hooks](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/run-scripts)
- [GitHub ephemere Runner](https://docs.github.com/en/actions/reference/runners/self-hosted-runners)
- Branchschutz, Tarif- und Namespace-Grundlagen: [Zugangsverwaltung](deployment-zugang.md#quellen).

Der Ablauf wurde mit dem eigenen kontrollierten PR getestet, nicht mit fremdem
Code. Schutz gegen böswillige Betreiber oder kompromittierte Host-Administratoren
ist keine zugesicherte Eigenschaft. Helm-Operationen erfordern zusätzlich die
P10-Freigabe von Quell-CI, Chart-CI und gegebenenfalls Rückfallrevision.
