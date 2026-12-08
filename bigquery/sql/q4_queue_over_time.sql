-- Q4: รายงานต่อวัน, สัดส่วนที่คะแนนสูง (>= 0.5) และค่าเฉลี่ยเคลื่อนที่ 7 วัน
WITH daily AS (
  SELECT
    DATE(reported_at) AS day,
    COUNT(*) AS reports,
    COUNTIF(priority_score >= 0.5) AS high
  FROM `scam-triage-bq.scam_triage.triage`
  GROUP BY day
)
SELECT
  day,
  reports,
  high,
  ROUND(SAFE_DIVIDE(high, reports), 3) AS high_share,
  ROUND(AVG(reports) OVER (ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 1) AS reports_7d_avg
FROM daily
ORDER BY day;