from google.cloud import bigquery

client = bigquery.Client(project="scam-triage-bq")
rows = client.query("SELECT 1 AS ok").result()
for row in rows:
    print("ok =", row.ok)