# Projektstand – 17.12.2026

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

- P13 / SEM4-34 (Sprint 2, inzwischen 5 SP) und P14 / SEM4-35 (Sprint 3, 8 SP) als Could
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

- Sprint 2 wurde am 16.11.2026 gestartet und am 13.12.2026 abgeschlossen.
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

- P08 / SEM4-11 und Unteraufgaben abgeschlossen: eigener kind-Cluster
  `setflow-sem4-p08`, Namespace `setflow-p08`, Helm-Chart und eigener PVC.
  Geprüftes P07-Digest läuft gesund; Lint, Server-Dry-Run, Health,
  Zugriffsprüfung und `helm test` bestanden. Über PR #18 integriert,
  Commit `e569d3f`; Jira erledigt.
  [Nachweis](../Fachlich/Nachweise/2026-12-09-P08-kubernetes-helm.md),
  [Betriebsanleitung](../Fachlich/Betrieb/kubernetes-helm.md).
  Die isolierte Testumgebung bleibt aktiv.

- P13 / SEM4-34 umgesetzt und veröffentlicht: Orange-Schwarz-Oberfläche, BPM-Einzelwerte
  und Bereiche sowie additive SQLite-Erweiterung mit geprüfter Sicherung.
  45 Tests, Browserprüfung auf Desktop-/Smartphone-Breite und isolierter
  Container-Smoke-Test bestanden. Bestehende Sets und kommagetrennte Genres
  bleiben nutzbar. [Nachweis](../Fachlich/Nachweise/2026-12-10-P13-design-bpm.md).
  Über PR #19 integriert, Commit `a9e1688`; GitHub-Tests, Containerprüfung und
  GHCR-Publish erfolgreich. Image-Digest im Nachweis und Publish-Beleg dokumentiert.
  Produktiver Checkout, Betriebsdaten und P08-Deployment bleiben unverändert.

- Sprint-2-Review und nachweisbasierte Starfish-Retro am 10.12.2026 ausgearbeitet.
  Drei Stories und zwölf Unteraufgaben in Jira erledigt: 16 SP Must plus 5 SP Could.
  Jira-Burndown mit 21 erledigten und 0 offenen SP ergänzt.
  Review und Retro am 13.12.2026 abgeschlossen; MLP-Release `v0.2.0`.
  Teams-Abgabe folgt separat.

- Zwischenfeedback vom 12.12.2026 eingearbeitet: DoD-Checkbox-Block in allen
  14 Jira-Stories, aktive Statuspflege und regelmässige Commits als Massnahmen.
- Sprint 3 in Doku und Jira auf 14.12.2026–10.01.2027 verkürzt (vier Wochen).
- Armins positives Feedback zur Struktur erfasst; keine technische Abnahme.

- Sprint-3-Planning ausgearbeitet: 26 SP Must, 8 SP Could, 20 Jira-Unteraufgaben,
  Pipeline-Übersicht und Retro-Massnahmen. Kapazität: 5–6 Stunden pro Woche,
  insgesamt 20–24 Stunden; 26 SP als Commitment bestätigt, 8 SP optional.
  Planning am 14.12.2026 geprüft; visuelle Ergebnisnachweise im Review vorgesehen.
  Sprint bleibt ungestartet.

## In Arbeit

- P09 / SEM4-12: ausschliesslich P09.1 und P09.2 bearbeitet.
  GitHub-Schutzstand geprüft und Runner-Ausführungsgrenze festgelegt;
  noch kein lokaler Runner registriert. Eigene Deployment-Identität,
  begrenzte Namespace-Rolle und Pod-Schutz im isolierten P08-Cluster eingerichtet.
  18 Rechtefälle, echte API-Zugriffe und PodSecurity-Dry-Runs bestanden.
  [Nachweis](../Fachlich/Nachweise/2026-12-17-P09-grenzen-rechte.md),
  [Betriebsanleitung](../Fachlich/Betrieb/deployment-zugang.md).
  P09.3/P09.4 bleiben offen, die Story bleibt In Arbeit.
  Tarif-/Zulassungsverfügbarkeit für das vorgesehene private Steuerrepository
  muss vor Runner-Einrichtung bestätigt werden. Kein Deployment ausgeführt.

## Offen

- Direkte technische Durchsicht von Helm, GHCR und Pipeline mit Armin Dörzbach abstimmen.

- Offizielle Form- und Bewertungsvorgaben vollständig abgleichen.
- Weitere technische Stories umsetzen und Ergebnisse nachweisen.

## Prüfungen

Jira: 33 Vorgänge zurückgelesen; Zuordnung, Story Points und unveränderte
Status geprüft. Sprint 1 ist inhaltlich abgeschlossen: drei Stories, 12 SP; Jira-Sprint geschlossen.
Lokale Dokumentlinks und Änderungen auf Formatfehler geprüft.
Abbildungen visuell geprüft; Risikowerte und Sprinttermine mit den Tabellen abgeglichen.

Die technischen Prüfungen vom 26.10.2026 bleiben unter
`Fachlich/Nachweise/2026-10-26-repository-struktur.md` dokumentiert.
P13 wurde zusätzlich lokal und auf GitHub geprüft; die Veröffentlichung führte
kein Deployment aus. Die tatsächlichen Ergebnisse stehen im P13-Nachweis.

## Nächster Schritt

P09.3/P09.4 erst im nächsten beauftragten Teil bearbeiten: wirksame
Runner-Zulassung und getrennte Arbeitsumgebung einrichten, danach Trigger-
Negativtests durchführen. Sprintstatus und Planning-Abgabe separat abgleichen.
