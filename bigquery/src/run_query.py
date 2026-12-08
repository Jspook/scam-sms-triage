"""รัน bigquery/sql/*.sql บน BigQuery แล้วเขียนผลลง docs/RESULTS.md
python bigquery/src/run_query.py            รันจริง เขียน RESULTS.md
python bigquery/src/run_query.py --dry-run  ดูแค่ bytes ที่จะสแกน (ไม่รันจริง)"""
import argparse
from pathlib import Path

from google.cloud import bigquery

PROJECT = "scam-triage-bq"
BASE = Path(__file__).resolve().parents[1]
SQL_DIR = BASE / "sql"
OUT = BASE / "docs" / "RESULTS.md"


def to_markdown(rows, limit=10):
    if not rows:
        return "(no rows)"
    cols = list(rows[0].keys())
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for row in rows[:limit]:
        lines.append("| " + " | ".join(str(row[c]) for c in cols) + " |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    client = bigquery.Client(project=PROJECT)
    parts = ["# Results (สร้างอัตโนมัติโดย run_query.py, ข้อมูลสังเคราะห์ 4,850 แถว)"]
    for path in sorted(SQL_DIR.glob("q*.sql")):
        config = bigquery.QueryJobConfig(dry_run=args.dry_run, use_query_cache=False)
        job = client.query(path.read_text(encoding="utf-8"), job_config=config)
        if args.dry_run:
            print(f"{path.name}: {job.total_bytes_processed:,} bytes")
            continue
        rows = list(job.result())
        print(f"{path.name}: {len(rows)} rows, {job.total_bytes_processed:,} bytes")
        parts.append(f"## {path.name}\n\n{len(rows)} rows, "
                     f"{job.total_bytes_processed:,} bytes processed (แสดง 10 แถวแรก)\n\n"
                     f"{to_markdown(rows)}")
    if not args.dry_run:
        OUT.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
        print(f"wrote {OUT}")


if __name__ == "__main__":
    main()