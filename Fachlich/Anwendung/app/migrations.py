"""Additive SQLite-Erweiterung mit geprüfter Sicherung vor der Änderung."""

from datetime import datetime, timezone
from pathlib import Path
import sqlite3
import tempfile

from sqlalchemy import inspect


def ensure_bpm_range_column(engine):
    if "tracks" not in inspect(engine).get_table_names():
        return None
    if "bpm_end" in {column["name"] for column in inspect(engine).get_columns("tracks")}:
        return None
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Bestehende Datenbanken benötigen eine geprüfte SQLite-Migration")

    backup = None
    database = engine.url.database
    if database and database != ":memory:":
        source = Path(database)
        directory = source.parent / "schema-backups"
        directory.mkdir(exist_ok=True)
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        with tempfile.NamedTemporaryFile(
            dir=directory, prefix=f"before-bpm-range-{timestamp}-", suffix=".sqlite3", delete=False
        ) as file:
            backup = Path(file.name)
        with sqlite3.connect(source) as original, sqlite3.connect(backup) as saved:
            original.backup(saved)
            if saved.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise RuntimeError("Schema-Sicherung ist nicht integer; Migration abgebrochen")

    with engine.connect() as connection:
        connection.exec_driver_sql("BEGIN IMMEDIATE")
        columns = {row[1] for row in connection.exec_driver_sql("PRAGMA table_info(tracks)")}
        if "bpm_end" not in columns:
            connection.exec_driver_sql("ALTER TABLE tracks ADD COLUMN bpm_end INTEGER")
        connection.commit()
    return backup
