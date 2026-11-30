"""Run SG Salary Benchmark API on Apify and print the first rows."""
import json
import os
import urllib.request

TOKEN = os.environ.get("APIFY_TOKEN")
if not TOKEN:
    raise SystemExit("Set APIFY_TOKEN first")

payload = {
  "searches": [
    "software engineer"
  ],
  "pageStart": 0,
  "pageEnd": 1,
  "maxItems": 40
}

req = urllib.request.Request(
    "https://api.apify.com/v2/acts/structlabs~sg-salary-benchmark-api/run-sync-get-dataset-items",
    data=json.dumps(payload).encode(),
    headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=600) as response:
    items = json.load(response)

for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False)[:500])
print(f"{len(items)} items")
