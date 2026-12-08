-- Q3: จำนวนรายงานในแต่ละช่วงคะแนน (ช่วงละ 0.25) แยกกลุ่มที่ได้ 0 เพราะไม่มีลิงก์
SELECT
  IF(priority_score = 0, '0 (no url)',
     FORMAT('%.2f-%.2f', FLOOR(priority_score * 4) / 4, FLOOR(priority_score * 4) / 4 + 0.25)
  ) AS score_range,
  COUNT(*) AS reports,
  ROUND(COUNT(*) / SUM(COUNT(*)) OVER (), 3) AS share
FROM `scam-triage-bq.scam_triage.triage`
GROUP BY score_range
ORDER BY MIN(priority_score);