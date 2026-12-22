"""P10: synthetische Freigabe, Audio und UI über temporären Loopback-Zugang prüfen."""
import argparse
import hashlib
import json
from pathlib import Path
import queue
import re
import subprocess
import threading
from urllib.request import Request, urlopen


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--admin-kubeconfig", required=True)
    p.add_argument("--fixture-path", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    admin = ["kubectl", "--kubeconfig", args.admin_kubeconfig]
    context = subprocess.run(admin + ["config", "current-context"], capture_output=True, text=True, check=True)
    assert context.stdout.strip() == "kind-setflow-sem4-p08"
    fixture = json.loads(args.fixture_path.read_text())
    process = subprocess.Popen(admin + ["-n", "setflow-p08", "port-forward", "service/setflow-p08-setflow",
                                        ":8000", "--address", "127.0.0.1"],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    lines = queue.Queue()
    threading.Thread(target=lambda: [lines.put(line) for line in process.stdout], daemon=True).start()
    try:
        for _ in range(60):
            try:
                match = re.search(r"127\.0\.0\.1:(\d+)", lines.get(timeout=0.5))
            except queue.Empty:
                continue
            if match:
                address = "http://127.0.0.1:" + match[1]
                break
        else:
            raise RuntimeError("Keine private Portweiterleitung erreichbar")

        def read(path, headers=None):
            request = Request(address + path, headers=headers or {})
            with urlopen(request, timeout=10) as response:
                return response.status, response.read()

        headers = {"X-Share-Token": fixture["share_token"]}
        tid = str(fixture["track_id"])
        assert json.loads(read("/health")[1]) == {"status": "ok"}
        track = json.loads(read("/shared/" + tid, headers)[1])
        assert track["bpm"] == 128 and track["genre"] == "House, Techno"
        comments = json.loads(read("/tracks/" + tid + "/comments", headers)[1])
        assert len(comments) == 1 and comments[0]["body"] == "Synthetic transition"
        audio = read("/tracks/" + tid + "/audio", headers)[1]
        sha = hashlib.sha256(audio).hexdigest()
        assert sha == fixture["audio_sha256"]
        status, prefix = read("/tracks/" + tid + "/audio", {**headers, "Range": "bytes=0-3"})
        assert status == 206 and prefix == b"RIFF"
        ui = read("/")[1].decode()
        assert "SetFlow" in ui
        proof = {"health": "ok", "shared_set": "pass", "bpm": track["bpm"],
                 "comma_genres": "pass", "comments": "pass", "audio_sha256": sha,
                 "audio_range": 206, "setflow_ui": "pass", "bpm_range_ui": "BPM oder Bereich" in ui}
        args.output.write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")
        print("PASS: Health, synthetisches Alt-Set, Genres, Kommentar, Freigabe, Audio/Teilabruf und SetFlow-UI")
    finally:
        process.terminate()
        process.wait(timeout=15)


if __name__ == "__main__":
    main()
