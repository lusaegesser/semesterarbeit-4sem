# Deployment-Zugang und Runner-Grenzen

P09 ist am 18.12.2026 technisch abgeschlossen. Aktueller Ablauf:
[Einmaliger Deployment-Runner](runner-betrieb.md),
[Abschlussnachweis](../Nachweise/2026-12-18-P09-runner-abschluss.md).
Die Namespace-Rechte aus P09.2 gelten weiterhin. Der folgende GitHub-Abschnitt
hält die ursprüngliche Festlegung vom 17.12.2026 fest; sein damaliger offener
Stand wird durch den Abschlussnachweis ersetzt.

## GitHub und Zulassung – Planungsstand 17.12.2026

Das Projekt ist ein öffentliches Repository eines persönlichen GitHub-Kontos.
Am 17.12.2026: kein Branchschutz, keine Rulesets, kein Environment und kein
registrierter lokaler Runner. Die API legt den gebuchten Kontotarif mit der
vorhandenen Anmeldung nicht offen; ein kostenpflichtiger Tarif wird nicht vorausgesetzt.
Für öffentliche Repositories stehen Branchschutz und Environments laut GitHub
in allen aktuellen Tarifen zur Verfügung. Private Repositories benötigen dafür
mindestens Pro beziehungsweise einen passenden Organisationstarif.

Ein Environment schützt nur Jobs, die es tatsächlich referenzieren. Labels und
ein `if` im vorgesehenen Workflow verhindern keinen anderen Workflow mit
demselben `runs-on`. Daher wird am öffentlichen persönlichen Repository **kein
allgemein erreichbarer dauerhafter Repository-Runner registriert**. Auch die
Freigabe erstmaliger Fork-Beiträge ersetzt keine Workflow-Zulassung.

Für P09.3 ist als Zielweg ein getrenntes privates Deployment-Steuerrepository
vorgesehen: keine Fork-/PR-Ausführung auf dem lokalen Runner, nur der Betreiber
mit Schreibrecht, geschützter `main` und geschütztes Environment. Die dafür
erforderliche Tarifverfügbarkeit muss vor Einrichtung bestätigt werden. Ohne
wirksamen Schutz bleibt der Runner offline. Es wird hier weder ein zusätzliches
Repository erstellt noch ein Tarif gebucht. Eine Organisations-Runnergruppe mit
serverseitiger Freigabe eines konkreten Workflows wäre eine gesondert zu
prüfende Alternative; diese Funktion ist am persönlichen Repository nicht vorhanden.

| Grenze für die spätere Einrichtung | Festgelegte Regel |
| --- | --- |
| Quellstand | Nur geprüfter Commit des App-Hauptbranches; erfolgreicher Test-, Container- und Publish-Lauf im eigenen Repository; exakter Image-Digest |
| Steuerung | Deployment-Workflow ausschliesslich auf geschütztem main; keine PR-, pull_request_target- oder ungeprüften workflow_run-Inhalte lokal ausführen |
| Branchschutz | PR vor Integration, erfolgreiche test/container-Checks, kein Force-Push oder Löschen; Administratoren einbeziehen; keine erfundene Zweitfreigabe bei Einzelarbeit |
| Environment | Nur main zulassen, Betreiberfreigabe; Selbstfreigabe bei Einzelarbeit offen ausweisen; nicht als alleinige Runner-Zulassung behandeln |
| Ausführung | Eigene Linux-VM mit eigenem Benutzer und Arbeitsverzeichnis; kein Docker-Host-Socket, keine Windows-Laufwerke, Git-Credentials oder produktiven Mounts |
| Netzwerk | Nur nötige ausgehende Verbindungen und private Cluster-API; keine Router-/API-Freigabe; Erreichbarkeit aus der VM erst in P09.3 prüfen |
| Zugang | Nur kurzlebige Deployment-Kubeconfig; niemals P08-Admin-Kubeconfig in die Runner-VM kopieren |
| Betrieb | Vorzugsweise einmalige Runner-Instanz pro freigegebenem Job; danach Registrierung und Arbeitsverzeichnis bereinigen; ohne Freigabe kein Listener |

Tabelle 01: Zulassungs- und Betriebsgrenze, noch kein eingerichteter Runner.

Tests und Image-Build bleiben auf GitHub-gehosteten Runnern. P10 verbindet den
freigegebenen Deployment-Job mit dem geprüften Publish-Ergebnis. Heute gilt die
Ausführungsgrenze durch das Fehlen eines lokalen Runners; eine spätere
Ende-zu-Ende-Zulassung ist damit noch nicht nachgewiesen.

## Namespace-Rechte

Die eigene Identität `setflow-deployer` liegt in `setflow-deploy-auth`.
Eine RoleBinding gewährt ihr ausschliesslich die unten genannten Rechte in
`setflow-p08`. Im Identitäts-Namespace erhält sie keine Rollen. Ein von ihr
erstellter App-Pod kann dadurch nicht einfach ihren ServiceAccount verwenden:
ServiceAccounts sind an den jeweiligen Pod-Namespace gebunden.

