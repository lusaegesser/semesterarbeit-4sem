"""Nur lesender Vergleich von SQLite, logischen Zeilen und Audio-Dateien im Test-PVC."""
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import sys


def snapshot(directory):
    database = directory / "archive.db"
    assert database.is_file() and not database.is_symlink()
    with closing(sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        rows, counts = {}, {}
        for name in ("tracks", "comments", "shares", "admin_sessions"):
            exists = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (name,)).fetchone()
            values = db.execute(f'SELECT * FROM "{name}" ORDER BY rowid').fetchall() if exists else []
            counts[name] = len(values)
            rows[name] = values
        columns = [row[1] for row in db.execute("PRAGMA table_info(tracks)")]
        for (relative,) in db.execute("SELECT audio_file FROM tracks WHERE audio_file IS NOT NULL"):
            assert relative.startswith("uploads/") and len(Path(relative).parts) == 2
            assert (directory / relative).is_file()
    audio = {}
    for path in sorted((directory / "uploads").iterdir()):
        assert path.is_file() and not path.is_symlink()
        with path.open("rb") as stream:
            audio["uploads/" + path.name] = hashlib.file_digest(stream, "sha256").hexdigest()
    fingerprint = hashlib.sha256(json.dumps(rows, ensure_ascii=False, sort_keys=True,
                                          separators=(",", ":")).encode("utf-8")).hexdigest()
    return {"integrity": "ok", "counts": counts, "logical_rows_sha256": fingerprint,
            "audio_sha256": audio, "bpm_end_present": "bpm_end" in columns,
            "admin_hash_present": (directory / "admin-password.hash").exists()}


if __name__ == "__main__":
    print(json.dumps(snapshot(Path(sys.argv[1] if len(sys.argv) > 1 else "/app/data"))))
