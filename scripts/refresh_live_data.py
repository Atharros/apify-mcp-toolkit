#!/usr/bin/env python3
"""
Standalone weekly benchmark refresher executed by GitHub Actions (zero secrets needed).
Refreshes the live Tech & AI Hiring Snapshot (Greenhouse, Ashby, Lever public JSON APIs),
updates benchmarks/ats-hiring-snapshot.csv, benchmarks/ATS-HIRING-BENCHMARK.md,
and refreshes the ATS table & date inside docs/index.html + docs/sitemap.xml.
"""

from __future__ import annotations

import csv
import datetime as dt
import html
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / "benchmarks"
DOCS = ROOT / "docs"
UA = "ApifyMCPToolkitRefresher/1.0 (+https://atharros.github.io/apify-mcp-toolkit/)"
REMOTE_RE = re.compile(r"\b(remote|work from home|wfh|distributed|anywhere)\b", re.I)

COMPANIES = [
    ("ashby", "openai"),
    ("ashby", "linear"),
    ("ashby", "ramp"),
    ("ashby", "elevenlabs"),
    ("ashby", "perplexity"),
    ("greenhouse", "stripe"),
    ("greenhouse", "anthropic"),
    ("greenhouse", "vercel"),
    ("greenhouse", "figma"),
    ("greenhouse", "cloudflare"),
    ("greenhouse", "datadog"),
    ("greenhouse", "coinbase"),
    ("lever", "palantir"),
]


def fetch_json(url: str) -> object | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception:
        return None


def scan_company(ats: str, slug: str) -> dict | None:
    if ats == "greenhouse":
        data = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs")
        jobs = (data or {}).get("jobs") if isinstance(data, dict) else []
        norm = [
            (str(j.get("title") or ""), str((j.get("location") or {}).get("name") or ""), False, False)
            for j in (jobs or [])
        ]
    elif ats == "ashby":
        data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true")
        jobs = (data or {}).get("jobs") if isinstance(data, dict) else []
        norm = [
            (str(j.get("title") or ""), str(j.get("location") or ""), bool(j.get("isRemote")), bool(j.get("compensation")))
            for j in (jobs or [])
        ]
    else:
        data = fetch_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
        jobs = data if isinstance(data, list) else []
        norm = [
            (
                str(j.get("text") or ""),
                str((j.get("categories") or {}).get("location") or ""),
                str(j.get("workplaceType") or "").lower() == "remote",
                bool(j.get("salaryRange")),
            )
            for j in jobs
        ]

    if not norm:
        return None
    total = len(norm)
    remote = sum(1 for t, loc, exp_r, _ in norm if exp_r or REMOTE_RE.search(f"{t} {loc}"))
    ai_roles = sum(1 for t, _, _, _ in norm if any(k in t.lower() for k in ("ai", "ml", "machine learning", "llm", "research")))
    comp = sum(1 for _, _, _, has_c in norm if has_c)
    return {
        "company": slug,
        "ats": ats,
        "openRoles": total,
        "remoteRoles": remote,
        "remotePct": round(100 * remote / total, 1),
        "aiMlRoles": ai_roles,
        "withPublishedSalary": comp,
    }


def main() -> None:
    today = dt.date.today().isoformat()
    rows = [r for ats, slug in COMPANIES if (r := scan_company(ats, slug))]
    if not rows:
        raise SystemExit("No ATS data fetched; aborting update.")
    rows.sort(key=lambda r: -r["openRoles"])

    with (BENCH / "ats-hiring-snapshot.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["company", "ats", "openRoles", "remoteRoles", "remotePct", "aiMlRoles", "withPublishedSalary"])
        w.writeheader()
        w.writerows(rows)

    total_roles = sum(r["openRoles"] for r in rows)
    total_remote = sum(r["remoteRoles"] for r in rows)
    md = [
        "# Live Tech & AI Hiring Snapshot (Greenhouse, Ashby & Lever)",
        "",
        f"> **Auto-Refreshed Live Snapshot ({today})** via official ATS public JSON APIs using [`ats-company-jobs-mcp`](https://apify.com/3DPrintHelmstedt/ats-company-jobs-mcp).",
        "",
        f"- **Companies tracked:** {len(rows)} | **Total live open roles:** **{total_roles:,}** | **Remote roles:** **{total_remote:,} ({round(100 * total_remote / max(1, total_roles), 1)}%)**",
        "",
        "| Company | ATS | Open Roles | Remote Roles | Remote % | AI/ML Roles | Published Salary |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: |",
        *[
            f"| `{r['company']}` | {r['ats']} | **{r['openRoles']}** | {r['remoteRoles']} | {r['remotePct']}% | {r['aiMlRoles']} | {r['withPublishedSalary']} |"
            for r in rows
        ],
        "",
        "- **Run on Apify (`$0.002/job`):** https://apify.com/3DPrintHelmstedt/ats-company-jobs-mcp",
        "- **Raw CSV:** [ats-hiring-snapshot.csv](./ats-hiring-snapshot.csv)",
        "",
    ]
    (BENCH / "ATS-HIRING-BENCHMARK.md").write_text("\n".join(md), encoding="utf-8")

    # Update live table & timestamps in docs/index.html and docs/sitemap.xml
    index_path = DOCS / "index.html"
    if index_path.is_file():
        page = index_path.read_text(encoding="utf-8")
        ats_tbody = "".join(
            f"<tr><td><strong>{html.escape(r['company'])}</strong></td><td><code>{html.escape(r['ats'])}</code></td>"
            f"<td>{r['openRoles']}</td><td>{r['remoteRoles']} ({r['remotePct']}%)</td>"
            f"<td>{r['aiMlRoles']}</td><td>{r['withPublishedSalary']}</td></tr>"
            for r in rows
        )
        page = re.sub(
            r'(<section id="ats-benchmark">.*?<tbody>)(.*?)(</tbody>)',
            rf"\g<1>{ats_tbody}\g<3>",
            page,
            count=1,
            flags=re.S,
        )
        page = re.sub(r"Updated <strong>\d{4}-\d{2}-\d{2}</strong>", f"Updated <strong>{today}</strong>", page)
        page = re.sub(r"<strong>[\d,]+</strong> Live ATS Roles Indexed", f"<strong>{total_roles:,}</strong> Live ATS Roles Indexed", page)
        index_path.write_text(page, encoding="utf-8")

    sitemap_path = DOCS / "sitemap.xml"
    if sitemap_path.is_file():
        sm = sitemap_path.read_text(encoding="utf-8")
        sm = re.sub(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", f"<lastmod>{today}</lastmod>", sm)
        sitemap_path.write_text(sm, encoding="utf-8")

    print(f"Refreshed {len(rows)} ATS boards ({total_roles} live roles) on {today}")


if __name__ == "__main__":
    main()
