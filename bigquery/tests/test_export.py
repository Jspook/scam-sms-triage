"""เทสต์ bigquery/src/export_from_duckdb.py ด้วย DuckDB ชั่วคราว (ไม่ต้องต่อ BigQuery)"""
import sys
from datetime import timedelta
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from export_from_duckdb import export  # noqa: E402


def make_db(path):
    con = duckdb.connect(str(path))
    con.execute("CREATE SCHEMA mart; CREATE SCHEMA clean;")
    con.execute("""
        CREATE TABLE mart.triage AS SELECT * FROM (VALUES
            ('R1', TIMESTAMP '2026-01-01 08:00:00', 1),
            ('R2', TIMESTAMP '2026-01-10 09:30:00', 2),
            ('R3', TIMESTAMP '2026-01-30 23:50:00', 3)
        ) AS t(report_id, reported_at, review_rank)
    """)
    con.execute("""
        CREATE TABLE clean.reports AS
        SELECT report_id, reported_at, 'app' AS channel FROM mart.triage
    """)
    con.close()


def test_row_counts_match(tmp_path):
    make_db(tmp_path / "t.duckdb")
    _, counts = export(tmp_path / "t.duckdb", tmp_path / "out")
    assert counts == {"triage": 3, "reports": 3}


def test_latest_date_becomes_yesterday(tmp_path):
    make_db(tmp_path / "t.duckdb")
    export(tmp_path / "t.duckdb", tmp_path / "out")
    path = (tmp_path / "out" / "triage.parquet").as_posix()
    latest, yesterday = duckdb.connect().execute(
        f"SELECT max(reported_at)::DATE, current_date - 1 FROM read_parquet('{path}')"
    ).fetchone()
    assert latest == yesterday


def test_shift_keeps_order_and_gaps(tmp_path):
    make_db(tmp_path / "t.duckdb")
    export(tmp_path / "t.duckdb", tmp_path / "out")
    path = (tmp_path / "out" / "triage.parquet").as_posix()
    rows = duckdb.connect().execute(
        f"SELECT report_id, reported_at FROM read_parquet('{path}') ORDER BY reported_at"
    ).fetchall()
    assert [r[0] for r in rows] == ["R1", "R2", "R3"]
    assert rows[1][1] - rows[0][1] == timedelta(days=9, hours=1, minutes=30)