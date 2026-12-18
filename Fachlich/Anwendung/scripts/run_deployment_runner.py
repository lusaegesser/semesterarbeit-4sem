"""P09: genau einen zuvor geprüften main-Job in einem wegwerfbaren Runner ausführen.

GitHub-Anmeldung über den lokalen Credential Helper; keine GitHub-Credentials
im Runner. Keine automatische Deployment-Auslösung und keine Cluster-Adminrechte im Job.
"""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
from urllib.request import Request, urlopen

REPOSITORY = "lusaegesser/setflow-deploy-control"
WORKFLOW = ".github/workflows/access-check.yml"
ROOT = Path(__file__).resolve().parents[2]


def execute(args, data=None, check=True):
    r = subprocess.run(args, input=data, text=True, capture_output=True, timeout=120)
    if check and r.returncode:
        # Tokens dürfen weder aus Kommandozeilen noch aus Tool-Ausgaben erscheinen.
        raise RuntimeError("Lokaler Runner-Prüfschritt fehlgeschlagen: " + args[0])
    return r


def github(path, method="GET", body=None):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never")
    c = subprocess.run(["git", "credential", "fill"], input="protocol=https\nhost=github.com\n\n",
                       capture_output=True, text=True, check=True, env=env, timeout=30)
    credential = dict(line.split("=", 1) for line in c.stdout.splitlines() if "=" in line)
    request = Request("https://api.github.com/" + path, method=method,
                      data=json.dumps(body).encode() if body is not None else None,
                      headers={"Authorization": "Bearer " + credential["password"],
                               "Accept": "application/vnd.github+json", "Content-Type": "application/json",
                               "User-Agent": "SetFlow-P09"})
    with urlopen(request, timeout=60) as response:
        data = response.read()
        return json.loads(data) if data else None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run-id", type=int, required=True)
    p.add_argument("--admin-kubeconfig", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    base = "repos/" + REPOSITORY
    run = github(f"{base}/actions/runs/{args.run_id}")
    assert run["event"] == "workflow_dispatch" and run["head_branch"] == "main"
    assert run["actor"]["login"] == "lusaegesser" and run["path"] == WORKFLOW
    assert run["run_attempt"] == 1
    assert github(base)["private"] is True
    protection = github(base + "/branches/main/protection")
    assert protection["enforce_admins"]["enabled"]
    assert protection["required_pull_request_reviews"] is not None
    assert "control-policy" in protection["required_status_checks"]["contexts"]
    assert not protection["allow_force_pushes"]["enabled"] and not protection["allow_deletions"]["enabled"]
    assert github(base + "/branches/main")["commit"]["sha"] == run["head_sha"]
    policy = github(base + "/environments/setflow-p09/deployment-branch-policies")["branch_policies"]
    assert [(r["name"], r["type"]) for r in policy] == [("main", "branch")]
    local_workflow = ROOT / "Anwendung/deploy/runner/access-check.yml"
    remote = github(base + "/contents/" + WORKFLOW + "?ref=" + run["head_sha"])
    assert base64.b64decode(remote["content"]) == local_workflow.read_bytes()
    jobs = github(f"{base}/actions/runs/{args.run_id}/jobs")["jobs"]
    assert any(j["name"] == "control-policy" and j["conclusion"] == "success" for j in jobs)
    assert any(j["name"] == "deployment-access" and j["status"] == "queued" for j in jobs)
    name = f"setflow-p09-run-{args.run_id}"
    admin = ["kubectl", "--kubeconfig", str(args.admin_kubeconfig.resolve())]
    config = json.loads(execute(admin + ["config", "view", "--raw", "--minify", "-o", "json"]).stdout)
    assert config["contexts"][0]["context"]["cluster"] == "kind-setflow-sem4-p08"
    assert config["clusters"][0]["cluster"]["server"].startswith("https://127.0.0.1:")
    token = execute(admin + ["-n", "setflow-deploy-auth", "create", "token", "setflow-deployer",
                             "--duration=20m"]).stdout.strip()
    cluster = config["clusters"][0]
    cluster["cluster"]["server"] = "https://setflow-sem4-p08-control-plane:6443"
    kubeconfig = {"apiVersion": "v1", "kind": "Config", "clusters": [cluster],
                  "users": [{"name": "deployer", "user": {"token": token}}],
                  "contexts": [{"name": "deployment", "context": {
                      "cluster": cluster["name"], "user": "deployer", "namespace": "setflow-p08"}}],
                  "current-context": "deployment"}
    created = False
    image = json.loads(execute(["docker", "image", "inspect", "setflow-p09-runner:local"]).stdout)[0]["Id"]
    try:
        execute(["docker", "create", "--name", name, "--network", "kind", "--cap-drop", "ALL",
                 "--security-opt", "no-new-privileges:true", "--pids-limit", "256", "--memory", "768m",
                 "--cpus", "1", "--tmpfs", "/tmp:rw,nosuid,nodev,size=128m", image])
        created = True
        execute(["docker", "start", name])
        execute(["docker", "exec", "-u", "root", name, "mkdir", "-p", "/run/setflow"])
        execute(["docker", "exec", "-u", "root", name, "chmod", "755", "/run", "/run/setflow"])
        execute(["docker", "exec", "-i", "-u", "root", name, "sh", "-c",
                 "cat > /run/setflow/approval.json; chmod 444 /run/setflow/approval.json"],
                json.dumps({"run_id": args.run_id, "sha": run["head_sha"]}))
        execute(["docker", "exec", "-i", name, "sh", "-c",
                 "umask 077; mkdir -p /home/runner/.kube && cat > /home/runner/.kube/config && chmod 400 /home/runner/.kube/config"],
                json.dumps(kubeconfig))
        # Vor Registrierung müssen API-Zugang und eigener Namespace bereits funktionieren.
        probe = execute(["docker", "exec", name, "python3", "/opt/setflow/access-probe.py"], check=False)
        if probe.returncode:
            raise RuntimeError("Private API-Vorprüfung fehlgeschlagen: " + probe.stderr)
        registration = github(base + "/actions/runners/registration-token", "POST")
        registered = execute(["docker", "exec", "-i", name, "bash", "-c",
                 'read -r token; ./config.sh --unattended --url https://github.com/lusaegesser/setflow-deploy-control '
                 '--token "$token" --name ' + name + ' --labels setflow-p09 --ephemeral --disableupdate --work _work'],
                registration["token"].strip(), check=False)
        if registered.returncode:
            diagnostic = (registered.stdout + registered.stderr).replace(registration["token"], "[REDACTED]")
            raise RuntimeError("Runner-Registrierung fehlgeschlagen: " + diagnostic[-1800:])
        state = json.loads(execute(["docker", "inspect", name]).stdout)[0]
        assert state["Config"]["User"] == "runner" and not state["HostConfig"]["Privileged"]
        assert not state["Mounts"] or all(m["Type"] == "tmpfs" for m in state["Mounts"])
        execute(["docker", "exec", "-d", name, "bash", "-c", "./run.sh > /home/runner/job.log 2>&1"])
        deadline = time.monotonic() + 420
        while time.monotonic() < deadline:
            current = github(f"{base}/actions/runs/{args.run_id}")
            if current["status"] == "completed":
                break
            time.sleep(5)
        else:
            raise RuntimeError("Runner-Lauf hat das Zeitlimit überschritten")
        jobs = github(f"{base}/actions/runs/{args.run_id}/jobs")["jobs"]
        local = next(j for j in jobs if j["name"] == "deployment-access")
        assert local["runner_name"] == name and local["conclusion"] == "success"
        evidence = {"checked_at_utc": datetime.now(timezone.utc).isoformat(),
                    "run_url": run["html_url"], "control_commit": run["head_sha"],
                    "workflow_sha256": hashlib.sha256(local_workflow.read_bytes()).hexdigest(),
                    "runner_image": image, "runner_name": name, "job_id": local["id"],
                    "job_result": local["conclusion"], "container_user": "runner", "host_mounts": [],
                    "docker_socket": False, "privileged": False, "private_api": True,
                    "credential_minutes": 20, "cleanup": "pending"}
    finally:
        if created:
            execute(["docker", "rm", "-f", name], check=False)
        for runner in github(base + "/actions/runners")["runners"]:
            if runner["name"] == name:
                github(base + "/actions/runners/" + str(runner["id"]), "DELETE")
    evidence["cleanup"] = "container and runner registration removed"
    args.output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print("PASS: freigegebener main-Job auf isoliertem lokalen Runner erfolgreich; Runner bereinigt")


if __name__ == "__main__":
    main()
