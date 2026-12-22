# Entscheidungsprotokoll

## 26.10.2026 – Gemeinsames Repository

Code, Pipeline und Dokumentation werden im Repository `semesterarbeit-4sem`
geführt. Die Git-Historie und die Vorleistungen der Anwendung bleiben erhalten.
Der bisherige produktive Betrieb bleibt bis zu einer gesonderten Umstellung bestehen.

## 26.10.2026 – Technische Zielumgebung

GitHub-gehostete Runner übernehmen Tests und Image-Builds. GHCR speichert
Commit-gekennzeichnete Images. Ein lokaler Runner deployt mit Helm in einen
lokalen Kubernetes-Cluster. Die Kubernetes-API bleibt privat.
Die Cluster-Variante wird bei der Umsetzung begründet.

## 26.10.2026 – Dokumentationsstruktur

Die Startseite verlinkt die Hauptbereiche Projektmanagement und Fachliches.
Sprintberichte enthalten Planning, Review und Retrospektive.
Details und Nachweise werden in den jeweiligen Bereichen geführt.

## 26.10.2026 – Technische Ablage

App, Oberfläche, Tests, Skripte und Containerdateien liegen gemeinsam unter
`Fachlich/Anwendung/`. Dadurch bleiben ihre relativen Pfade und der
Docker-Buildkontext konsistent. Die GitHub-Workflows verwenden diesen Arbeitsordner.
Eine pytest-Konfiguration hält die Importpfade auch beim gezielten Testaufruf stabil.

Compose erhält das Projekt `setflow-semesterarbeit` und das Standardvolume
`setflow-semesterarbeit-data`, um die bisherige Datenablage nicht versehentlich
zu verwenden. Bestehende Betriebsdaten werden durch diese Änderung nicht migriert.

## 26.10.2026 – GitHub Flow

Kurze Aufgabenbranches, Conventional Commits und Pull Requests bilden den
Änderungsprozess. Eigenprüfung und unabhängiges Review werden unterschieden.
Releases folgen nach tatsächlicher Abnahme. Die Regeln stehen unter
`.github/CONTRIBUTING.md`.

## 23.11.2026 – Publish nach geprüften Hauptbranch Tests

Der vorhandene Workflow wird um einen abhängigen GHCR-Job erweitert.
Publish setzt erfolgreiche pytest- und Container-Jobs sowie `main` im eigenen
Repository voraus. Nur dieser Job erhält Package-Schreibrechte; Anmeldung mit
`GITHUB_TOKEN` statt persönlichem Token. Vollständiger Commit-Tag, laufbezogener
Tag und Digest verbinden Quellstand, Lauf und Image. Für spätere Deployments
ist der Digest massgeblich, da ein erneuter Build einen Commit-Tag verändern kann.

Ein manueller Hauptbranch-Lauf kann einen temporären pytest-Fehler einschalten.
Der Publish-Pfad bleibt grundsätzlich derselbe; ausschliesslich die fehlgeschlagene
Testabhängigkeit verhindert Publish. Dadurch muss für den negativen Nachweis
kein absichtlich defekter App-Commit in den Hauptbranch integriert werden.

## 09.12.2026 – Eigener kind Cluster für die lokale Zielumgebung

Ein benannter kind-Cluster nutzt das vorhandene Linux-Docker unter WSL 2.
Er ist per Konfiguration wiederaufbaubar, ohne den globalen Desktop-Cluster
umzustellen. Kubernetes 1.36.4 ist per Node-Digest festgelegt und passt zur
kubectl-Minorversion 1.36. API an Loopback, eigene Kubeconfig und Namespace
setflow-p08 trennen die Umgebung vom Compose-Betrieb. Die verfügbaren rund
7,4 GiB Docker-RAM reichen für den gemessenen einzelnen Testknoten aus.

Helm verwendet ein geprüftes P07-Image per Digest, einen eigenen ReadWriteOnce-
Claim und eine App-Instanz mit Recreate-Strategie für SQLite. Die App läuft
unprivilegiert ohne ServiceAccount-Token. Lokaler Claim und keep-Policy
ersetzen keine Sicherung bei Cluster-/Laptop-Verlust. Ablauf und Grenzen:
`Fachlich/Betrieb/kubernetes-helm.md`.

