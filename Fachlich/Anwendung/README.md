# Anwendung

[Fachlicher Teil](../README.md)

Hier liegt die bestehende SetFlow-Anwendung mit Tests und Containerkonfiguration.
Die ursprüngliche Git-Historie bleibt erhalten.

## Struktur

| Pfad | Inhalt |
| --- | --- |
| `app/` | FastAPI und Datenzugriff |
| `frontend/` | Browseroberfläche |
| `tests/` | Automatisierte Tests |
| `scripts/` | Sicherung, Verwaltung und Container-Smoke-Test |
| `deploy/` | Caddy-Konfiguration |
| `Dockerfile`, `compose.yaml` | Container-Build und Compose-Betrieb |

*Tabelle 01: Anwendungsstruktur.*

## Tests

Vom Repository-Hauptordner:

```powershell
cd Fachlich/Anwendung
python -m pip install -r requirements.txt
python -m pytest -q
```

Die Tests verwenden temporäre Daten und eine eigene SQLite-Datenbank.
Die GitHub-Workflows laufen ebenfalls in diesem Verzeichnis.

## BPM-Einzelwerte und Bereiche

Die Oberfläche akzeptiert `127` oder einen aufsteigenden Bereich wie `127–150`
(`127-150` ebenfalls). Die API verwendet `bpm` und optional `bpm_end` als
Ganzzahlen von 0 bis 400; bei Bereichen muss der positive Start kleiner als das
Ende sein. `0` bleibt der bisherige Wert für unbekannte BPM. Mehrere Genres
werden weiterhin durch Kommas getrennt erfasst.

Beim Start ergänzt eine bestehende SQLite-Datenbank einmalig die optionale
Endspalte. Vorher wird neben der Datenbank unter `schema-backups/` eine geprüfte
SQLite-Sicherung erstellt. Der Prozess benötigt Schreibrechte und freien Platz;
bei Sicherungsfehler erfolgt keine Spaltenergänzung. Diese lokale DB-Sicherung
ersetzt kein vollständiges externes Backup. Prüfungen, Rückfall und noch offene
Veröffentlichung: [P13-Nachweis](../Nachweise/2026-12-10-P13-design-bpm.md).

## Container

Der Docker-Buildkontext ist dieser Ordner:

```powershell
docker build -t setflow:local .
```

Compose verwendet das Projekt `setflow-semesterarbeit` und standardmässig das
Volume `setflow-semesterarbeit-data`. Die lokale App bindet Port 8000.
Vor einem Start sind Portbelegung und eigene `.env`-Werte zu prüfen.
Die Umstrukturierung migriert keine bestehenden Betriebsdaten.
