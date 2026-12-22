#!/usr/bin/env python3
"""Unveränderlicher Start-Hook: nur den lokal freigegebenen main-Lauf ausführen."""
import json
import os
from pathlib import Path
import sys

approval = json.loads(Path("/run/setflow/approval.json").read_text())
expected = {
    "GITHUB_REPOSITORY": "lusaegesser/setflow-deploy-control",
    "GITHUB_REF": "refs/heads/main",
    "GITHUB_EVENT_NAME": "workflow_dispatch",
    "GITHUB_WORKFLOW_REF": "lusaegesser/setflow-deploy-control/.github/workflows/access-check.yml@refs/heads/main",
    "GITHUB_RUN_ID": str(approval["run_id"]),
    "GITHUB_SHA": approval["sha"],
}
if any(os.environ.get(key) != value for key, value in expected.items()):
    print("DENY: Job passt nicht zur lokalen main-Freigabe", file=sys.stderr)
    sys.exit(1)
if approval.get("operation", "access") != "access":
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    inputs = event.get("inputs", {})
    for key in ("operation", "source_run_id", "chart_run_id", "rollback_revision"):
        if str(inputs.get(key) or "") != str(approval.get(key) or ""):
            sys.exit("DENY: Deployment-Eingaben stimmen nicht mit lokaler Freigabe überein")
print("PASS: Job entspricht der lokalen Freigabe für den geschützten Hauptbranch")
