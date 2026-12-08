"""M4: เทียบ bytes ที่สแกน ระหว่างแบบไม่กรอง / กรอง partition / เลือกคอลัมน์ / กรอง cluster
python bigquery/src/cost_compare.py  -> พิมพ์ตาราง และเขียน docs/COST.md"""
from pathlib import Path

from google.cloud import bigquery

PROJECT = "scam-triage-bq"
T = f"`{PROJECT}.scam_triage.triage`"
R = f"`{PROJECT}.scam_triage.reports`"
LAST7_DATE = "DATE(reported_at) >= DATE_SUB(CURRENT_DATE(), INTERVAL 7 DAY)"
LAST7_TS = "reported_at >= TIMESTAMP(DATE_SUB(CURRENT_DATE(), INTERVAL 7 DAY))"
OUT = Path(__file__).resolve().parents[1] / "docs" / "COST.md"

CASES = [
    ("SELECT * ทั้งตาราง", f"SELECT * FROM {T}"),
    ("SELECT * + กรอง 7 วัน ด้วย DATE()", f"SELECT * FROM {T} WHERE {LAST7_DATE}"),
    ("SELECT * + กรอง 7 วัน ด้วย TIMESTAMP", f"SELECT * FROM {T} WHERE {LAST7_TS}"),
    ("2 คอลัมน์ ทั้งตาราง", f"SELECT report_id, priority_score FROM {T}"),
    ("2 คอลัมน์ + กรอง 7 วัน", f"SELECT report_id, priority_score FROM {T} WHERE {LAST7_TS}"),
    ("cluster: report_id = เดียว", f"SELECT * FROM {T} WHERE report_id = 'R0002273'"),
    ("cluster: reports channel = 'app'", f"SELECT * FROM {R} WHERE channel = 'app'"),
]


def main():
    client = bigquery.Client(project=PROJECT)
    lines = ["| case | dry-run bytes | actual bytes processed | bytes billed |", "|---|---|---|---|"]
    for name, sql in CASES:
        dry = client.query(sql, job_config=bigquery.QueryJobConfig(dry_run=True))
        job = client.query(sql, job_config=bigquery.QueryJobConfig(use_query_cache=False))
        job.result()
        lines.append(f"| {name} | {dry.total_bytes_processed:,} | "
                     f"{job.total_bytes_processed:,} | {job.total_bytes_billed:,} |")
    table = "\n".join(lines)
    print(table)
    OUT.write_text("# Cost comparison (สร้างโดย cost_compare.py)\n\n" + table + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()