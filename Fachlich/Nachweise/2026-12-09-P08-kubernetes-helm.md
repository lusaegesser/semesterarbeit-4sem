# P08 Kubernetes und Helm Prüfung

Am 09.12.2026 wurde SetFlow mit einem geprüften P07-Image per Helm in einem
eigenen lokalen Kubernetes-Cluster installiert. Pod und PVC sind bereit;
interner und temporärer Loopback-Health-Test sowie `helm test` bestehen.
Der [bereinigte Ressourcenstatus](2026-12-09-P08-status.json) enthält die
tatsächlichen Einstellungen und den Image-Digest.

## Voraussetzung und Trennung

ASUS TUF Gaming A17, Windows/WSL 2, Docker Engine 29.8.2 mit Linux-Containern;
rund 7,4 GiB Docker-RAM und 16 logische CPUs. Rund 281 GiB Host-Speicher frei.
Vorher gab es keinen kind-Cluster und keinen kubectl-Kontext.
kind 0.33.0 und Helm 3.22.2 wurden nach SHA-256-Abgleich lokal bereitgestellt;
kubectl 1.36.1 war vorhanden.

| Objekt | Tatsächliche Trennung |
| --- | --- |
| Cluster | setflow-sem4-p08, ein Kubernetes-1.36.4-Knoten; eigenes Netz kind, 172.19.0.0/16 |
| Bisheriges Netz | Compose bleibt auf dj-set-archive_default, 172.18.0.0/16 |
| API | https://127.0.0.1:57644, keine öffentliche Freigabe |
| Namespace | setflow-p08, vor Anlage frei, Projekt-/Zwecklabels gesetzt |
| Speicher | Neuer Claim setflow-p08-setflow, 1Gi/RWO/standard, Bound; keine produktiven Mounts |
| Service | ClusterIP, kein NodePort/Ingress; temporär nur 127.0.0.1:61878 weitergeleitet |
| Zugangsdaten | Eigene ignorierte Kubeconfig; globaler kubectl-Kontext bleibt unverändert leer |

Tabelle 01: Kollisionsprüfung und Isolation.

Die produktiven Container `e83c09495c81` und `eee508f4e78f` liefen vorher/nachher
mit denselben Portbindungen weiter. Die drei Betriebsvolumes blieben erhalten;
neu kam nur die kind-Knotenablage hinzu. Alt-Checkout, Router und produktive
Daten wurden nicht verändert.

## Soll Ist der Prüfungen

| Prüfung | Soll | Ist |
| --- | --- | --- |
| Helm lint | Gültiger Chart | Strict-Lint: 1 Chart, 0 Fehler |
| Parametervariante | Tag, bestehender Claim und Secret-Referenz renderbar | Erfolgreich, keine Secret-Werte erzeugt |
| Ungültige Werte | Vor Installation abweisen | Fehlende Digest-/Tag-Kennung, Limit 0 und admin.password verworfen |
| Kubernetes-Validierung | Manifest akzeptiert | Server-Dry-Run erfolgreich |
| Installation | Bereiter Release | deployed, Revision 2; App 1/1 Ready, 0 Restarts |
| Image | Exakter P07-Digest | Spec und Runtime: sha256:808356800158441198f5c4b939a19064e9c338973fd05d638db27b143dd75293 |
| Health intern | Service erreichbar | HTTP 200, status=ok |
| Health vom Laptop | Loopback-Service erreichbar | Health 200, Startseite 200, Gastabfrage /tracks/ 401 |
| Helm-Test | Wiederholbarer Service-Smoke-Test | Succeeded, PASS-Meldung, Exit 0 |
| Speicher/Rechte | Eigener beschreibbarer PVC ohne API-Token | UID 1000; synthetische Datei geschrieben/gelesen und entfernt; DB vorhanden; Token nicht vorhanden |
| API-Rechte | Kein Pod-Lesezugriff für Standardaccount | auth can-i list pods mit App-Standardaccount: no |

Tabelle 02: Tatsächliche Ergebnisse vom 09.12.2026.

Die Portweiterleitung wurde danach beendet. Der Control-Plane-Container belegte
im gemessenen Ruhezustand rund 722 MiB. Ressourcenlimits stehen im Statusnachweis.

## Behobener Startfehler

Helm renderte das Uploadlimit zunächst als `1e+09`; die App meldete bei der
Ganzzahlkonvertierung einen ValueError. Die Vorlage verwendet jetzt
`int64 | quote` und erzeugt `1000000000`. Der unvollständige Test-Release wurde
entfernt; Helm bestätigte den Erhalt des eigenen PVC durch die keep-Policy.
Die Neuinstallation verwendete denselben Claim. Danach wurde der wiederholbare
Helm-Test ergänzt und erfolgreich ausgeführt.

## Ergebnis und Abgrenzung

Die vier fachlichen Akzeptanzkriterien von SEM4-11 sind lokal belegt.
[Betriebsanleitung](../Betrieb/kubernetes-helm.md) mit Architektur, Parametern
und Wiederaufbau ist vorhanden. Anwendungslogik und bisherige Tests bleiben
Vorleistungen; neu sind kind-Konfiguration, Helm-Chart und P08-Nachweise.

Runner, automatisches Deployment, Rollback und vollständige Pod-/Backup-/Restore-
Nachweise folgen in P09–P11. Die Testumgebung bleibt aktiv. Chart, Konfiguration
und Prüfprotokoll werden gemeinsam über den Aufgaben-PR veröffentlicht;
Commit und CI-Nachweis sind im Jira-Vorgang SEM4-11 verlinkt.

## Visueller Ergebnisnachweis

Ergänzung vom 14.12.2026 zum abgeschlossenen Sprint-2-Review.

![Laufende Helm-Installation und erfolgreicher Health-Test](../../Projektmanagement/02_Bilder/2026-12-14-p08-helm-health.png)

Quelle: [Lokale P08-Umgebung – dokumentierter Prüfablauf](https://github.com/lusaegesser/semesterarbeit-4sem/blob/main/Fachlich/Betrieb/kubernetes-helm.md#health-und-datenerhalt), eigener Screenshot, bereitgestellt am 14.12.2026.

*Abbildung 01: Laufende Helm-Installation und erfolgreicher Health-Test.*

Die Aufnahme vom 14.12.2026 zeigt Release `setflow-p08` mit Status `deployed`, den App-Pod `1/1 Running`, den PVC `Bound` und den erneut erfolgreichen Helm-Test mit HTTP 200. Sie ergänzt den ursprünglichen Nachweis vom 09.12.; es wurde kein Upgrade ausgeführt.

## Abbildungsverzeichnis

- Abbildung 01: Laufende Helm-Installation und erfolgreicher Health-Test.