| Ressource | Rechte und Zweck |
| --- | --- |
| Bestehendes Deployment und Service setflow-p08-setflow | get/update/patch; Deployment zusätzlich watch seit P10; keine Erstellung oder Löschung weiterer Deployments/Services |
| ReplicaSets | get/list/watch für den Rollout-Status |
| Bestehender PVC setflow-p08-setflow | Nur get; kein Löschen, Ändern oder neuer Claim |
| Secrets im App-Namespace | CRUD/list/watch für Helm-3-Revisionsspeicher; keine clusterweiten oder fremden Secrets |
| Pods und Pod-Logs im App-Namespace | Lesen, Erstellen und Löschen für Helm-Test/Status; Logs lesen; kein exec oder port-forward |
| RBAC, ServiceAccount-Token und Clusterressourcen | Keine Schreibrechte, keine Tokenausstellung, keine Node-/Namespace-Verwaltung |

Tabelle 02: Vorbereitete Rolle für die bereits administrativ installierte P08-App.

Helm benötigt dynamische Release-Secrets. RBAC kann deren Neuanlage nicht nach
Label oder Namenspräfix beschränken. Deshalb ist der gesamte App-Namespace eine
Vertrauensgrenze: dort keine fremden Anwendungen oder Geheimnisse betreiben.
Auch Workload-Rechte erlauben grundsätzlich die Nutzung dortiger Daten und
Secrets. Die Rolle ist keine Trennung zwischen einzelnen App-Datensätzen.
Der Namespace erzwingt zusätzlich Pod Security `restricted`, Version v1.36,
gegen privilegierte Pods und Host-Mounts. Dies ersetzt keine Netzwerkisolation.

Ein Helm-Erstinstallieren, Uninstallieren oder Chart mit zusätzlichen Ressourcen
ist mit dieser Rolle absichtlich nicht abgedeckt. Vor P10 prüfen, dass das
gerenderte Upgrade den bestehenden Claim nutzt (`persistence.existingClaim`)
und nur die freigegebenen Ressourcen benötigt. Die tatsächliche Helm-Upgrade-
Verträglichkeit ist im [P10-Nachweis](../Nachweise/2026-12-22-P10-deployments-rollback.md)
für die geprüften Images und den vorhandenen Claim belegt.

## Administrative Einrichtung und Prüfung

Nur lokal mit der eigenen Admin-Kubeconfig und nach Kontext-/Namensprüfung:

```powershell
$adminConfig = '.venv/p08-state/kubeconfig'
kubectl --kubeconfig $adminConfig config current-context
# Erwartet: kind-setflow-sem4-p08; Namespace muss vorhanden sein.
kubectl --kubeconfig $adminConfig get namespace setflow-p08
kubectl --kubeconfig $adminConfig apply -f Fachlich/Anwendung/deploy/access/p09-bootstrap.yaml
kubectl --kubeconfig $adminConfig apply -f Fachlich/Anwendung/deploy/access/p09-namespace-policy.yaml
kubectl --kubeconfig $adminConfig apply -f Fachlich/Anwendung/deploy/access/p09-rbac.yaml
```

Diese Einrichtung benötigt administrative Rechte; sie gehört nie in einen
Deployment-Job. Sie erstellt keine ClusterRole oder ClusterRoleBinding.
Die App und ihr PVC werden nicht neu installiert.

```powershell
.venv/Scripts/python.exe Fachlich/Anwendung/scripts/check_deployment_access.py `
  --admin-kubeconfig .venv/p08-state/kubeconfig `
  --output Fachlich/Nachweise/2026-12-17-P09-rechte.json
```

Die Prüfung fordert einen Token mit zehn Minuten Laufzeit an, erzeugt eine
Kubeconfig ohne Admin-Identität unter `%LOCALAPPDATA%/SetFlow/access-checks/`
und entfernt sie im Anschluss. Unter Windows ist das temporäre Verzeichnis
auf den ausführenden Benutzer begrenzt. Token werden nicht ausgegeben oder
in den Nachweis geschrieben; sie können bis zum Ablauf gültig bleiben.
Keine langlebigen ServiceAccount-Token-Secrets erstellen. Für spätere Jobs
muss die lokale Administration die zeitlich begrenzten Zugangsdaten bereitstellen;
der Runner erhält weder ein Token-Ausstellungsrecht noch eine Admin-Identität.

Zugang sperren: administrative RoleBinding `setflow-deployer` im App-Namespace
entfernen. Dann verliert die Identität ihre dortigen Rechte; App, PVC und
Namespace bleiben bestehen. Die ServiceAccount-Löschung würde zusätzlich die
zugehörigen Tokens ungültig machen. Keine dieser Bereinigungen wurde ausgeführt.

## Quellen

Am 17.12.2026 mit den tatsächlichen Einstellungen abgeglichen:

- [GitHub: Branchschutz und Tarifverfügbarkeit](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [GitHub: Environments und Grenzen](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)
- [GitHub: Runnergruppen und öffentliche Repositories](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/manage-access)
- [Kubernetes: RBAC-Vertrauensgrenzen](https://kubernetes.io/docs/concepts/security/rbac-good-practices/)
- [Kubernetes: kurzlebige ServiceAccount-Tokens](https://kubernetes.io/docs/concepts/security/service-accounts/)
