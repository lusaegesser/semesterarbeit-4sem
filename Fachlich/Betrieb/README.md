# Betrieb

[Fachlicher Teil](../README.md)

Die Anwendungs- und Containerdateien liegen unter `Fachlich/Anwendung/`.
Die folgenden Anleitungen stammen aus dem bisherigen Compose-Betrieb.

## CI und Registry

[Tests und GHCR-Veröffentlichung](ci-ghcr.md) beschreibt die neue Pipeline,
Image-Kennungen und den Nachweis der Publish-Sperre.

## Vorprojekt und historischer Betrieb

| Dokument | Inhalt |
| --- | --- |
| [Backup und Restore](backup-operations.md) | Bisheriges Sicherungs- und Wiederherstellungsverfahren |
| [HTTPS](https-operations.md) | Übernommene HTTPS-Konfiguration; aktueller Betriebsstand noch abzugleichen |
| [Migration](../Ausgangslage/migration-2026-09-26.md) | Protokoll vom 26.09.2026 |
| [Browserprüfung](../Ausgangslage/browser-test-2026-09-26.md) | Historischer Funktionstest |

*Tabelle 01: Betriebsunterlagen.*

## Kubernetes und Helm

[Lokale Zielumgebung](kubernetes-helm.md) mit Ressourcen, isolierter Installation,
Chart-Parametern und Wiederaufbau.

[Deployment-Zugang und Runner-Grenzen](deployment-zugang.md): P09.1/P09.2,
eigene Namespace-Identität und Rechteprüfung.
[Einmaliger Deployment-Runner](runner-betrieb.md): P09-Abschluss mit
Zulassung, Start, Stopp und Bereinigung.

[Geprüfte Deployments und Helm-Rollback](deployment-rollback.md): CI-/Digest-
Bindung, Vorabcheck, Health-Test, Rückfall und Schema-Grenzen aus P10.

[Pod-Datenerhalt und isolierter Restore](pod-restore.md): P11-Prüftreiber,
Offline-Sicherung, Vergleich, getrennte Wiederherstellung und sichere Bereinigung.
