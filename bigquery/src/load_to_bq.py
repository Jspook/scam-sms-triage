"""M2: โหลด Parquet ขึ้น BigQuery แบบ partition รายวัน + cluster
รันซ้ำได้: เขียนทับตารางเดิมทั้งตาราง (sandbox ใช้ INSERT ไม่ได้ และตารางหมดอายุใน 60 วัน)"""
from pathlib import Path

from google.cloud import bigquery

PROJECT = "scam-triage-bq"
DATASET = "scam_triage"
ROOT = Path(__file__).resolve().parents[2]
PARQUET_DIR = ROOT / "data" / "processed" / "bigquery"
CLUSTER = {"triage": ["report_id"], "reports": ["channel"]}  # ตาราง -> คอลัมน์ cluster


def load_table(client, name):
    table_id = f"{PROJECT}.{DATASET}.{name}"
    config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.PARQUET,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
        time_partitioning=bigquery.TimePartitioning(
            type_=bigquery.TimePartitioningType.DAY, field="reported_at"
        ),
        clustering_fields=CLUSTER[name],
    )
    with open(PARQUET_DIR / f"{name}.parquet", "rb") as f:
        client.load_table_from_file(f, table_id, job_config=config).result()
    t = client.get_table(table_id)
    ts_type = next(c.field_type for c in t.schema if c.name == "reported_at")
    print(f"{table_id}: rows={t.num_rows} reported_at={ts_type} "
          f"partition={t.time_partitioning.field} cluster={t.clustering_fields}")


def main():
    client = bigquery.Client(project=PROJECT)
    ds = bigquery.Dataset(f"{PROJECT}.{DATASET}")
    ds.location = "US"
    client.create_dataset(ds, exists_ok=True)
    for name in CLUSTER:
        load_table(client, name)


if __name__ == "__main__":
    main()