# Results (สร้างอัตโนมัติโดย run_query.py, ข้อมูลสังเคราะห์ 4,850 แถว)

## q1_top20_weekly.sql

120 rows, 200,422 bytes processed (แสดง 10 แถวแรก)

| week | report_id | hostname | report_count | priority_score |
|---|---|---|---|---|
| 2026-11-02 | R0002273 | gov-refund-th.xyz | 11 | 0.747 |
| 2026-11-02 | R0004878 | th-parcel-pay.xyz | 4 | 0.681 |
| 2026-11-02 | R0000986 | ais-rewards-claim.xyz | 7 | 0.664 |
| 2026-11-02 | R0004811 | bank-secure-verify.xyz | 6 | 0.654 |
| 2026-11-02 | R0001943 | th-parcel-pay.vip | 21 | 0.629 |
| 2026-11-02 | R0004965 | gov-refund-th.top | 16 | 0.615 |
| 2026-11-02 | R0003919 | th-parcel-pay.vip | 17 | 0.604 |
| 2026-11-02 | R0003391 | gov-refund-th.xyz | 4 | 0.586 |
| 2026-11-02 | R0003752 | ais-points-th.xyz | 8 | 0.584 |
| 2026-11-02 | R0003504 | bank-secure-verify.vip | 21 | 0.573 |

## q2_scam_share_by_channel.sql

3 rows, 199,257 bytes processed (แสดง 10 แถวแรก)

| channel | reports | scam | scam_share | avg_priority |
|---|---|---|---|---|
| app | 1610 | 585 | 0.363 | 0.139 |
| ussd | 1602 | 563 | 0.351 | 0.144 |
| hotline | 1638 | 553 | 0.338 | 0.137 |

## q3_score_distribution.sql

6 rows, 38,800 bytes processed (แสดง 10 แถวแรก)

| score_range | reports | share |
|---|---|---|
| 0 (no url) | 3149 | 0.649 |
| 0.00-0.25 | 372 | 0.077 |
| 0.25-0.50 | 912 | 0.188 |
| 0.50-0.75 | 324 | 0.067 |
| 0.75-1.00 | 88 | 0.018 |
| 1.00-1.25 | 5 | 0.001 |

## q4_queue_over_time.sql

30 rows, 77,600 bytes processed (แสดง 10 แถวแรก)

| day | reports | high | high_share | reports_7d_avg |
|---|---|---|---|---|
| 2026-11-08 | 174 | 19 | 0.109 | 174.0 |
| 2026-11-09 | 156 | 16 | 0.103 | 165.0 |
| 2026-11-10 | 173 | 14 | 0.081 | 167.7 |
| 2026-11-11 | 150 | 14 | 0.093 | 163.3 |
| 2026-11-12 | 156 | 14 | 0.09 | 161.8 |
| 2026-11-13 | 134 | 13 | 0.097 | 157.2 |
| 2026-11-14 | 182 | 13 | 0.071 | 160.7 |
| 2026-11-15 | 153 | 15 | 0.098 | 157.7 |
| 2026-11-16 | 135 | 9 | 0.067 | 154.7 |
| 2026-11-17 | 165 | 18 | 0.109 | 153.6 |

## q5_rank_methods_precision_at_n.sql

4 rows, 244,453 bytes processed (แสดง 10 แถวแรก)

| n | scam_by_report_count | scam_by_priority_score |
|---|---|---|
| 20 | 20 | 20 |
| 100 | 100 | 100 |
| 500 | 476 | 500 |
| 1000 | 864 | 1000 |
