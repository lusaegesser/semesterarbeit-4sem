# P09: geschützter lokaler Runner und Negativnachweise

Am 18.12.2026 wurden P09.3/P09.4 umgesetzt. Ein manuell freigegebener main-Lauf
erreichte die private API mit der eingeschränkten Deployment-Identität.
PR-/Branch-Zugriffe, unzulässige Environment-Nutzung und direkter main-Commit
wurden verweigert. Runner und Registrierung sind nach dem Lauf entfernt.

## Ausgangslage und Umsetzung

Basis: `1f0a5bfbf492331549219ad87ab560469178488a`, sauberer Arbeitsbaum.
Cluster, Chart und Namespace-Identität aus P08/P09.2 sind Vorleistung.
Neu sind private Workflow-Zulassung, Einmal-Runner, Start-/Bereinigungswerkzeug,
Branchschutz und tatsächliche positive/negative Laufnachweise.

Das private Steuerrepository `lusaegesser/setflow-deploy-control` wurde angelegt;
GitHub akzeptierte privaten Branchschutz und main-only-Environment. Damit ist
die benötigte Tarifverfügbarkeit praktisch bestätigt, ohne einen neuen Tarif
zu buchen oder eine genaue Abrechnungsstufe zu behaupten. Required Reviewers
für private Environments werden nicht als verfügbar vorausgesetzt; manueller
Dispatch und lokale Freigabe des konkreten Laufs bilden die Betreiberfreigabe.

Der Workflow wurde über den privaten [PR #1](https://github.com/lusaegesser/setflow-deploy-control/pull/1)
integriert: `fb556259a2c120534e8c36d52e48cb29a5b025db`.
Die im öffentlichen Projekt abgelegte Workflow-Datei ist bytegleich; SHA-256
und lokales Runner-Image stehen im [positiven Laufbeleg](2026-12-18-P09-runner.json).
Private Actions-Links sind nur für Berechtigte zugänglich; Ergebnis und Konfiguration
stehen bereinigt im öffentlichen Projekt zur Verfügung.

## Soll und Ist

| Prüfung | Soll | Ist |
| --- | --- | --- |
| main-Zulassung | Nur freigegebener Hauptbranch-Lauf lokal | [Lauf 50357703910](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/50357703910): deployment-access erfolgreich auf setflow-p09-run-50357703910 |
| Private API | Kein Admin-Zugang oder öffentliche Freigabe | Echter Zugriff aus Runner-Container; eigene ServiceAccount-Identität, eigenes Deployment lesbar; fremde Namespaces, PVC-Löschung und RBAC-Änderung verweigert |
| Pull Request | Kein lokaler Deployment-Job | [Eigener PR-Lauf 50357566881](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/50357566881): deployment-access skipped, keine lokale Runner-ID |
| Anderer Branch | Kein lokaler Job; Environment verweigert | [Negativlauf 50357562974](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/50357562974): deployment-access skipped; Environment-Job vor Runner-Zuweisung abgewiesen, Lauf absichtlich rot |
| Direkter main-Commit | Auch für Administrator verweigert | Identischer README-Schreibversuch im privaten Repo: HTTP 409, geschützter Branch verlangt PR; kein Commit erzeugt |
| Lokaler Launcher | PR-/Branch-Läufe vor Zugangserstellung verweigern | Beide tatsächlichen Negativ-Lauf-IDs lokal abgewiesen, kein Runner dafür erzeugt |
| Unveränderlicher Start-Hook | Abweichenden Kontext verweigern | Sechs Offline-Fälle: passende Freigabe erlaubt; PR, anderer Branch, öffentliches Repo, andere Lauf-ID und anderer Commit gesperrt |
| Namespace-Rechte | Bestehende Begrenzung wirksam | [18 Rechtefälle und API-/PodSecurity-Prüfung](2026-12-18-P09-rechte.json) erneut bestanden |
| Bereinigung | Kein Listener oder Zugangsdaten-Volume verbleibt | Container und Registrierung entfernt; 0 Runner im öffentlichen und privaten Repository |

Tabelle 01: Tatsächlich ausgeführte P09-Prüfungen vom 18.12.2026.

Python-Syntax, lokale Dokumentlinks und JSON geprüft; Steuerworkflow mit
actionlint 1.7.12 geprüft. Das eigene Runner-Label ist in `.github/actionlint.yaml`
deklariert; diese Lint-Konfiguration erteilt keine Runner-Berechtigung.

[Schutz- und Negativbeleg](2026-12-18-P09-schutz.json) mit Job-Zuordnung und
zurückgelesenen Schutzregeln. [Bereinigter Job-Logauszug](2026-12-18-P09-job-auszug.txt)
bestätigt den Start-Hook und den API-/Rechtecheck. Der eigene Negativtest-PR #2
wurde danach ohne Merge geschlossen. Ein durch den kontrollierten Branch-Test
erzeugter Push-Lauf wurde abgebrochen; er ist kein positiver Nachweis.

## Behobene Einrichtungsfehler

Vor Registrierung verhinderten Dateirechte zunächst das Lesen der Container-
Kubeconfig: root konnte bei entfernten Capabilities kein chown ausführen.
Die Datei wird jetzt direkt als Runner-Benutzer angelegt; keine Capabilities
wurden ergänzt. Windows-CRLF bei der stdin-Tokenübergabe wurde entfernt.

Der [erste positive Versuch 50356914229](https://github.com/lusaegesser/setflow-deploy-control/actions/runs/50356914229)
scheiterte vor den Jobschritten: GitHub akzeptiert keinen `.py`-Start-Hook.
Ein unveränderlicher `.sh`-Wrapper ruft nun Python auf; der neue Lauf ist erfolgreich.
Beide Vorbereitungsfehler und der rote Actions-Lauf werden nicht als Erfolg gezählt.

## Betrieb und Abgrenzung

[Betriebsanleitung](../Betrieb/runner-betrieb.md) enthält Start, Stopp, Secrets,
Wiederaufbau und Grenzen. Statt einer weiteren VM läuft ein nicht privilegierter
Container in der bestehenden Docker-Desktop-Linux-VM: keine Host-Mounts,
kein Docker-Socket, keine produktiven Daten; gemeinsamer Kernel bleibt ein Risiko.
Die private Netzmitgliedschaft ersetzt keine vollständige Egress-Firewall.

Beide Hauptbranches sind geschützt: PR-Pflicht, erfolgreiche Checks, Administratoren
einbezogen, Force-Push und Löschen gesperrt. Der private Runner ist nicht aus dem
öffentlichen App-Repository erreichbar. Im öffentlichen Projekt bleiben Tests und
Build auf GitHub-gehosteten Runnern. Es gibt keine behauptete externe Zweitprüfung.

Die produktiven Container e83c09495c81/eee508f4e78f, ihre Ports und der P08-App-Pod
blieben erhalten. Kein Image-Upgrade, Restore, PVC-Eingriff oder Router-Umbau.
Die vollständige App-Deploymentkette bleibt P10; P09 prüft ausschliesslich ihren
geschützten Zugang. Veröffentlichung und Jira-Abschluss folgen nach grüner PR-CI.
