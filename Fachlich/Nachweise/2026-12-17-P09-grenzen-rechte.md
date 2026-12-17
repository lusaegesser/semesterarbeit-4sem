# P09.1 und P09.2: Runner-Grenzen und Namespace-Zugang

Am 17.12.2026 wurden die GitHub-Einstellungen geprüft, die Runner-Grenze
festgelegt und eine eigene Deployment-Identität im isolierten P08-Cluster
eingerichtet. **P09.3 und P09.4 bleiben offen; P09 / SEM4-12 bleibt In Arbeit.**

## Umfang und Ausgangslage

Basis ist `0fd222783835ca4e293038088357c6faaec577b5`, der Arbeitsbaum war sauber.
Neue Leistung: Zugangsmanifeste und wiederholbare Rechteprüfung unter
`Fachlich/Anwendung/`. Cluster, Chart und laufende App sind Vorleistung aus P08.
Die [Betriebsanleitung](../Betrieb/deployment-zugang.md) enthält die genaue
Zulassung, Einrichtung, Zugangsdatenverwaltung und verbleibenden Grenzen.

## P09.1: tatsächliche GitHub-Prüfung

| Prüfung | Ergebnis am 17.12.2026 |
| --- | --- |
| Repository | Öffentlich, persönliches Konto lusaegesser; Hauptbranch main; administrative Leserechte vorhanden |
| Branchschutz | API meldet Branch not protected; Rulesets leer |
| Environments | Keine eingerichtet |
| Lokale Runner | 0 registriert |
| Actions | Aktiviert; alle Actions erlaubt, keine allgemeine SHA-Pinning-Pflicht |
| Fork-Workflow-Freigabe | first_time_contributors; keine vollständige Runner-Zulassung |
| Tarif | Kontotarif mit vorhandener API-Anmeldung nicht offengelegt; kein kostenpflichtiges Feature als verfügbar vorausgesetzt |

Tabelle 01: Lesend geprüfte Einstellungen, keine GitHub-Einstellung verändert.

Der [bereinigte API-Auszug](2026-12-17-P09-github.json) hält diese Einstellungen
mit Prüfzeitpunkt fest.

Die ausgewerteten API-Pfade waren `/repos/lusaegesser/semesterarbeit-4sem`,
`/branches/main/protection`, `/rulesets`, `/environments`, `/actions/runners`,
`/actions/permissions`, `/actions/permissions/fork-pr-contributor-approval`
und `/user`. Es wurden keine Tokens oder privaten Kontoinhalte dokumentiert.

Ergebnis: Kein dauerhafter allgemein erreichbarer Repository-Runner am öffentlichen
Projekt. Für P09.3 ist ein getrenntes privates Deployment-Steuerrepository mit
wirksamem Branch-/Environment-Schutz vorgesehen; Tarif und Berechtigungen dafür
sind vor Einrichtung nachzuweisen. Bis dahin bleibt der Runner unregistriert.
Eine Label-/if-Regel allein gilt nicht als Sicherheitsgrenze. Das ist ein
festgelegtes Schutzkonzept, noch kein Ende-zu-Ende-Nachweis der Jobzulassung.

## P09.2: Soll und Ist

Die administrative Einrichtung und die spätere Deployment-Identität sind getrennt.
Namespace `setflow-deploy-auth` enthält nur die neue Identität; Role und
RoleBinding gelten ausschliesslich im vorhandenen Namespace `setflow-p08`.
Beide Namespaces erzwingen Pod Security restricted/v1.36.

| Prüfung | Soll | Tatsächliches Ergebnis |
| --- | --- | --- |
| Manifeste | API akzeptiert Role/Binding, Identität und Namespace-Regeln | Server-Dry-Run und administrative Anwendung erfolgreich |
| Authentifizierung | Eigene Identität statt Admin-Impersonation | auth whoami bestätigt system:serviceaccount:setflow-deploy-auth:setflow-deployer mit echtem kurzlebigem Token |
| Rechte | Erforderliche eigene Ressourcen erlaubt, fremde/administrative Zugriffe verweigert | 18 Berechtigungsfälle bestehen; [bereinigter JSON-Nachweis](2026-12-17-P09-rechte.json) |
| Tatsächlicher API-Zugriff | Eigenes Deployment lesbar, fremde Bereiche gesperrt | Deployment-Name gelesen; Pods in default und Secrets im Identitäts-Namespace: Forbidden |
| Pod-Schutz | Sicherer Test-Pod zulässig, privilegierter Pod gesperrt | Beide per Server-Dry-Run geprüft; privilegierter Pod wegen PodSecurity abgewiesen; kein Test-Pod gespeichert oder gestartet |
| Zugangsdaten | Nur kurzlebiger eingeschränkter Zugang ausserhalb des Git | Zehn-Minuten-Token angefordert; private temporäre Kubeconfig entfernt; keine Admin-Credentials im Runner oder Git |
| Betrieb | App, Helm und produktive Container erhalten | Helm weiter deployed, Revision 2; dieselben App-/Health-Pod-Namen und produktiven Container-IDs/Ports vor/nach Prüfung |

Tabelle 02: Ausgeführte Prüfungen vom 17.12.2026; Skript mit Exit 0 abgeschlossen.

Verweigert sind unter anderem andere Deployments, PVC-Löschung, exec,
port-forward, RBAC-Änderung, Tokenausstellung sowie Node-/Namespace-Verwaltung.
Helm-Release-Secrets und Workloads im eigenen App-Namespace bleiben bewusst
eine gemeinsame Vertrauensgrenze. Die konkrete Upgrade-Verträglichkeit folgt P10.

Beim ersten Dry-Run war der neue Identitäts-Namespace noch nicht vorhanden;
ein Namespace-Dry-Run legt ihn nicht an. Nach separater administrativer Anlage
bestand die Prüfung. Im Prüfskript wurden Unterressourcen auf `--subresource`
umgestellt; der privilegierte Prüfkörper wurde so korrigiert, dass die
PodSecurity-Ablehnung statt einer vorgelagerten Feldvalidierung geprüft wird.
Erst der abschliessende erfolgreiche Lauf erzeugte den verlinkten Ergebnisstand.

## Verbleibende Arbeit

- P09.3: geschützte Runner-Zulassung und Tarifverfügbarkeit umsetzen, getrennte
  Arbeitsumgebung einrichten und private API-Erreichbarkeit prüfen.
- P09.4: PR-/Branch-Zulassung und Runner-Schutz im eingerichteten Ablauf mit
  sicheren Negativfällen nachweisen. Die lokalen Rechtefälle aus P09.2 ersetzen das nicht.
- P10/P11: Deployment, Smoke-Test, Rollback und Datenerhalt/Restore ausführen.

Kein Runner installiert, kein Deployment-Workflow ergänzt, kein Image aktualisiert,
kein produktiver Checkout oder Datenbestand geöffnet. Die P08-Helm-Installation
und die produktiven Container `e83c09495c81`/`eee508f4e78f` blieben erhalten.
Es wurde keine vollständige App-Testserie ausgeführt: App-Code, Chart und
CI-Workflow wurden nicht geändert; für diesen Teilumfang dienen API-Validierung
und die tatsächlich ausgeführte Berechtigungsprüfung als technische Checks.
