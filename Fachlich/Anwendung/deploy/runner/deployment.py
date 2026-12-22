#!/usr/bin/env python3
"""P10: unveränderliche lokale Freigabe anwenden, Health prüfen und Ergebnis sichern."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess

NS = "setflow-p08"
RELEASE = "setflow-p08"
APP = "setflow-p08-setflow"
CHART = "/run/setflow/chart"


def run(args, *, data=None, check=True):
    r = subprocess.run(args, input=data, capture_output=True, text=True, timeout=210)
    if check and r.returncode:
        # Keine Manifeste/Secrets oder vollständigen Tool-Ausgaben veröffentlichen.
        raise RuntimeError("Deployment-Prüfschritt fehlgeschlagen: " + args[0] + ": " + r.stderr[-1800:])
    return r


def helm(*args):
    return ["helm", *args, "-n", NS]


def main():
    approval = json.loads(Path("/run/setflow/approval.json").read_text())
    operation = approval["operation"]
    assert operation in {"deploy", "rollback", "failure-probe"}
    receipt = approval["release"]
    assert receipt["image"] == "ghcr.io/lusaegesser/semesterarbeit-4sem"
    assert re.fullmatch(r"sha256:[0-9a-f]{64}", receipt["digest"])
    config = json.loads(run(["kubectl", "config", "view", "--minify", "-o", "json"]).stdout)
    assert config["contexts"][0]["context"]["namespace"] == NS
    assert config["clusters"][0]["cluster"]["server"] == "https://setflow-sem4-p08-control-plane:6443"
    claim = json.loads(run(["kubectl", "-n", NS, "get", "pvc", APP, "-o", "json"]).stdout)
    assert claim["status"]["phase"] == "Bound"
    before = json.loads(run(helm("history", RELEASE, "-o", "json")).stdout)
    assert before[-1]["status"] == "deployed", "Keine gesunde Ausgangsrevision"
    previous = json.loads(run(helm("get", "values", RELEASE, "-o", "json")).stdout) or {}
    full_values = json.loads(run(helm("get", "values", RELEASE, "--all", "-o", "json")).stdout)
    values_file = Path("/home/runner/current-values.json")
    values_file.write_text(json.dumps(full_values))
    values_file.chmod(0o600)
    args = ["--values", str(values_file), "--set-string", "image.digest=" + receipt["digest"],
            "--set-string", "image.repository=" + receipt["image"],
            "--set-string", "persistence.existingClaim=" + APP]
    if operation != "rollback":
        rendered = run(helm("template", RELEASE, CHART, "--no-hooks", *args)).stdout
        assert "kind: PersistentVolumeClaim" not in rendered, "Kein PVC-Lifecycle im Deployment"
        assert receipt["image"] + "@" + receipt["digest"] in rendered
        assert "automountServiceAccountToken: false" in rendered
        run(["kubectl", "-n", NS, "apply", "--dry-run=server", "-f", "-"], data=rendered)
        run(helm("lint", CHART, "--strict", *args))
        if operation == "failure-probe":
            # Eigenes Test-Namespace: unzugänglicher Datenpfad, keine Datenänderung.
            args += ["--set-string", "config.dataDir=/root/p10-denied"]
        result = run(helm("upgrade", RELEASE, CHART, *args, "--reset-values", "--atomic", "--wait",
                          "--timeout", "45s", "--history-max", "20"), check=False)
        if operation == "failure-probe":
            assert result.returncode != 0, "Erwarteter Fehler ist nicht aufgetreten"
            current_values = json.loads(run(helm("get", "values", RELEASE, "-o", "json")).stdout)
            assert current_values == previous, "Atomic-Rückfall hat die vorherigen Werte nicht erhalten"
        elif result.returncode:
            raise RuntimeError("Helm-Upgrade fehlgeschlagen; automatische Rückfallreaktion prüfen: " + result.stderr[-1800:])
    else:
        revision = int(approval["rollback_revision"])
        assert 0 < revision < before[-1]["revision"]
        target = next(r for r in before if r["revision"] == revision)
        assert target["status"] == "superseded", "Nur explizite frühere Revision verwenden"
        values = json.loads(run(helm("get", "values", RELEASE, "--revision", str(revision), "-o", "json")).stdout)
        assert values["image"]["digest"] == receipt["digest"]
        assert values["persistence"]["existingClaim"] == APP
        run(helm("rollback", RELEASE, str(revision), "--wait", "--timeout", "90s"))
    status = json.loads(run(helm("status", RELEASE, "-o", "json")).stdout)
    assert status["info"]["status"] == "deployed"
    workload = json.loads(run(["kubectl", "-n", NS, "get", "deployment", APP, "-o", "json"]).stdout)
    actual = workload["spec"]["template"]["spec"]["containers"][0]["image"]
    assert actual == receipt["image"] + "@" + receipt["digest"]
    smoke = run(helm("test", RELEASE, "--logs", "--timeout", "90s"))
    assert "PASS: interner Service liefert HTTP 200 und status=ok" in smoke.stdout
    after_claim = json.loads(run(["kubectl", "-n", NS, "get", "pvc", APP, "-o", "json"]).stdout)
    assert after_claim["metadata"]["uid"] == claim["metadata"]["uid"]
    evidence = {"checked_at_utc": datetime.now(timezone.utc).isoformat(),
                "operation": operation, "source_run_id": approval["source_run_id"],
                "chart_run_id": approval["chart_run_id"], "app_commit": receipt["commit"],
                "chart_commit": approval["chart_commit"], "image": actual,
                "previous_revision": before[-1]["revision"], "helm_revision": status["version"],
                "rollback_target": approval.get("rollback_revision"), "release_status": "deployed",
                "automatic_health": "HTTP 200, status=ok", "pvc_uid": claim["metadata"]["uid"],
                "expected_failure_observed": operation == "failure-probe"}
    Path("/home/runner/deployment-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
        summary.write("## P10 Deployment-Nachweis\n\n```json\n" + json.dumps(evidence, indent=2) + "\n```\n")
    print("PASS: " + operation + "; Helm-Revision " + str(status["version"]) + "; automatischer Health-Test erfolgreich")


if __name__ == "__main__":
    main()
