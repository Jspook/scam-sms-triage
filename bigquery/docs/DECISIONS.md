# Decisions

## 2026-12-08 BigQuery sandbox
- Project `scam-triage-bq` แบบ sandbox
- ข้อจำกัด (https://docs.cloud.google.com/bigquery/docs/sandbox, อัปเดต 2026-12-03):
  storage 10 GiB, query 1 TiB/เดือน, ตารางและ partition หมดอายุใน 60 วัน,
  ใช้ DML (INSERT/UPDATE/DELETE) และ streaming ไม่ได้ → ต้องโหลดใหม่ทั้งตารางด้วยสคริปต์
- partition/cluster ใน sandbox: ยังไม่ยืนยัน จะทดสอบใน M2

## 2026-12-08 เครื่องมือ
- ใช้ Python client (`google-cloud-bigquery`) เพราะเขียน test ได้และรันซ้ำได้ด้วยคำสั่งเดียว
- Login ด้วย ADC (`gcloud auth application-default login`) จึงไม่มี key file ใน repo

## 2026-12-08 ที่เก็บงาน
- เก็บในโฟลเดอร์ `bigquery/` ของ repo เดิม บน branch `bigquery-warehouse` ไม่แยก repo ใหม่