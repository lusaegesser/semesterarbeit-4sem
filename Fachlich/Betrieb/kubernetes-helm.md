# Lokale Kubernetes und Helm Umgebung

P08 nutzt einen eigenen kind-Cluster unter Docker Desktop/WSL 2. Cluster
`setflow-sem4-p08` und Namespace `setflow-p08` verwenden eigene Testdaten;
der bestehende Compose-Betrieb behält seine Ports und Volumes.

## Architektur und Ressourcen

```mermaid
flowchart LR
  Helm[Helm und kubectl auf Windows] -->|eigene Kubeconfig und Loopback API| Kind[kind Control Plane]
  GHCR[Geprüftes GHCR Image per Digest] --> App
  subgraph p08["Namespace setflow-p08"]
    Service[ClusterIP Service] --> App[Eine SetFlow Instanz]
    App --> PVC[Eigener ReadWriteOnce PVC]
  end
  Kind --> Service
  Browser[Lokaler Testzugriff] -->|temporäre Loopback Weiterleitung| Service
  Compose[Bisheriger Compose Betrieb mit eigenen Volumes]
```

Abbildung 01: Isolierte P08-Zielumgebung neben dem bisherigen Betrieb.

kind ist mit versionierter Konfiguration wiederaufbaubar und benötigt keine
Aktivierung oder Rücksetzung des globalen Docker-Desktop-Kubernetes-Clusters.
Es nutzt das vorhandene Linux-Docker unter WSL 2. Ein Knoten genügt für diese
lokale Semesterarbeit; Hochverfügbarkeit ist kein Antragsziel.

| Bereich | Konfiguration |
| --- | --- |
| Werkzeuge | kind 0.33.0, Helm 3.22.2, vorhandenes kubectl 1.36.1 |
| Kubernetes | Node-Image 1.36.4 per Digest in `deploy/kind-p08.yaml`; passende kubectl-Minorversion |
| Host und Docker | Rund 15,2 GiB Host-RAM; Docker-Pool rund 7,4 GiB und 16 logische CPUs |
| Ressourcenplanung | Rund 2 GiB RAM für den Testknoten einplanen; gemessener Ruhezustand rund 722 MiB |
| App | Request 100m CPU / 128Mi, Limit 500m / 512Mi; eine Instanz, Recreate-Strategie für SQLite |
| Speicher | Eigener 1Gi-Claim, StorageClass standard, ReadWriteOnce |
| Zugriff | ClusterIP; API an 127.0.0.1 mit dynamischem Port |

Tabelle 01: Ressourcen und Versionen.

Der Docker-Pool ist gemeinsam genutzt. Der lokale Provisioner speichert Daten
im kind-Knoten; die PVC-Grösse ist dort keine harte Disk-Quote.

## Werkzeuge und Zugangsdaten

