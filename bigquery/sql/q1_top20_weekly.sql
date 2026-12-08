-- Q1: top 20 รายงานที่ควรตรวจก่อน ในแต่ละสัปดาห์ (สัปดาห์เริ่มวันจันทร์)
SELECT
  DATE_TRUNC(DATE(reported_at), WEEK(MONDAY)) AS week,
  report_id,
  hostname,
  report_count,
  ROUND(priority_score, 3) AS priority_score
FROM `scam-triage-bq.scam_triage.triage`
WHERE reported_at IS NOT NULL
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY DATE_TRUNC(DATE(reported_at), WEEK(MONDAY))
  ORDER BY priority_score DESC, report_count DESC, reported_at
) <= 20
ORDER BY week, priority_score DESC;