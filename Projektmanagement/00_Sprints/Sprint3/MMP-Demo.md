# MMP-Demo und Übergabe – Vorbereitung

[Sprint 3](README.md) · [Soll/Ist](../../../Fachlich/Nachweise/2026-12-30-P12-soll-ist.md) ·
[Jira SEM4-61](https://lukas-saegesser.atlassian.net/browse/SEM4-61)

Stand 30.12.2026, Basis nach P11: `0c50458`. Diese Unterlage bereitet eine
beleggestützte Demo und deren kontrollierte technische Wiederholung vor.
Sie ist kein Protokoll einer bereits gehaltenen Präsentation, kein abgeschlossener
Sprint Review und kein MMP-Release. Der Vorschlag `v0.3.0` bleibt unveröffentlicht.

## Voraussetzungen und Versionen

Windows-Projektlaptop mit WSL 2/Docker Desktop, kubectl, kind und Helm;
GitHub-/GHCR-Zugang sowie Berechtigung für das private Steuerrepository.
Die genaue Cluster-Node-Referenz steht in
[`kind-p08.yaml`](../../../Fachlich/Anwendung/deploy/kind-p08.yaml), das Chart in
[`deploy/helm/setflow`](../../../Fachlich/Anwendung/deploy/helm/setflow/Chart.yaml).
Private Kubeconfigs, Freigabetokens und Archive werden nicht mit der Doku übergeben.
Ein neuer Betreiber benötigt eigene autorisierte Zugänge und eine sichere
Übergabe der synthetischen Fixture/Sicherung ausserhalb des Git.

| Gegenstand | Geprüfter Stand |
| --- | --- |
| Cluster und Kontext | `setflow-sem4-p08` / `kind-setflow-sem4-p08`, API nur Loopback |
| Quell-Namespace / Release | `setflow-p08` / `setflow-p08`, Revision 9 `deployed` |
| Quell-Image | P13, `sha256:d22fce7d5898002c83038a51f819bc9d1a9f129ac447a7eefe73b7836a89fec5` |
| Image-/Chart-Quell-CI der P10-Demo | P07: `45262807133`; P13/Chart: `50359613928` |
| Aktueller integrierter P11-Stand | `0c50458`, [CI 51940651654](https://github.com/lusaegesser/semesterarbeit-4sem/actions/runs/51940651654), 46 Tests, Container und Publish erfolgreich |
| Prüfdaten | 2 synthetische Sets, 2 Kommentare, 2 Freigaben, 2 stille WAV-Dateien |

Tabelle 01: Belegte Ausgangslage. Das veröffentlichte P11-Image ist nicht automatisch das im Cluster laufende Image.

## Beleggestützte Demo

Diese Variante benötigt keine neuen Betriebsänderungen. Für externe Leser
stehen bereinigte Dateien bereit; private Actions-Seiten benötigen eigene Rechte.
Die Reihenfolge zeigt Herkunft, Schutz, Auslieferung, Rückfall und Daten:

| Schritt | Zeigen | Erwartetes sichtbares Ergebnis |
| --- | --- | --- |
| 1 – CI und Image | [P07-Erfolg und Gegenversuch](../../../Fachlich/Nachweise/2026-11-23-P07-tests-ghcr.md), danach [P11-Hauptbranch-CI](https://github.com/lusaegesser/semesterarbeit-4sem/actions/runs/51940651654) | Tests/Container/Publish grün; beim absichtlichen Testfehler Publish übersprungen; Commit und Digest zugeordnet |
| 2 – Runner-Schutz | [P09-Schutzbeleg](../../../Fachlich/Nachweise/2026-12-18-P09-schutz.json) und [Prüfprotokoll](../../../Fachlich/Nachweise/2026-12-18-P09-runner-abschluss.md) | Geschützter main-Lauf zugelassen, PR-/anderer Branch nicht lokal ausgeführt; minimale Namespace-Rechte, Runner danach entfernt |
| 3 – Drei Deployments | P10-Belege [1](../../../Fachlich/Nachweise/2026-12-22-P10-deploy-1.json), [2](../../../Fachlich/Nachweise/2026-12-22-P10-deploy-2.json), [3](../../../Fachlich/Nachweise/2026-12-22-P10-deploy-3.json) | Revisionen 3–5, jeweils geprüfter Digest und automatischer HTTP-200-Health-Test |
| 4 – Rückfall | [P10-Verlauf und Fehlerprobe](../../../Fachlich/Nachweise/2026-12-22-P10-deployments-rollback.md), [History](../../../Fachlich/Nachweise/2026-12-22-P10-status.json) | Revision 6 als Versionsrückfall; absichtlicher Timeout in Revision 8, gesunde Atomic-Rückkehr als Revision 9 |
| 5 – Pod-Datenerhalt | [P11-Pod-Beleg](../../../Fachlich/Nachweise/2026-12-26-P11-pod-ersatz.json) | Andere Pod-UID, gleicher PVC, identische Daten und beide Freigaben weiterhin gültig |
| 6 – Restore | [P11-Restore](../../../Fachlich/Nachweise/2026-12-26-P11-restore.json), [Isolation](../../../Fachlich/Nachweise/2026-12-26-P11-isolation.json), [Abschluss](../../../Fachlich/Nachweise/2026-12-26-P11-abschluss.json) | Anderer PVC/PV, gleiche Integrität/Anzahlen/Audio-SHA-256; zusätzlicher Kommentar nur in Kopie; Kopie danach entfernt |
| 7 – Übergabe und Grenzen | [Vorabcheck vom 30.12.](../../../Fachlich/Nachweise/2026-12-30-P12-vorabcheck.json), Betriebsanleitungen und Risikoregister | Quelle aktuell bereit, Bestand unverändert, Archiv erneut verifiziert; kein behaupteter Hostverlust-/Produktivmigrationsnachweis |

Tabelle 02: Reproduzierbare Belegführung mit Originaldateien statt nachgestellten Ergebnissen.

Vorleistungen sind App, vorhandene Tests und ursprüngliches Sicherungswerkzeug.
Neue Semesterarbeitsleistungen sind gezielte Tests, Publish-Verknüpfung,
Kubernetes/Helm/Runner, Lauf-/Rollback-/Persistenznachweise und die
P11-Korrektur des Restore-Werkzeugs. Fehler und Wiederholungen stehen jeweils
im Originalprotokoll und werden bei der Demo nicht als Erfolg gezählt.

## Aktuellen Zustand lesend zeigen

Vom Repository-Hauptverzeichnis, ohne andere Kube-Kontexte oder produktive
Compose-Projekte zu verwenden:

```powershell
kubectl --kubeconfig .venv/p08-state/kubeconfig config current-context
kubectl --kubeconfig .venv/p08-state/kubeconfig -n setflow-p08 get deployment,pods,pvc
& .venv/p08-tools/windows-amd64/helm.exe --kubeconfig .venv/p08-state/kubeconfig `
  history setflow-p08 -n setflow-p08
```

Soll: genau der benannte Kontext, eine bereite Replik, gebundener Quell-PVC und
Revision 9 `deployed`, sofern seit dem dokumentierten Stand kein weiterer
freigegebener Lauf erfolgte. Abweichungen zuerst erklären; keinen Erfolg
aus einem alten Screenshot als aktuellen Zustand ausgeben.

Für eine App-Ansicht eine temporäre Weiterleitung an `127.0.0.1` gemäss
[Kubernetes-Betrieb](../../../Fachlich/Betrieb/kubernetes-helm.md#health-und-datenerhalt)
verwenden und danach beenden. Bei Screenshots keine privaten Freigabe-URLs,
Tokens, Kubeconfigs oder Zugangsdaten zeigen. Der aktuelle Testbestand hat
keinen eingerichteten Admin-Passworthash; nicht am produktiven Login ausweichen.

## Kontrollierte technische Wiederholung

Eine neue Live-Auslieferung ist eine separate Betreiberaktion. Vorher Kontext,
Namespace, Claim, Image-/Chart-CI, Sicherung und Rückfall prüfen. Historische
Revisionsnummern werden durch neue Läufe nicht wiederverwendet. Alte Publish-
Artefakte können ablaufen; dann einen regulären erfolgreichen Publish verwenden
und neue Herkunftsbelege dokumentieren, keine veränderlichen Tags nachträglich auflösen.

- **Deployment/Rollback:** [P10-Betriebsanleitung](../../../Fachlich/Betrieb/deployment-rollback.md)
  mit identischen Dispatch-/Launcher-Eingaben, konkreter Lauf-ID und Digestbindung.
  Einmal-Runner nur für den freigegebenen Hauptbranch-Lauf starten; nachher
  Container und Registrierung prüfen. Ein Rollback der App stellt keine DB zurück.
- **Pod/Restore:** [P11-Betriebsanleitung](../../../Fachlich/Betrieb/pod-restore.md)
  und `scripts/check_pod_restore.py`. Neuer Nachweispräfix, unveränderter
  synthetischer Ausgangsbestand und freier Ziel-Namespace sind erforderlich.
  Die geprüfte Fassung enthält die PVC-Metadatenkorrektur und wird im Hilfspod
  ausgeführt. Der Treiber stoppt die Quell-App vorübergehend für eine konsistente
  Sicherung; nur im isolierten Prüfstand einsetzen.
- **Abbruch:** Bei falschem Kontext, unklarer Herkunft, ungesunder Quelle oder
  unbekanntem Restore-Ziel stoppen. Keine weiteren Deployments, keine Quell-PVC-
  Löschung und keine pauschalen Prune-Befehle. Bereinigung nur für eigene
  eindeutig identifizierte Ressourcen gemäss den Betriebsanleitungen.

## Wiederaufbau und noch offene Übergabe

Code/Chart/Clusterkonfiguration lassen sich aus Git nach
[P08](../../../Fachlich/Betrieb/kubernetes-helm.md) wiederaufbauen. Danach
Namespace-/Zugangsschutz gemäss [P09](../../../Fachlich/Betrieb/deployment-zugang.md)
administrativ einrichten. Daten entstehen dadurch nicht neu: ein geprüftes
Archiv muss zuerst in ein leeres getrenntes Volume gemäss P11 wiederhergestellt
und funktional geprüft werden. Nicht sofort einen Treiber starten, der einen
vorhandenen P10/P11-Datenbestand voraussetzt.

Das Archiv auf demselben Laptop schützt nicht vor Laptop-Verlust. Ein externer
Backup-Speicher, die technische Rückmeldung und die tatsächliche MMP-Abnahme
bleiben offen. Schlussunterlagen, Hilfsmitteldeklaration, Burndown, Release,
Review-/Retro-Abschluss und Teams-Mitteilung gehören zu P12.3/P12.4.

Neue Ergebnis-Screenshots für P09–P11 sind noch ausstehend: Die Fenstersteuerung
scheiterte am 30.12. zweimal mit `failed to activate captured window`; ein
separater Browserzugang war nicht verbunden. Es wurden keine Ersatzbilder als
echte Screenshots ausgegeben. Bis zur Aufnahme und Sichtprüfung bleibt P12.2
in Arbeit; die technischen Belege und diese Demo-Vorbereitung sind vorhanden.