kind und Helm wurden aus offiziellen Releases geladen und gegen die
veröffentlichten SHA-256-Prüfsummen geprüft:
[kind 0.33.0](https://github.com/kubernetes-sigs/kind/releases/tag/v0.33.0),
[Helm 3.22.2](https://github.com/helm/helm/releases/tag/v3.22.2).
Auf einem neuen Arbeitsplatz die Windows-AMD64-Dateien samt Prüfsummen beziehen
und unter `.venv/p08-tools/` bereitstellen. Kubeconfig und gerenderte Arbeitsdateien
liegen unter `.venv/p08-state/`; beide Ordner sind durch Git ignoriert.
Alle Befehle adressieren diese Kubeconfig ausdrücklich; globale Kontexte bleiben erhalten.

Vom Repository-Hauptordner:

```powershell
$kind = (Resolve-Path .venv/p08-tools/kind.exe).Path
$helm = (Resolve-Path .venv/p08-tools/windows-amd64/helm.exe).Path
$kubeconfig = Join-Path (Get-Location) '.venv/p08-state/kubeconfig'
$chart = 'Fachlich/Anwendung/deploy/helm/setflow'
```

## Einrichtung und Wiederaufbau

Vor Einrichtung Docker-Kontext, Container, Volumes, Netze und bestehende kind-Cluster
prüfen. Belegte Namen nur für die bereits geprüfte eigene Umgebung wiederverwenden.
Die folgenden Schritte gelten für einen neuen Cluster und leeren Namespace:

```powershell
docker ps
docker volume ls
& $kind get clusters
New-Item -ItemType Directory -Force .venv/p08-state | Out-Null
& $kind create cluster --name setflow-sem4-p08 `
  --config Fachlich/Anwendung/deploy/kind-p08.yaml --kubeconfig $kubeconfig --wait 180s
kubectl --kubeconfig $kubeconfig get nodes
kubectl --kubeconfig $kubeconfig create namespace setflow-p08
kubectl --kubeconfig $kubeconfig label namespace setflow-p08 `
  app.kubernetes.io/part-of=setflow purpose=p08-isolated
& $helm lint --strict $chart
& $helm template setflow-p08 $chart --namespace setflow-p08 |
  Set-Content .venv/p08-state/rendered.yaml -Encoding utf8
kubectl --kubeconfig $kubeconfig -n setflow-p08 apply --dry-run=server `
  -f .venv/p08-state/rendered.yaml
& $helm upgrade --install setflow-p08 $chart --kubeconfig $kubeconfig `
  --namespace setflow-p08 --wait --timeout 180s --history-max 5
& $helm test setflow-p08 --kubeconfig $kubeconfig --namespace setflow-p08 --logs
```

Bei Wiederverwendung zuerst den vorhandenen Zustand prüfen. In der tatsächlich
geprüften Installation ist der erhaltene Claim über
`--set persistence.existingClaim=setflow-p08-setflow` eingebunden. Diese Option
bei Updates dieses Releases weitergeben.

## Parameter und Sicherheit

`values.yaml` parametrisiert Image-Repository/Digest bzw. Tag, Datenverzeichnis,
Uploadlimit, Secure-Cookie, Speicherklasse/-grösse bzw. bestehenden Claim,
Service-Port und Ressourcen. Standard ist der geprüfte Digest aus P07-Lauf
45262807133. Das Schema verwirft fehlende Image-Kennungen und Uploadlimit 0.

Für Admin-Zugangsdaten wird über `admin.existingSecret` ausschliesslich ein
vorhandenes Secret mit Schlüssel `ADMIN_PASSWORD_HASH` referenziert. Keine
Passwörter oder Hashes in Helm-Werte schreiben; Helm speichert Release-Werte.
Die P08-Health-Installation benötigt keine Admin-Zugangsdaten. Für private
Registries stehen Secret-Referenzen über `imagePullSecrets` zur Verfügung.

Die App läuft als UID/GID 1000 ohne Privilegienerhöhung, ohne Capabilities und
mit schreibgeschütztem Root-Dateisystem. PVC und begrenztes `/tmp` sind
beschreibbar. Es wird kein ServiceAccount-Token eingebunden; der Namespace-
Standardaccount darf keine Pods auflisten. Runner-Rechte folgen in P09.

## Health und Datenerhalt

Startup-, Readiness- und Liveness-Probes verwenden `/health`. Der Helm-Test
prüft denselben Endpunkt über den internen Service auf HTTP 200 und
`{"status":"ok"}`. Sein abgeschlossener Pod bleibt für Logs erhalten und wird
vor einem erneuten Helm-Test ersetzt.

Vorübergehender Zugriff vom Laptop:

```powershell
kubectl --kubeconfig $kubeconfig -n setflow-p08 port-forward `
  --address 127.0.0.1 service/setflow-p08-setflow :8000
```

Den ausgegebenen Host-Port verwenden und die Weiterleitung danach mit Strg+C
beenden. Es gibt weder NodePort noch Ingress oder neue Router-Freigaben.

`helm.sh/resource-policy: keep` erhält einen vom Chart erstellten PVC beim
Helm-Uninstall. Namespace-, PVC- oder Cluster-Löschung und Laptop-Ausfall bleiben
Datenverlustrisiken; vor solchen Eingriffen sichern. Wiederaufbau stellt die
Konfiguration bereit, Daten benötigen eine separat geprüfte Sicherung.
Pod-Ersatz und isolierter Restore sind unter [P11](pod-restore.md) nachgewiesen,
Deployment/Rollback unter [P10](deployment-rollback.md). Die Testumgebung
bleibt aktiv; der P08-Installationsdigest ist ein historischer Ausgangsstand.
Aktueller Demo-Stand und Wiederaufbaugrenzen stehen in der
[MMP-Vorbereitung](../../Projektmanagement/00_Sprints/Sprint3/MMP-Demo.md).

## Quellen

- [kind Konfiguration](https://kind.sigs.k8s.io/docs/user/configuration/)
- [Helm Charts](https://docs.helm.sh/docs/topics/charts/)
- [Kubernetes Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/)
- [ServiceAccount-Token konfigurieren](https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/)
