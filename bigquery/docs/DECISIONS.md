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

## 2026-12-08 M1–M2 การออกแบบตาราง
- export 2 ตาราง (`triage` จาก mart.triage, `reports` จาก clean.reports) แล้ว JOIN บน BigQuery
  เพราะ channel และ synthetic_label อยู่ใน clean.reports เท่านั้น
- เลื่อน `reported_at` ทุกแถวเท่ากัน (2026-12-08 เลื่อน 311 วัน) ให้วันล่าสุด = เมื่อวาน
  เพราะ sandbox ลบ partition ที่วันที่เก่ากว่า 60 วัน (นับจากวันของ partition ไม่ใช่วันโหลด)
  ลำดับข้อมูลไม่เปลี่ยน ข้อมูลเป็นข้อมูลสังเคราะห์
- partition: DAY บน `reported_at` ทั้ง 2 ตาราง (ทดสอบแล้วว่าใช้ใน sandbox ได้)
- cluster: `triage` ด้วย `report_id` (ใช้ JOIN), `reports` ด้วย `channel` (ใช้กรอง/จัดกลุ่ม)
  หมายเหตุ: report_id ไม่ซ้ำกันเลย ประโยชน์จาก cluster จึงน่าจะน้อย จะวัดใน M4