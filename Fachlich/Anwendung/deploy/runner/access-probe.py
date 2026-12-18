#!/usr/bin/env python3
"""Rechte prüfen; keine App-/Datenänderung und kein Checkout auf dem lokalen Runner."""
import json
import subprocess


def kubectl(*args):
    return subprocess.run(["kubectl", *args], capture_output=True, text=True, timeout=30)


who = kubectl("auth", "whoami", "-o", "json")
assert who.returncode == 0, "Authentifizierung fehlgeschlagen: " + who.stderr
identity = json.loads(who.stdout)["status"]["userInfo"]["username"]
assert identity == "system:serviceaccount:setflow-deploy-auth:setflow-deployer"
own = kubectl("-n", "setflow-p08", "get", "deployment/setflow-p08-setflow", "-o", "name")
assert own.returncode == 0
for namespace, resource in [("default", "pods"), ("kube-system", "secrets"),
                            ("setflow-deploy-auth", "secrets")]:
    denied = kubectl("-n", namespace, "get", resource, "-o", "name")
    assert denied.returncode != 0 and "Forbidden" in denied.stderr, "Namespace-Grenze unwirksam"
for verb, resource in [("delete", "pvc/setflow-p08-setflow"), ("create", "rolebindings")]:
    denied = kubectl("-n", "setflow-p08", "auth", "can-i", verb, resource)
    assert denied.stdout.strip() == "no"
print("PASS: private API erreichbar; eigene Deployment-Identität; Namespace-Grenzen und PVC-Schutz wirksam")
