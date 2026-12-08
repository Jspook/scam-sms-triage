# scam-sms-triage บน BigQuery

ย้าย `mart.triage` และ `clean.reports` จาก DuckDB ขึ้น BigQuery sandbox (ฟรี)
ออกแบบตารางแบบ partition + cluster, เขียน query วิเคราะห์ 5 ข้อ และวัด bytes ที่แต่ละ query สแกน

> **ข้อมูลเป็นข้อมูลสังเคราะห์ 4,850 แถว** โปรเจกต์นี้โชว์การออกแบบและคุมต้นทุนบน cloud warehouse
> ไม่ได้โชว์การจัดการข้อมูลขนาดใหญ่ ดูข้อจำกัดใน [docs/LIMITS.md](docs/LIMITS.md)

## Pipeline
```
DuckDB (mart.triage, clean.reports)
  │ src/export_from_duckdb.py  (เลื่อนวันที่ ดู docs/DECISIONS.md)
  ▼
data/processed/bigquery/*.parquet
  │ src/load_to_bq.py  (WRITE_TRUNCATE, partition DAY(reported_at), cluster)
  ▼
BigQuery scam_triage.triage + scam_triage.reports
  │ src/run_query.py, src/cost_compare.py
  ▼
docs/RESULTS.md, docs/COST.md
```

## เริ่มใช้งาน (Windows PowerShell, ที่ root ของ repo)
ต้องรัน pipeline หลักให้ได้ `data/processed/triage.duckdb` ก่อน (ดู README หลัก) และติดตั้ง [Google Cloud CLI](https://cloud.google.com/sdk/docs/install)
```powershell
python -m pip install -r requirements.txt
gcloud auth application-default login
python bigquery/src/export_from_duckdb.py
python bigquery/src/load_to_bq.py
python bigquery/src/run_query.py
python bigquery/src/cost_compare.py
python -m pytest -q bigquery/tests
```
ตารางใน sandbox หมดอายุใน 60 วัน ถ้าหายให้รัน export + load ใหม่
ถ้าตารางหาย ให้รัน python bigquery/src/reload.py

## ผลลัพธ์ (รันวันที่ 2026-12-08)
จำนวนแถว: DuckDB = Parquet = BigQuery = 4,850

เทียบวิธีจัดอันดับ (Q5) ตรงกับ DuckDB ทุกค่า ผลบนข้อมูลสังเคราะห์:

| N | report_count อย่างเดียว | priority_score |
|---|---|---|
| 20 | 20 | 20 |
| 100 | 100 | 100 |
| 500 | 476 | 500 |
| 1000 | 864 | 1000 |

ผลที่ดีขึ้นมาจาก "มีลิงก์หรือไม่" มากกว่าความเก่งของโมเดล: รายงานที่ไม่มีลิงก์ 3,149 แถวได้คะแนน 0
และจำนวนรายงานที่มีลิงก์ (1,701) เท่ากับจำนวน scam (1,701) พอดี

## ต้นทุนการสแกน (`python bigquery/src/cost_compare.py`)
| query | bytes processed | เทียบ SELECT * |
|---|---|---|
| SELECT * ทั้งตาราง | 1,098,306 | – |
| SELECT * + กรอง partition 7 วัน | 246,893 | −77.5% |
| 2 คอลัมน์ ทั้งตาราง | 87,300 | −92.1% |
| 2 คอลัมน์ + กรอง 7 วัน | 28,522 | −97.4% |
| cluster `channel = 'app'` (รันจริง) | 959,062 จาก 971,041 | −1.2% |

- เลือกคอลัมน์ลดได้มากสุด (BigQuery เก็บแบบ columnar), partition pruning ได้ผลจริง
- cluster แทบไม่มีผลเพราะข้อมูลเล็ก
- **bytes billed = 10,485,760 ทุก query** (ขั้นต่ำ 10 MB ต่อ query) ที่ขนาดนี้การออกแบบจึงยังไม่ลดเงินจริง

## เอกสาร
- [docs/DECISIONS.md](docs/DECISIONS.md) เหตุผลการตัดสินใจ
- [docs/RESULTS.md](docs/RESULTS.md) ผลทั้ง 5 query
- [docs/COST.md](docs/COST.md) ตารางต้นทุนเต็ม
- [docs/LIMITS.md](docs/LIMITS.md) ข้อจำกัด