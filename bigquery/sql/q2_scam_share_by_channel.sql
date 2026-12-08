-- Q2: สัดส่วน scam ต่อช่องทาง (synthetic_label ใช้ตรวจเท่านั้น ไม่ได้ใช้ตัดสิน)
-- และคะแนนเฉลี่ยที่ระบบให้แต่ละช่องทาง
SELECT
  r.channel,
  COUNT(*) AS reports,
  COUNTIF(r.synthetic_label = 'scam') AS scam,
  ROUND(SAFE_DIVIDE(COUNTIF(r.synthetic_label = 'scam'), COUNT(*)), 3) AS scam_share,
  ROUND(AVG(t.priority_score), 3) AS avg_priority
FROM `scam-triage-bq.scam_triage.reports` AS r
JOIN `scam-triage-bq.scam_triage.triage` AS t USING (report_id)
GROUP BY r.channel
ORDER BY scam_share DESC;