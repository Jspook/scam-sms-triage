"""M1: export mart.triage และ clean.reports จาก DuckDB เป็นไฟล์ Parquet"""
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "data" / "processed" / "triage.duckdb"
OUT = ROOT / "data" / "processed" / "bigquery"
TABLES = {"triage": "mart.triage", "reports": "clean.reports"}


def export(db_path, out_dir):
    """export ทุกตารางใน TABLES แล้วคืน (shift, {ชื่อ: จำนวนแถวในไฟล์})"""
    out_dir.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(db_path), read_only=True)
    # sandbox ลบ partition ที่เก่ากว่า 60 วัน จึงเลื่อนทุกแถวเท่ากันให้วันล่าสุด = เมื่อวาน
    shift = con.execute(
        "SELECT date_diff('day', max(reported_at)::DATE, current_date) - 1 FROM mart.triage"
    ).fetchone()[0]
    print(f"shift reported_at by {shift} days")
    counts = {}
    for name, table in TABLES.items():
        path = (out_dir / f"{name}.parquet").as_posix()
        con.execute(f"""
            COPY (SELECT * REPLACE (reported_at + to_days({shift}) AS reported_at) FROM {table})
            TO '{path}' (FORMAT PARQUET)
        """)
        n_db = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        n_file = con.execute(f"SELECT count(*) FROM read_parquet('{path}')").fetchone()[0]
        print(f"{table}: duckdb={n_db} parquet={n_file} -> {path}")
        assert n_db == n_file, "จำนวนแถวไม่ตรง"
        counts[name] = n_file
    con.close()
    return shift, counts


def main():
    export(DB, OUT)


if __name__ == "__main__":
    main()