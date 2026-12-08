# Cost comparison (สร้างโดย cost_compare.py)

| case | dry-run bytes | actual bytes processed | bytes billed |
|---|---|---|---|
| SELECT * ทั้งตาราง | 1,098,306 | 1,098,306 | 10,485,760 |
| SELECT * + กรอง 7 วัน ด้วย DATE() | 246,893 | 246,893 | 10,485,760 |
| SELECT * + กรอง 7 วัน ด้วย TIMESTAMP | 246,893 | 246,893 | 10,485,760 |
| 2 คอลัมน์ ทั้งตาราง | 87,300 | 87,300 | 10,485,760 |
| 2 คอลัมน์ + กรอง 7 วัน | 28,522 | 28,522 | 10,485,760 |
| cluster: report_id = เดียว | 1,098,306 | 1,098,140 | 10,485,760 |
| cluster: reports channel = 'app' | 971,041 | 959,062 | 10,485,760 |
