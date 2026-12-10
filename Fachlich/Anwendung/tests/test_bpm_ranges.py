import hashlib
import sqlite3

import pytest
from sqlalchemy import create_engine, inspect

from app.migrations import ensure_bpm_range_column


def payload(**values):
    return {"title": "Range set", "artist": "Test DJ", "genre": "House, Techno",
            "bpm": 127, "key": "Am", "status": "Draft", **values}


def test_bpm_range_create_edit_filter_share_and_return_to_single(client):
    created = client.post("/tracks/", json=payload(bpm_end=150))
    assert created.status_code == 200
    track_id = created.json()["id"]
    assert (created.json()["bpm"], created.json()["bpm_end"]) == (127, 150)
    assert client.get(f"/tracks/{track_id}").json()["genre"] == "House, Techno"
    assert [track["id"] for track in client.get("/tracks/?min_bpm=140&max_bpm=145").json()] == [track_id]
    assert client.get("/tracks/?min_bpm=151").json() == []
    assert client.get("/tracks/?min_bpm=150&max_bpm=100").status_code == 422
    shared = client.post(f"/tracks/{track_id}/share").json()["path"].split("share=")[1]
    assert client.get(f"/shared/{track_id}", headers={"X-Share-Token": shared}).json()["bpm_end"] == 150
    edited = client.put(f"/tracks/{track_id}", json=payload(bpm=130, bpm_end=160))
    assert (edited.json()["bpm"], edited.json()["bpm_end"]) == (130, 160)
    invalid = client.put(f"/tracks/{track_id}", json=payload(bpm=180, bpm_end=120))
    assert invalid.status_code == 422
    assert client.get(f"/tracks/{track_id}").json()["bpm_end"] == 160
    single = client.put(f"/tracks/{track_id}", json=payload(bpm=128))
    assert single.json()["bpm"] == 128
    assert single.json()["bpm_end"] is None


@pytest.mark.parametrize("bpm", [0, 128, 400])
def test_single_bpm_payload_remains_supported(client, bpm):
    response = client.post("/tracks/", json=payload(bpm=bpm))
    assert response.status_code == 200
    assert response.json()["bpm"] == bpm
    assert response.json()["bpm_end"] is None


@pytest.mark.parametrize("bpm,end", [
    (-1, None), (401, None), (127, 126), (127, 127), (0, 150),
    (127, 401), (127.5, None), (True, None), (127, 150.5), (127, "150"),
])
def test_invalid_bpm_values_are_rejected_without_creating_a_set(client, bpm, end):
    assert client.post("/tracks/", json=payload(bpm=bpm, bpm_end=end)).status_code == 422
    assert client.get("/tracks/").json() == []


def legacy_database(tmp_path):
    path = tmp_path / "archive.db"
    with sqlite3.connect(path) as database:
        database.executescript("""
            CREATE TABLE tracks(id INTEGER PRIMARY KEY, title TEXT, artist TEXT,
              genre TEXT, bpm INTEGER, key TEXT, status TEXT, audio_file TEXT);
            INSERT INTO tracks VALUES(1,'Legacy','Test DJ','House, Techno',128,'Am','Draft','uploads/test.wav');
            CREATE TABLE comments(id INTEGER PRIMARY KEY, track_id INTEGER, body TEXT);
            INSERT INTO comments VALUES(1,1,'Synthetic feedback');
            CREATE TABLE shares(token_hash TEXT PRIMARY KEY, track_id INTEGER);
            INSERT INTO shares VALUES('synthetic-share-digest',1);
        """)
    (tmp_path / "uploads").mkdir()
    audio = tmp_path / "uploads/test.wav"
    audio.write_bytes(b"RIFF-synthetic-migration-test")
    return path, audio


def test_legacy_sqlite_migration_keeps_rows_audio_and_verified_backup(tmp_path):
    path, audio = legacy_database(tmp_path)
    before = hashlib.sha256(audio.read_bytes()).hexdigest()
    engine = create_engine(f"sqlite:///{path.as_posix()}")
    try:
        backup = ensure_bpm_range_column(engine)
        assert backup.is_file()
        with sqlite3.connect(backup) as saved:
            assert saved.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            assert "bpm_end" not in {row[1] for row in saved.execute("PRAGMA table_info(tracks)")}
            assert saved.execute("SELECT bpm, genre FROM tracks").fetchone() == (128, "House, Techno")
        with sqlite3.connect(path) as current:
            assert current.execute("SELECT bpm,bpm_end,genre FROM tracks").fetchone() == (128, None, "House, Techno")
            assert current.execute("SELECT body FROM comments").fetchone()[0] == "Synthetic feedback"
            assert current.execute("SELECT token_hash FROM shares").fetchone()[0] == "synthetic-share-digest"
        assert hashlib.sha256(audio.read_bytes()).hexdigest() == before
        assert ensure_bpm_range_column(engine) is None
        assert len(list((tmp_path / "schema-backups").glob("*.sqlite3"))) == 1
    finally:
        engine.dispose()


def test_migration_stops_before_schema_change_when_backup_cannot_be_created(tmp_path, monkeypatch):
    path, _ = legacy_database(tmp_path)
    engine = create_engine(f"sqlite:///{path.as_posix()}")
    def denied(*args, **kwargs):
        raise PermissionError("Synthetic backup failure")
    monkeypatch.setattr("app.migrations.tempfile.NamedTemporaryFile", denied)
    try:
        with pytest.raises(PermissionError):
            ensure_bpm_range_column(engine)
        assert "bpm_end" not in {column["name"] for column in inspect(engine).get_columns("tracks")}
        with sqlite3.connect(path) as current:
            assert current.execute("SELECT bpm FROM tracks").fetchone()[0] == 128
    finally:
        engine.dispose()
