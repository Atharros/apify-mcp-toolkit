"""Minimal Python quickstart for calling any of the 5 hosted Apify MCP Toolkit Actors."""

import json
import os
import urllib.request

TOKEN = os.environ["APIFY_TOKEN"]


def run_actor(actor_id: str, payload: dict) -> list[dict]:
    url = f"https://api.apify.com/v2/acts/{actor_id}/run-sync-get-dataset-items?token={TOKEN}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    audit = run_actor("3DPrintHelmstedt~ai-readiness-geo-auditor", {"domains": ["https://apify.com"]})
    print("AI-Readiness Score:", audit[0]["scores"])

    jobs = run_actor("3DPrintHelmstedt~ats-company-jobs-mcp", {"companies": ["ashby:linear"], "maxJobsPerCompany": 3})
    print("Sample Linear Jobs:", [j["title"] for j in jobs])
