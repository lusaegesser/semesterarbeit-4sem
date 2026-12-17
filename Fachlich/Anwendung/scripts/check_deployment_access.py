"""P09.2: echte kurzlebige Identität prüfen, ohne App-Deployment oder Datenzugriff.

Nur mit expliziter lokaler Admin-Kubeconfig aufrufen. Token bleiben im Speicher
und in einer kurzlebigen privaten Datei ausserhalb des Git-Arbeitsbaums.
"""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import tempfile


NAMESPACE = "setflow-p08"
IDENTITY_NAMESPACE = "setflow-deploy-auth"
IDENTITY = "system:serviceaccount:setflow-deploy-auth:setflow-deployer"


def command(args, *, data=None):
    result = subprocess.run(args, input=data, text=True, capture_output=True, timeout=60)
    if result.returncode:
        # Keine Kommandozeile/Token/Kubeconfig in Fehlermeldungen übernehmen.
        raise RuntimeError("Kubernetes-Prüfschritt fehlgeschlagen")
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--admin-kubeconfig", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True, help="Bereinigter JSON-Nachweis")
    args = parser.parse_args()
    admin = ["kubectl", "--kubeconfig", str(args.admin_kubeconfig.resolve())]
    config = json.loads(command(admin + ["config", "view", "--minify", "--raw", "-o", "json"]))
    context = config["contexts"][0]["context"]
    cluster = config["clusters"][0]
    if context["cluster"] != "kind-setflow-sem4-p08":
        raise RuntimeError("Falscher Cluster; P09-Prüfung abgebrochen")
    if not cluster["cluster"]["server"].startswith("https://127.0.0.1:"):
        raise RuntimeError("Nur die private Loopback-API ist zugelassen")
    token = command(admin + ["-n", IDENTITY_NAMESPACE, "create", "token", "setflow-deployer",
                             "--duration=10m"]).strip()
    private_config = {
        "apiVersion": "v1", "kind": "Config", "clusters": [cluster],
        "users": [{"name": "setflow-deployer", "user": {"token": token}}],
        "contexts": [{"name": "setflow-deploy", "context": {
            "cluster": cluster["name"], "user": "setflow-deployer", "namespace": NAMESPACE}}],
        "current-context": "setflow-deploy",
    }
    base = Path(os.environ.get("LOCALAPPDATA", tempfile.gettempdir())) / "SetFlow" / "access-checks"
    base.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="p09-", dir=base) as temporary:
        if os.name == "nt":
            account = command(["whoami"]).strip()
            command(["icacls", temporary, "/inheritance:r", "/grant:r", f"{account}:(OI)(CI)F"])
        else:
            os.chmod(temporary, 0o700)
        credential = Path(temporary) / "deployer.kubeconfig"
        credential.write_text(json.dumps(private_config), encoding="utf-8")
        os.chmod(credential, 0o600)
        client = ["kubectl", "--kubeconfig", str(credential)]
        who = json.loads(command(client + ["auth", "whoami", "-o", "json"]))
        assert who["status"]["userInfo"]["username"] == IDENTITY
        cases = [
            ("patch", "deployment/setflow-p08-setflow", NAMESPACE, True),
            ("patch", "deployment/other-app", NAMESPACE, False),
            ("create", "deployments", NAMESPACE, False),
            ("patch", "service/setflow-p08-setflow", NAMESPACE, True),
            ("get", "pvc/setflow-p08-setflow", NAMESPACE, True),
            ("delete", "pvc/setflow-p08-setflow", NAMESPACE, False),
            ("create", "pods", NAMESPACE, True),
            ("create", "pods/exec", NAMESPACE, False),
            ("create", "pods/portforward", NAMESPACE, False),
            ("create", "secrets", NAMESPACE, True),
            ("list", "pods", "default", False),
            ("list", "secrets", "kube-system", False),
            ("list", "secrets", IDENTITY_NAMESPACE, False),
            ("create", "serviceaccounts/token", IDENTITY_NAMESPACE, False),
            ("create", "rolebindings", NAMESPACE, False),
            ("patch", "namespaces", None, False),
            ("list", "nodes", None, False),
            ("create", "clusterrolebindings", None, False),
        ]
        checks = []
        for verb, resource, namespace, expected in cases:
            # kubectl interpretiert pods/exec sonst als Pod mit dem Namen exec.
            if resource in {"pods/exec", "pods/portforward", "serviceaccounts/token"}:
                base_resource, subresource = resource.split("/")
                request = client + ["auth", "can-i", verb, base_resource, "--subresource", subresource]
            else:
                request = client + ["auth", "can-i", verb, resource]
            if namespace:
                request += ["-n", namespace]
            result = subprocess.run(request, text=True, capture_output=True, timeout=30)
            actual = result.stdout.strip()
            assert actual == ("yes" if expected else "no"), (verb, resource, namespace, actual)
            checks.append({"verb": verb, "resource": resource, "namespace": namespace,
                           "expected": expected, "allowed": actual == "yes"})
        # Echte API-Anfragen ergänzen die Berechtigungsabfrage, ohne Dateninhalte zu lesen.
        command(client + ["-n", NAMESPACE, "get", "deployment/setflow-p08-setflow", "-o", "name"])
        for resource, namespace in [("pods", "default"), ("secrets", IDENTITY_NAMESPACE)]:
            denied = subprocess.run(client + ["-n", namespace, "get", resource, "-o", "name"],
                                    text=True, capture_output=True, timeout=30)
            assert denied.returncode != 0 and "Forbidden" in denied.stderr
        safe_pod = {"apiVersion": "v1", "kind": "Pod", "metadata": {
            "name": "p09-access-dry-run", "namespace": NAMESPACE}, "spec": {
                "automountServiceAccountToken": False, "restartPolicy": "Never",
                "securityContext": {"runAsNonRoot": True, "runAsUser": 1000,
                                    "seccompProfile": {"type": "RuntimeDefault"}},
                "containers": [{"name": "check", "image": "example.invalid/not-pulled@sha256:" + "0" * 64,
                                "securityContext": {"allowPrivilegeEscalation": False,
                                                    "capabilities": {"drop": ["ALL"]}}}]}}
        command(client + ["create", "--dry-run=server", "-f", "-", "-o", "name"],
                data=json.dumps(safe_pod))
        safe_pod["spec"]["containers"][0]["securityContext"]["privileged"] = True
        safe_pod["spec"]["containers"][0]["securityContext"]["allowPrivilegeEscalation"] = True
        denied = subprocess.run(client + ["create", "--dry-run=server", "-f", "-"],
                                input=json.dumps(safe_pod), text=True, capture_output=True, timeout=30)
        assert denied.returncode != 0 and "violates PodSecurity" in denied.stderr, denied.stderr
        evidence = {"checked_at_utc": datetime.now(timezone.utc).isoformat(),
                    "identity": IDENTITY, "namespace": NAMESPACE, "token_requested_seconds": 600,
                    "checks": checks, "live_get_deployment": "pass", "live_foreign_get": "Forbidden",
                    "restricted_pod_dry_run": "pass", "privileged_pod_dry_run": "Forbidden",
                    "credential_file_removed_after_check": True}
    args.output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {len(checks)} Rechteprüfungen und API-/PodSecurity-Prüfung; temporäre Kubeconfig entfernt")


if __name__ == "__main__":
    main()
