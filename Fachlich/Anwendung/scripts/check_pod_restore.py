"""P11: eigene Testdaten, Pod-Ersatz, Offline-Sicherung und isolierten Restore prüfen.

Nur für den vorhandenen kind-Testcluster. Archive und Freigabetokens bleiben
im privaten LOCALAPPDATA-Verzeichnis; veröffentlichbar sind nur die JSON-Belege.
"""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import secrets
import subprocess
import time

from persistence_function import SOURCE, TARGET, check_function

APP = "setflow-p08-setflow"
COPY_APP = "setflow-p11-setflow"
COPY_CLAIM = "setflow-p11-data"
ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = Path(__file__).resolve().parent


class Audit:
    def __init__(self, config, helm, prefix):
        self.config, self.helm, self.prefix = config.resolve(), str(helm.resolve()), prefix
        self.run_id = secrets.token_hex(6)
        self.private = Path(os.environ["LOCALAPPDATA"]) / "SetFlow/p11-state"
        self.private.mkdir(parents=True, exist_ok=True)
        account = self.call(["whoami"]).strip()
        self.call(["icacls", str(self.private), "/inheritance:r", "/grant:r", account + ":(OI)(CI)F"])
        self.fixture_file = self.private / "fixture.json"
        self.target_record = self.private / "target-record.json"
        self.admin = ["kubectl", "--kubeconfig", str(self.config)]
        assert self.call(self.admin + ["config", "current-context"]).strip() == "kind-setflow-sem4-p08"
        cfg = json.loads(self.call(self.admin + ["config", "view", "--minify", "-o", "json"]))
        assert cfg["clusters"][0]["cluster"]["server"].startswith("https://127.0.0.1:")
        source = self.get("namespace", SOURCE)
        assert source["metadata"]["labels"]["purpose"] == "p08-isolated"
        self.source_namespace_uid = source["metadata"]["uid"]
        deployment = self.get("deployment", APP, SOURCE)
        assert deployment["spec"]["replicas"] == 1
        self.image = deployment["spec"]["template"]["spec"]["containers"][0]["image"]
        expected = json.loads((ROOT / "Fachlich/Nachweise/2026-12-22-P10-status.json").read_text())
        assert self.image == expected["final_image"], "Nur den bekannten geprüften P10-Endstand verwenden"
        self.source_claim = self.get("pvc", APP, SOURCE)

    def call(self, args, data=None, binary=False):
        result = subprocess.run(args, input=data, capture_output=True,
                                text=not binary, encoding=None if binary else "utf-8", timeout=180)
        if result.returncode:
            raise RuntimeError("Prüfschritt fehlgeschlagen: " + (result.stderr if not binary else args[0]))
        return result.stdout

    def kube(self, namespace=None):
        return self.admin + (["-n", namespace] if namespace else [])

    def get(self, kind, name, namespace=None):
        return json.loads(self.call(self.kube(namespace) + ["get", kind, name, "-o", "json"]))

    def save(self, suffix, data):
        path = Path(str(self.prefix) + "-" + suffix + ".json")
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

    def source_pod(self):
        pods = json.loads(self.call(self.kube(SOURCE) + ["get", "pods", "-o", "json"]))["items"]
        pods = [p for p in pods if any(o["kind"] == "ReplicaSet" for o in p["metadata"].get("ownerReferences", []))]
        assert len(pods) == 1 and all(c["ready"] for c in pods[0]["status"]["containerStatuses"])
        return pods[0]

    def snapshot(self, namespace, pod):
        code = (SCRIPTS / "persistence_snapshot.py").read_text(encoding="utf-8")
        return json.loads(self.call(self.kube(namespace) + ["exec", "-i", pod, "--", "python", "-", "/app/data"], code))

    def backup_command(self, namespace, pod, action):
        # Execute the versioned tool, including the P11 PVC-root correction;
        # the application image itself remains the tested P10 digest.
        code = (SCRIPTS / "archive_backup.py").read_text(encoding="utf-8")
        return json.loads(self.call(self.kube(namespace) + [
            "exec", "-i", pod, "--", "python", "-", action,
            "--archive", "/tmp/p11.zip"], code))

    def helper(self, namespace, name, claim):
        return {"apiVersion": "v1", "kind": "Pod", "metadata": {
            "name": name, "namespace": namespace, "labels": {"p11-run": self.run_id}}, "spec": {
            "restartPolicy": "Never", "automountServiceAccountToken": False,
            "securityContext": {"runAsNonRoot": True, "runAsUser": 1000, "runAsGroup": 1000,
                                "fsGroup": 1000, "seccompProfile": {"type": "RuntimeDefault"}},
            "containers": [{"name": "helper", "image": self.image,
                            "command": ["python", "-c", "import time;time.sleep(1800)"],
                            "resources": {"requests": {"cpu": "25m", "memory": "64Mi"},
                                          "limits": {"cpu": "200m", "memory": "256Mi"}},
                            "securityContext": {"allowPrivilegeEscalation": False, "readOnlyRootFilesystem": True,
                                                "capabilities": {"drop": ["ALL"]}},
                            "volumeMounts": [{"name": "data", "mountPath": "/app/data"},
                                             {"name": "tmp", "mountPath": "/tmp"}]}],
            "volumes": [{"name": "data", "persistentVolumeClaim": {"claimName": claim}},
                        {"name": "tmp", "emptyDir": {"sizeLimit": "128Mi"}}]}}

    @contextmanager
    def mounted_source(self):
        name = "p11-source-" + self.run_id
        created = False
        self.call(self.kube(SOURCE) + ["scale", "deployment/" + APP, "--replicas=0"])
        try:
            for _ in range(90):
                pods = json.loads(self.call(self.kube(SOURCE) + ["get", "pods", "-o", "json"]))["items"]
                if not any(any(o["kind"] == "ReplicaSet" for o in p["metadata"].get("ownerReferences", [])) for p in pods):
                    break
                time.sleep(1)
            else:
                raise RuntimeError("Schreibzugriffe nicht sicher gestoppt")
            self.call(self.kube(SOURCE) + ["create", "-f", "-"], json.dumps(self.helper(SOURCE, name, APP)))
            created = True
            self.call(self.kube(SOURCE) + ["wait", "--for=condition=Ready", "pod/" + name, "--timeout=90s"])
            yield name
        finally:
            if created:
                pod = self.get("pod", name, SOURCE)
                assert pod["metadata"]["labels"]["p11-run"] == self.run_id
                self.call(self.kube(SOURCE) + ["delete", "pod", name, "--wait=true"])
            self.call(self.kube(SOURCE) + ["scale", "deployment/" + APP, "--replicas=1"])
            self.call(self.kube(SOURCE) + ["rollout", "status", "deployment/" + APP, "--timeout=90s"])

    def fixture(self):
        if self.fixture_file.exists():
            return json.loads(self.fixture_file.read_text())
        old = json.loads((self.private.parent / "p10-backups/seed-private.json").read_text())
        with self.mounted_source() as helper:
            code = r'''import hashlib,io,json,secrets,sqlite3,wave
from pathlib import Path
root=Path('/app/data'); db=sqlite3.connect(root/'archive.db')
assert db.execute('SELECT COUNT(*) FROM tracks').fetchone()[0]==1
assert db.execute('SELECT title FROM tracks').fetchone()[0]=='P10 Synthetic Set'
audio=io.BytesIO()
with wave.open(audio,'wb') as wav:
    wav.setnchannels(1);wav.setsampwidth(2);wav.setframerate(8000);wav.writeframes(bytes(3200))
path=root/'uploads/p11-synthetic.wav';assert not path.exists();path.write_bytes(audio.getvalue())
token=secrets.token_urlsafe(32)
tid=db.execute('INSERT INTO tracks(title,artist,genre,bpm,bpm_end,key,status,audio_file) VALUES(?,?,?,?,?,?,?,?)',
               ('P11 Synthetic Range','Test DJ','Techno, House',127,150,'Am','Synthetic','uploads/p11-synthetic.wav')).lastrowid
db.execute('INSERT INTO comments(track_id,author,body,seconds) VALUES(?,?,?,?)',(tid,'P11','Synthetic P11 feedback',0))
db.execute('INSERT INTO shares(token_hash,track_id) VALUES(?,?)',(hashlib.sha256(token.encode()).hexdigest(),tid));db.commit()
print(json.dumps({'id':tid,'share_token':token,'bpm':127,'bpm_end':150,'genre':'Techno, House','comment':'Synthetic P11 feedback','audio_sha256':hashlib.sha256(audio.getvalue()).hexdigest()}))
'''
            new = json.loads(self.call(self.kube(SOURCE) + ["exec", "-i", helper, "--", "python", "-"], code))
            fixture = {"sets": [{"id": old["track_id"], "share_token": old["share_token"], "bpm": 128,
                                  "bpm_end": None, "genre": "House, Techno", "comment": "Synthetic transition",
                                  "audio_sha256": old["audio_sha256"]}, new]}
            self.fixture_file.write_text(json.dumps(fixture), encoding="utf-8")
        return fixture

    def cleanup_target(self):
        record = json.loads(self.target_record.read_text())
        namespace = self.get("namespace", TARGET)
        assert TARGET != SOURCE and namespace["metadata"]["uid"] == record["uid"]
        assert namespace["metadata"]["labels"].get("purpose") == "p11-restore"
        assert namespace["metadata"]["labels"].get("p11-run") == record["run_id"]
        self.call(self.admin + ["delete", "namespace", TARGET, "--wait=true", "--timeout=120s"])

    def run(self):
        absent = subprocess.run(self.admin + ["get", "namespace", TARGET], capture_output=True, text=True)
        assert absent.returncode and "NotFound" in absent.stderr, "Restore-Namespace muss frei sein"
        fixture = self.fixture()
        pod = self.source_pod()
        baseline = self.snapshot(SOURCE, pod["metadata"]["name"])
        assert baseline["counts"] == {"tracks": 2, "comments": 2, "shares": 2, "admin_sessions": 0}
        function = check_function(self.config, SOURCE, fixture)
        self.save("baseline", {"pod_uid": pod["metadata"]["uid"], "pvc_uid": self.source_claim["metadata"]["uid"],
                               "data": baseline, "function": function})
        print("PASS: synthetischer Einzelwert und Bereich mit zwei gültigen Freigaben erfasst", flush=True)
        self.call(self.kube(SOURCE) + ["delete", "pod", pod["metadata"]["name"], "--wait=true"])
        self.call(self.kube(SOURCE) + ["rollout", "status", "deployment/" + APP, "--timeout=90s"])
        replacement = self.source_pod()
        assert replacement["metadata"]["uid"] != pod["metadata"]["uid"]
        after = self.snapshot(SOURCE, replacement["metadata"]["name"])
        assert after == baseline
        assert self.get("pvc", APP, SOURCE)["metadata"]["uid"] == self.source_claim["metadata"]["uid"]
        self.save("pod-ersatz", {"old_pod_uid": pod["metadata"]["uid"], "new_pod_uid": replacement["metadata"]["uid"],
                                 "pvc_uid": self.source_claim["metadata"]["uid"], "data_equal": True,
                                 "data": after, "function": check_function(self.config, SOURCE, fixture)})
        print("PASS: anderer Pod, gleicher PVC; logische Daten und Audio-SHA-256 unverändert", flush=True)
        archive = self.private / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + self.run_id + ".zip")
        with self.mounted_source() as helper:
            assert self.snapshot(SOURCE, helper) == baseline
            summary = self.backup_command(SOURCE, helper, "create")
            self.backup_command(SOURCE, helper, "verify")
            raw = self.call(self.kube(SOURCE) + ["exec", helper, "--", "cat", "/tmp/p11.zip"], binary=True)
            with archive.open("xb") as output:
                output.write(raw)
        self.save("sicherung", {"created_at_utc": datetime.now(timezone.utc).isoformat(),
                                "counts": summary["counts"], "files": summary["files"], "verified": True,
                                "archive_sha256": hashlib.sha256(raw).hexdigest(),
                                "location": "private LOCALAPPDATA/SetFlow/p11-state, outside repository",
                                "reference": baseline})
        print("PASS: konsistentes Archiv bei gestoppter App erstellt und ausserhalb Git gesichert", flush=True)
        manifests = json.loads((ROOT / "Fachlich/Anwendung/deploy/restore/p11-target.json").read_text())
        manifests["namespace"]["metadata"]["labels"]["p11-run"] = self.run_id
        self.call(self.admin + ["create", "-f", "-"], json.dumps(manifests["namespace"]))
        namespace = self.get("namespace", TARGET)
        self.target_record.write_text(json.dumps({"uid": namespace["metadata"]["uid"], "run_id": self.run_id}))
        self.call(self.kube(TARGET) + ["create", "-f", "-"], json.dumps(manifests["claim"]))
        name = "p11-restore-" + self.run_id
        self.call(self.kube(TARGET) + ["create", "-f", "-"], json.dumps(self.helper(TARGET, name, COPY_CLAIM)))
        self.call(self.kube(TARGET) + ["wait", "--for=condition=Ready", "pod/" + name, "--timeout=90s"])
        claim = self.get("pvc", COPY_CLAIM, TARGET)
        assert claim["metadata"]["uid"] != self.source_claim["metadata"]["uid"]
        assert claim["spec"]["volumeName"] != self.source_claim["spec"]["volumeName"]
        self.call(self.kube(TARGET) + ["exec", "-i", name, "--", "python", "-c",
                   "import sys;from pathlib import Path;Path('/tmp/p11.zip').write_bytes(sys.stdin.buffer.read())"],
                  data=raw, binary=True)
        self.backup_command(TARGET, name, "verify")
        restored = self.backup_command(TARGET, name, "restore")
        assert restored["counts"] == baseline["counts"]
        assert self.snapshot(TARGET, name) == baseline
        self.call(self.kube(TARGET) + ["delete", "pod", name, "--wait=true"])
        chart = ROOT / "Fachlich/Anwendung/deploy/helm/setflow"
        helm = [self.helm, "--kubeconfig", str(self.config)]
        args = ["--set-string", "image.digest=" + self.image.split("@")[1],
                "--set-string", "persistence.existingClaim=" + COPY_CLAIM]
        self.call(helm + ["lint", str(chart), "--strict", *args])
        self.call(helm + ["install", "setflow-p11", str(chart), "-n", TARGET, *args,
                          "--wait", "--timeout", "90s"])
        self.call(helm + ["test", "setflow-p11", "-n", TARGET, "--logs", "--timeout", "90s"])
        pods = json.loads(self.call(self.kube(TARGET) + ["get", "pods", "-o", "json"]))["items"]
        restored_pod = next(p for p in pods if any(o["kind"] == "ReplicaSet" for o in p["metadata"].get("ownerReferences", [])))
        assert self.snapshot(TARGET, restored_pod["metadata"]["name"]) == baseline
        self.save("restore", {"source_namespace": SOURCE, "restore_namespace": TARGET,
                              "source_pvc_uid": self.source_claim["metadata"]["uid"],
                              "restore_pvc_uid": claim["metadata"]["uid"],
                              "source_pv": self.source_claim["spec"]["volumeName"], "restore_pv": claim["spec"]["volumeName"],
                              "image": self.image, "data_equal_to_backup": True,
                              "data": baseline, "helm_test": "pass",
                              "function": check_function(self.config, TARGET, fixture)})
        print("PASS: Restore auf eigenem PVC; Integrität, logische Zeilen, Anzahlen, Audio und Freigaben stimmen", flush=True)
        written = check_function(self.config, TARGET, fixture, write_copy=True)
        source_after = self.snapshot(SOURCE, self.source_pod()["metadata"]["name"])
        copy_after = self.snapshot(TARGET, restored_pod["metadata"]["name"])
        assert source_after == baseline
        assert copy_after["counts"]["comments"] == baseline["counts"]["comments"] + 1
        self.save("isolation", {"write_copy": written, "source_unchanged": True,
                                "source_counts": source_after["counts"], "copy_counts_after_write": copy_after["counts"]})
        self.cleanup_target()
        assert self.get("namespace", SOURCE)["metadata"]["uid"] == self.source_namespace_uid
        assert self.get("pvc", APP, SOURCE)["metadata"]["uid"] == self.source_claim["metadata"]["uid"]
        self.save("abschluss", {"source_namespace": SOURCE, "source_namespace_uid": self.source_namespace_uid,
                                "source_pvc_uid": self.source_claim["metadata"]["uid"], "source_preserved": True,
                                "restore_namespace_removed": True, "private_archive_retained": True,
                                "final_function": check_function(self.config, SOURCE, fixture)})
        print("PASS: Schreibprobe blieb in der Kopie; eigener Restore-Namespace entfernt, Quelle gesund", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--admin-kubeconfig", type=Path, required=True)
    p.add_argument("--helm", type=Path, required=True)
    p.add_argument("--evidence-prefix", type=Path, required=True)
    p.add_argument("--cleanup-only", action="store_true")
    args = p.parse_args()
    audit = Audit(args.admin_kubeconfig, args.helm, args.evidence_prefix)
    if args.cleanup_only:
        audit.cleanup_target()
    else:
        audit.run()


if __name__ == "__main__":
    main()
