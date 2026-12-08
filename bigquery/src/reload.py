"""โหลดข้อมูลขึ้น BigQuery ใหม่ทั้งหมดด้วยคำสั่งเดียว (ใช้เมื่อตารางใน sandbox หมดอายุ)
python bigquery/src/reload.py"""
from export_from_duckdb import main as export_main
from load_to_bq import main as load_main

if __name__ == "__main__":
    export_main()  # เลื่อนวันที่ใหม่ให้ล่าสุด = เมื่อวาน
    load_main()