"""Funktionsprüfung der privaten synthetischen Fixture; nur zwei feste Test-Namespaces."""
from contextlib import contextmanager
import hashlib
import json
import queue
import re
import subprocess
import threading
from urllib.request import Request, urlopen

SOURCE = "setflow-p08"
TARGET = "setflow-p11-restore"


@contextmanager
def endpoint(admin_config, namespace):
    assert namespace in {SOURCE, TARGET}
    release = "setflow-p08" if namespace == SOURCE else "setflow-p11"
    process = subprocess.Popen(["kubectl", "--kubeconfig", str(admin_config), "-n", namespace,
                                "port-forward", "service/" + release + "-setflow", ":8000",
                                "--address", "127.0.0.1"],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    lines = queue.Queue()
    threading.Thread(target=lambda: [lines.put(line) for line in process.stdout], daemon=True).start()
    try:
        for _ in range(60):
            try:
                match = re.search(r"Forwarding from 127\.0\.0\.1:(\d+)", lines.get(timeout=0.5))
            except queue.Empty:
                continue
            if match:
                yield "http://127.0.0.1:" + match[1]
                return
        raise RuntimeError("Keine temporäre Loopback-Weiterleitung verfügbar")
    finally:
        process.terminate()
        process.wait(timeout=15)


def check_function(admin_config, namespace, fixture, write_copy=False):
    if write_copy:
        assert namespace == TARGET, "Schreibprobe ausschliesslich in der Restore-Kopie"
    with endpoint(admin_config, namespace) as address:
        def request(path, headers=None, body=None):
            headers = dict(headers or {})
            if body is not None:
                headers.update({"X-Archive-Request": "1", "Content-Type": "application/json"})
            req = Request(address + path, headers=headers,
                          data=json.dumps(body).encode() if body is not None else None)
            with urlopen(req, timeout=15) as response:
                return response.status, response.read()

        assert json.loads(request("/health")[1]) == {"status": "ok"}
        proof = {"namespace": namespace, "health": "ok", "sets": []}
        for item in fixture["sets"]:
            tid = str(item["id"])
            headers = {"X-Share-Token": item["share_token"]}
            track = json.loads(request("/shared/" + tid, headers)[1])
            assert (track["bpm"], track["bpm_end"], track["genre"]) == (item["bpm"], item["bpm_end"], item["genre"])
            comments = json.loads(request("/tracks/" + tid + "/comments", headers)[1])
            assert any(comment["body"] == item["comment"] for comment in comments)
            audio = request("/tracks/" + tid + "/audio", headers)[1]
            assert hashlib.sha256(audio).hexdigest() == item["audio_sha256"]
            status, prefix = request("/tracks/" + tid + "/audio", {**headers, "Range": "bytes=0-3"})
            assert status == 206 and prefix == b"RIFF"
            proof["sets"].append({"id": item["id"], "bpm": track["bpm"], "bpm_end": track["bpm_end"],
                                  "comma_genres": "pass", "share": "valid", "comment": "pass",
                                  "audio_sha256": item["audio_sha256"], "range_http": 206})
        assert "SetFlow" in request("/")[1].decode()
        if write_copy:
            item = fixture["sets"][-1]
            status, _ = request("/tracks/" + str(item["id"]) + "/comments",
                                {"X-Share-Token": item["share_token"]},
                                {"author": "P11 restore probe", "body": "Isolation write probe", "seconds": 0})
            assert status == 201
            proof["isolated_write_http"] = status
    proof["loopback_closed"] = True
    return proof
