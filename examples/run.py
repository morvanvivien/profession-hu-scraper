"""Minimal example: run the profession-hu-scraper Actor (profession.hu, Hungary) and print five job postings.

Usage: APIFY_TOKEN=... python run.py   (pip install apify-client)
"""
import os
import sys

from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    sys.exit("Set the APIFY_TOKEN environment variable first.")

# Job titles can hold characters the Windows console code page cannot print: write UTF-8.
sys.stdout.reconfigure(encoding="utf-8")

client = ApifyClient(token)

# maxItems is kept at 5 so this test stays quick and cheap: raise it for a real export.
run_input = {
    "category": "it_development",
    "sortBy": "salary",
    "maxItems": 5,
    "includeDescriptions": True
}

# 1024 MB is enough for this Actor and keeps the start fee low (one start event per GB).
run = client.actor("bibian/profession-hu-scraper").call(run_input=run_input, memory_mbytes=1024)
if run is None:
    sys.exit("The run did not start.")

count = 0
for job in client.dataset(run.default_dataset_id).iterate_items(clean=True):
    count += 1
    low, high = job.get("salaryMin"), job.get("salaryMax")
    if low or high:
        span = f"{low}-{high}" if high and high != low else f"{low or high}"
        pay = f"{span} {job.get('salaryCurrency')}/{job.get('salaryPeriod')} {job.get('salaryType') or ''}".strip()
    else:
        pay = "salary not stated"
    place = job.get("city") or job.get("region") or job.get("locationLabel") or "no place"
    print(f"{job['title']} | {job.get('companyName') or 'confidential'} | {place} | {job.get('remote')} | {pay}")
print(f"{count} job postings")
