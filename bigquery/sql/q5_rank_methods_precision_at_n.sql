-- Q5: ใน top N มี scam กี่อัน (synthetic_label ใช้ตรวจเท่านั้น, ผลบนข้อมูลสังเคราะห์)
-- เทียบเรียงด้วย report_count อย่างเดียว กับ priority_score (review_rank)
WITH ranked AS (
  SELECT
    r.synthetic_label = 'scam' AS is_scam,
    ROW_NUMBER() OVER (ORDER BY t.report_count DESC, t.reported_at) AS rank_by_count,
    t.review_rank AS rank_by_priority
  FROM `scam-triage-bq.scam_triage.triage` AS t
  JOIN `scam-triage-bq.scam_triage.reports` AS r USING (report_id)
)
SELECT
  n,
  COUNTIF(rank_by_count <= n AND is_scam) AS scam_by_report_count,
  COUNTIF(rank_by_priority <= n AND is_scam) AS scam_by_priority_score
FROM ranked
CROSS JOIN UNNEST([20, 100, 500, 1000]) AS n
GROUP BY n
ORDER BY n;