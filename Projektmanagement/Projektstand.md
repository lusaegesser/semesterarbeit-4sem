# Projektstand – 09.12.2026

## Erledigt

- Repository und Dokumentation gegliedert; Änderungen vom 26.10.2026 in `main` integriert.
- Vorarbeiten von den drei technischen Umsetzungssprints getrennt.
- Sprint 1 auf Test-/CI-Prüfung und Testergänzung ausgerichtet; Review/Retro begleiten die Umsetzung.
- Story Points und MoSCoW in Planning, Backlog und Jira; keine Stundenaufwände.
- Vorarbeits-Stories samt Unteraufgaben aus dem laufenden Jira-Sprint entfernt.
- Sprintziel aktualisiert; Start, Ende und Bearbeitungsstatus beibehalten.
- Spätere Auswertungen als leere Platzhalter vorbereitet.
- Sprint-1-Planning abgeschlossen und über Teams abgegeben; Jira-Zugriff der Dozierenden eingerichtet.
- GitHub-Startseite im Teams-Kanal verlinkt.
- Veröffentlichungsprüfung durchgeführt; bestehende Historie und Metadaten werden beibehalten.

- Risikomatrix, SWOT-Analyse und Sprint-Zeitachse erstellt und eingebunden.
- P03 fachlich geprüft: 20 bestehende Tests und isolierter Container-Smoke-Test
  bestanden; beide GitHub-Jobs für Commit `68d506d` erfolgreich. Abdeckung und
  Passwort-Unit-Testlücke für P04 sind im [Prüfprotokoll](../Fachlich/Nachweise/2026-10-27-P03-tests-ci.md)
  dokumentiert. Tests und Workflow bleiben Vorleistung.

- P03 / SEM4-6 abgeschlossen (Jira: Erledigt); Ergebnis im Sprint-1-Review erfasst.
- P04 / SEM4-7 und Unteraufgaben abgeschlossen: sieben neue Passwort-Unit-Testfälle
  zu A02, insgesamt 27 Tests lokal und Container-Smoke-Test bestanden.
  Commit `22b3560`, GitHub-CI erfolgreich; [Nachweis](../Fachlich/Nachweise/2026-11-04-P04-passworttests.md).

- P13 / SEM4-34 (Sprint 2, 3 SP) und P14 / SEM4-35 (Sprint 3, 8 SP) als Could
  ergänzt: App-Weiterentwicklung als praktischer CI-/CD-Nachweis nach den Must-Zielen.

- SetFlow-Titelbild erstellt und auf Repository-Startseite sowie im App-Kopf eingebunden.
  Die übrige App-Gestaltung bleibt P13 in Sprint 2.

- Laufende Compose-App am 04.11.2026 mit SetFlow-Titelbild aktualisiert.
  Health, Startseite und Bilddatei geprüft; bestehendes Datenvolume beibehalten.

- P06: Eigenreview und Retro-Massnahme am 10.11.2026 bestätigt.
- MVP-Demo und Release-Notes ohne Teams-Nachricht dokumentiert.

- Sprint-1-Review und Retro abgeschlossen; Burndown und Starfish eingebunden.
  Alle drei Stories und 12 Story Points sind erledigt.

- Sprint 1 in Jira geschlossen; Grafikquellen unter allen eingebundenen Abbildungen ergänzt.

- Sprint 2 detailliert geplant: 16 SP Must und 5 SP Could, zwölf Jira-Unteraufgaben.
  Test-Vorabcheck aus der Retro und BPM-Bereiche in P13 berücksichtigt.
  Planning am 15.11.2026 über Teams abgegeben. Zeitraum 16.11.–13.12.2026;
  Jira-Start am 16.11.2026 vorgesehen.

- Sprint 2 ist in Jira aktiv (Start 16.11.2026 verifiziert).
- P07 umgesetzt: Test-Vorabcheck, zwei Upload-Grenzfälle und abhängiger
  GHCR-Publish-Job mit Commit-/Lauf-Tags und Digest-Nachweis. 29 Tests und
  Container-Smoke-Test bestanden; kontrollierter Fehlerlauf wie erwartet rot;
  actionlint ohne Befund. [Prüfprotokoll](../Fachlich/Nachweise/2026-11-23-P07-tests-ghcr.md).
  Über PR #14/#15 integriert. Drei echte GHCR-Veröffentlichungen desselben Commits
  und vollständiger negativer Hauptbranch-Nachweis mit lesbarem Kontrollimage und
  fehlendem Versuchstag belegt. Keine zusätzlichen Berechtigungen erforderlich.

- Sprint-2-Planning am 25.11.2026 aufgrund Dozentenfeedback präzisiert:
  12 SP aus Sprint 1, geschätzt doppelte Zeit, 16 SP Must und 5 SP Could;
  kurzes Sprintziel und Pipeline-Abbildung ergänzt.

## Offen

- Helm, GHCR und Pipeline fachlich mit Armin Dörzbach abstimmen.

- Repository öffentlich schalten.
- Offizielle Form- und Bewertungsvorgaben vollständig abgleichen.
- Weitere technische Stories umsetzen und Ergebnisse nachweisen.
- P08 lokal umgesetzt: eigener kind-Cluster `setflow-sem4-p08`, Namespace
  `setflow-p08`, Helm-Chart und eigener PVC. Geprüftes P07-Digest läuft gesund;
  Lint, Server-Dry-Run, Health, Zugriffsprüfung und `helm test` bestanden.
  [Nachweis](../Fachlich/Nachweise/2026-12-09-P08-kubernetes-helm.md),
  [Betriebsanleitung](../Fachlich/Betrieb/kubernetes-helm.md).
  Testumgebung bleibt aktiv; Chart und Nachweise werden über den Aufgaben-PR
  integriert, Commit und CI im Jira-Vorgang SEM4-11 verlinkt.

## Prüfungen

Jira: 33 Vorgänge zurückgelesen; Zuordnung, Story Points und unveränderte
Status geprüft. Sprint 1 ist inhaltlich abgeschlossen: drei Stories, 12 SP; Jira-Sprint geschlossen.
Lokale Dokumentlinks und Änderungen auf Formatfehler geprüft.
Abbildungen visuell geprüft; Risikowerte und Sprinttermine mit den Tabellen abgeglichen.

Die technischen Prüfungen vom 26.10.2026 bleiben unter
`Fachlich/Nachweise/2026-10-26-repository-struktur.md` dokumentiert.
Für diese Planungsänderung wurden keine Anwendungstests oder Deployments ausgeführt.

## Nächster Schritt

Sprint-2-Ergebnis prüfen; optionale P13-Arbeit nur bei verbleibender Kapazität.