## 10.12.2026 – BPM-Bereich als optionale Endspalte

Der bestehende ganzzahlige BPM-Wert bleibt der Startwert; `bpm_end` ist optional.
Damit bleiben alte Datensätze und Einzelwert-Payloads nutzbar. Die Oberfläche
übersetzt Einzelwert oder Bereich in diese beiden Felder. Genre bleibt unverändert,
da die vorhandene Kommatrennung mehrere Genres bereits unterstützt.

Für die einzelne SQLite-Instanz genügt eine kleine additive Startmigration.
Vor dem Ergänzen der Spalte wird eine SQLite-Sicherung erstellt und auf Integrität
geprüft; bei Fehler bricht der Start ab. Eine vollständige Restore-Prüfung und
produktive Migration werden damit nicht vorweggenommen. Grenzen und lokale
Ergebnisse stehen im [P13-Nachweis](Nachweise/2026-12-10-P13-design-bpm.md).

## 17.12.2026 – Deployment-Identität und Runner-Vertrauensgrenze

Die Deployment-Identität liegt in einem eigenen Namespace, ihre Rolle nur im
App-Namespace. So kann ein App-Pod nicht denselben ServiceAccount verwenden.
Helm-Revisions-Secrets bleiben Teil der App-Namespace-Vertrauensgrenze;
PVC-Löschung, RBAC-Verwaltung und Tokenausstellung sind ausgeschlossen.
Pod Security restricted begrenzt die erlaubten Workloads zusätzlich.

Am öffentlichen persönlichen Repository wird kein allgemein erreichbarer
dauerhafter Repository-Runner registriert. Ein getrenntes privates Steuerrepository
mit verifiziertem Branch-/Environment-Schutz ist für P09.3 vorgesehen; die
Tarifverfügbarkeit ist dafür noch zu klären. Die aktuelle Teilumsetzung
registriert keinen Runner. [Grenzen und Prüfergebnisse](Nachweise/2026-12-17-P09-grenzen-rechte.md).

## 18.12.2026 – Privates Steuerrepository und Einmal-Runner

Die benötigten privaten Branch-/Environment-Funktionen wurden erfolgreich
konfiguriert. Ein privates Steuerrepository begrenzt die Registrierung;
das öffentliche App-Repository erhält keinen lokalen Runner. Ein manueller
Dispatch und die lokale Freigabe einer konkreten Lauf-ID ersetzen keine
unabhängige Prüfung, bilden aber die Betreiberfreigabe bei Einzelarbeit.

Statt einer zusätzlichen VM wird ein kurzlebiger, nicht privilegierter Container
in der vorhandenen Docker-Desktop-Linux-VM genutzt. Das spart Ressourcen;
gemeinsamer Kernel und fehlende vollständige Egress-Firewall bleiben Grenzen.
Keine Host-Mounts, Docker-Sockets oder produktiven Daten. Namespace-Rechte,
Pod Security und Lauf-/Commit-gebundener Start-Hook ergänzen die Trennung.
[Nachweis und verbleibende Grenzen](Nachweise/2026-12-18-P09-runner-abschluss.md).

## 22.12.2026 – Publish-Beleg und Chart getrennt an die Auslieferung binden

Image- und Chart-Herkunft werden durch erfolgreiche main-CI-Läufe belegt.
Der Image-Digest stammt aus dem tatsächlichen Publish-Artefakt; das Chart aus
dem expliziten Git-Commit. Dadurch kann der alte geprüfte P07-Digest mit dem
bereits geprüften Helm-Chart ausgerollt und als gesunde Rückfallrevision genutzt
werden. Tags werden nicht erneut aufgelöst. Eine gemeinsame Concurrency-Gruppe
und die konkrete lokale Lauf-Freigabe begrenzen parallele Änderungen.

Der bestehende PVC wird als vorhandener Claim referenziert; Runner dürfen ihn
nicht verwalten. Vor dem P13-Schemawechsel wurde synthetisch gesichert.
Image-Rückfall und Datenrestore bleiben getrennt. Die kontrollierte Fehlerprobe
nutzt nur den Test-Namespace; der produktive Compose-Betrieb bleibt ausgenommen.
[Tatsächliche Ergebnisse](Nachweise/2026-12-22-P10-deployments-rollback.md).
