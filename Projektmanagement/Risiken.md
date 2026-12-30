# Risiken und Massnahmen

Stand: 30.12.2026; Ausgangsbewertung vom 27.10.2026 bleibt erhalten.
Verantwortlich für Überwachung und Umsetzung: Lukas Sägesser.
Bewertung: Wahrscheinlichkeit und Auswirkung je 1 (gering) bis 3 (hoch), Produkt
1–2 gering, 3–4 mittel, 6–9 hoch. Vorläufige Einschätzung; bei jedem Review prüfen.

Tabelle 1: Risikoregister.

| ID | Risiko | W | A | Wert | Vorbeugung / Reaktion | Kontrolle |
| --- | --- | ---: | ---: | ---: | --- | --- |
| R01 | Unbekannte Kapazität, zu grosser Umfang | 3 | 3 | 9 | Stundenbudget klären; Must-Ziele priorisieren; Reserve; bei Abweichung Umfang früh mit Dozierenden abstimmen | Planning, wöchentlich |
| R02 | Laptop-/Ressourcenausfall verhindert Clusterbetrieb | 2 | 3 | 6 | Machbarkeit früh prüfen; Ressourcen begrenzen; Wiederaufbau dokumentieren; Code ausserhalb Laptop versionieren | P08, jedes Review |
| R03 | Tests/Restore beschädigen Produktivdaten | 2 | 3 | 6 | Eigene Namespaces/Volumes/Ports und synthetische Daten; vor Änderungen geprüfte Sicherung und Rückfallplan; keine Prune-Befehle | Vor jedem Betriebstest |
| R04 | Runner oder Secrets werden missbraucht | 2 | 3 | 6 | Namespace-Rechte, geschützter Hauptbranch, keine PR-Jobs lokal; Tarif-/Schutzmöglichkeiten prüfen | P09, vor Deployments |
| R05 | Ergebnis verfehlt Erwartungen | 2 | 3 | 6 | Antrag/Nachweise abgleichen; Corrado und Armin früh Zugriff geben; Planning/Review mitteilen und Feedback festhalten | P05, jedes Review |
| R06 | Private Daten oder lokale Anweisungen werden öffentlich | 2 | 3 | 6 | Ignorierregeln; aktueller Stand und vollständige Historie vor Sichtbarkeitswechsel prüfen; Freigabe separat durchführen | Vor öffentlicher Freigabe |
| R07 | Offizielle Vorgaben unvollständig verfügbar | 2 | 2 | 4 | Merkblatt A beschaffen, Gültigkeit von Merkblatt B klären, formelle Anforderungen nachführen | P01, vor Abschluss |

## Abgleich der Massnahmen vom 30.12.2026

| Risiko | Umgesetzt beziehungsweise geprüft | Verbleibender Punkt |
| --- | --- | --- |
| R01 – Kapazität | P09–P11 mit 21 SP Must abgeschlossen; P12 in Arbeit, P14 optional | 5 SP Must erst bei vollständig erledigter P12 zählen; keine gemessenen Stunden und keine garantierte Restkapazität |
| R02 – Laptop-Ausfall | kind-/Helm-Konfiguration, Code und Betriebsanleitungen versioniert; Quelle aktuell gesund | Kein vollständiger Wiederanlauf nach Hostverlust geprüft; private Zugänge und Datensicherung zusätzlich erforderlich |
| R03 – Produktiv-/Datenverlust | Eigene Namespaces/PVCs, synthetische Daten, konsistente Sicherung und getrennter Restore samt Schreibprobe nachgewiesen | P11-Archiv ausserhalb Git, jedoch auf demselben Laptop; externer Backup-Speicher fehlt als Nachweis. Produktive Umschaltung bleibt ausgeschlossen |
| R04 – Runner/Secrets | Private Steuerung, main-/PR-Sperren, Namespace-RBAC, Pod Security und kurzlebiger Runner in P09/P10 geprüft | Gemeinsamer Host/Kernel, keine vollständige Egress-Firewall; Betreiber-/Hostkompromittierung bleibt Grenze |
| R05 – Erwartungen | [Soll/Ist aller Antragsziele](../Fachlich/Nachweise/2026-12-30-P12-soll-ist.md) erstellt | Technische Durchsicht mit Armin und Bestätigung der API-basierten Uploadgrenzen offen; Strukturfeedback ist keine technische Abnahme |
| R06 – Veröffentlichung | Keine privaten Medien, Archive oder Tokens in den technischen Belegen; App-Repository öffentlich, Steuerrepository privat | Aktuellen endgültigen Release-Dateistand in P12.4 separat prüfen |
| R07 – Schulvorgaben | Richtlinienablage und offene Prüfung im Projektstand benannt | Gültige Formvorgaben, Quellen und Hilfsmitteldeklaration in P12.4 abschliessend prüfen |

Tabelle 2: Massnahmen und Restgefahren. Keine pauschale Herabstufung der ursprünglichen Risikowerte.

GitHub schützt Quellcode; es ersetzt keine Sicherung der Betriebsdaten. Die
P11-Sicherung wurde am 30.12. anhand ihrer SHA-256 erneut verifiziert, ohne
Restore oder produktiven Datenzugriff. [Demo-Vorabcheck](../Fachlich/Nachweise/2026-12-30-P12-vorabcheck.json).

## Risikomatrix

![Risikomatrix mit R01 bei W3/A3, R02–R06 bei W2/A3 und R07 bei W2/A2](02_Bilder/2026-10-27-risikomatrix.png)

Quelle: Eigenerstellung mit [Codex](https://openai.com/codex/), programmatisch auf Basis des Risikoregisters.

*Abbildung 01: Einordnung der Risiken gemäss Risikoregister. Die Werte entsprechen der Ausgangsbewertung vor Massnahmen.*

## Abbildungsverzeichnis

Abbildung 01: Einordnung der Risiken gemäss Risikoregister.
