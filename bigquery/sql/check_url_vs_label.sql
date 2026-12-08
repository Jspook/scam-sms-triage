SELECT
  COUNTIF(url IS NOT NULL) AS with_url,
  COUNTIF(synthetic_label = 'scam') AS scam,
  COUNTIF(url IS NOT NULL AND synthetic_label = 'scam') AS both
FROM `scam-triage-bq.scam_triage.reports`;