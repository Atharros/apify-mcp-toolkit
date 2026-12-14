# Apify MCP & n8n Automation Toolkit (Zero-Browser, Pay-per-Event)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![MCP Ready](https://img.shields.io/badge/MCP-Ready-blue.svg)](#1-connect-all-5-actors-via-mcp-claude--cursor--vs-code)
[![n8n Workflows](https://img.shields.io/badge/n8n-Templates%20Included-orange.svg)](#2-ready-to-import-n8n-workflows)

Ready-to-use **MCP configurations**, **n8n workflow templates**, **Python/cURL examples**, and live benchmark datasets for **7 ultra-fast, zero-browser, PII-conscious Apify Actors** built for AI agents, compliance/KYB teams, GovCon/procurement, growth/revops, and indie SaaS builders.

## Live Hosted Actors on Apify Store

All 7 actors run on pure HTTP/JSON/DNS at **256 MB RAM** (no headless browsers, no residential proxy markups) with transparent **Pay-per-Event** pricing:

| Actor | What it does | Pricing | Apify Store |
| :--- | :--- | :--- | :--- |
| **Global KYB & Entity Due-Diligence Engine** | Correlates **5 official registries** in 1 call: **GLEIF LEI** (+ parent hierarchy), **EU VIES VAT**, **SEC EDGAR filings**, **US OFAC SDN sanctions**, and **RDAP domain age/DNS** → `0–100` KYB Trust Score & risk tier. | `$0.03` / entity | [Open on Apify](https://apify.com/3DPrintHelmstedt/global-kyb-due-diligence-mcp) |
| **EU, UK & US Public Tenders Intelligence** | Unifies **TED Europa v3 (EU)**, **UK Contracts Finder (OCDS)** & **USAspending.gov v2 (US)** into one schema with deadline countdown & `0–100` Bid-Fit scoring. | `$0.006` / notice | [Open on Apify](https://apify.com/3DPrintHelmstedt/eu-uk-us-public-tenders-mcp) |
| **AI-Readiness & GEO Auditor** | Audits `robots.txt` AI crawlers (`GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`), `/llms.txt`, Schema.org JSON-LD, security headers & SPF/DMARC (0–100 score + fixes). | `$0.005` / domain | [Open on Apify](https://apify.com/3DPrintHelmstedt/ai-readiness-geo-auditor) |
| **DACH Company & Impressum Enrichment** | Extracts DE/AT/CH Impressum legal entity, HRB/HRA/FN/UID, VAT ID + **live EU VIES verification**, tech stack & DNS. GDPR-conscious (natural persons filtered by default). | `$0.006` / company | [Open on Apify](https://apify.com/3DPrintHelmstedt/dach-company-enrichment) |
| **SaaS & Plugin Opportunity Radar** | Queries official WordPress.org, Hacker News Algolia & GitHub APIs to score high-install / low-rated / stale software incumbents (0–100 score + signals). 100% PII-free. | `$0.004` / item | [Open on Apify](https://apify.com/3DPrintHelmstedt/saas-opportunity-radar) |
| **EU Deals Monitor (Pepper Network)** | Extracts structured deals (title, community ° temperature, numeric price, currency, merchant, clean URL) from MyDealz DE, Preisjaeger AT, Dealabs FR, HotUKDeals UK, Chollometro ES, Pepper PL & NL. | `$0.002` / deal | [Open on Apify](https://apify.com/3DPrintHelmstedt/eu-pepper-deals-monitor) |
| **ATS Company Jobs Scraper** | Multi-ATS extractor using official **Greenhouse, Lever & Ashby** public JSON APIs with ATS auto-detection, remote status, departments & compensation. | `$0.002` / job | [Open on Apify](https://apify.com/3DPrintHelmstedt/ats-company-jobs-mcp) |

---

## Live Benchmark Datasets Included

1. **[State of AI Search Readiness & `llms.txt` Adoption — Top 40 SaaS & AI Websites](./benchmarks/AI-READINESS-BENCHMARK.md)**
   - Raw data: [CSV](./benchmarks/ai-readiness-top40.csv) | [JSON](./benchmarks/ai-readiness-top40.json)
   - Highlights: **85%** of Top-40 AI/SaaS websites have adopted `/llms.txt`, **80%** ship structured Schema.org JSON-LD, and **100%** enforce DMARC.
2. **[Live Tech & AI Hiring Snapshot — Top Tech Companies on Greenhouse, Ashby & Lever](./benchmarks/ATS-HIRING-BENCHMARK.md)**
   - Raw data: [CSV](./benchmarks/ats-hiring-snapshot.csv) — live open roles, remote ratio, AI/ML hiring velocity & salary transparency.
3. **[Global KYB 5-Source Verification Showcase — Major EU & US Corporations](./benchmarks/GLOBAL-KYB-SHOWCASE.md)**
   - Raw data: [JSON Dossiers](./benchmarks/global-kyb-showcase.json) — live GLEIF LEI + EU VIES + SEC EDGAR + US OFAC SDN + RDAP verification.

---

## 1. Connect All 5 Actors via MCP (Claude / Cursor / VS Code)

Copy [`mcp/apify-mcp-toolkit.mcp.json`](./mcp/apify-mcp-toolkit.mcp.json) into your MCP client config:

```json
{
  "mcpServers": {
    "apify-toolkit": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "3DPrintHelmstedt/ai-readiness-geo-auditor,3DPrintHelmstedt/dach-company-enrichment,3DPrintHelmstedt/saas-opportunity-radar,3DPrintHelmstedt/eu-pepper-deals-monitor,3DPrintHelmstedt/ats-company-jobs-mcp"
      ],
      "env": {
        "APIFY_TOKEN": "<YOUR_APIFY_TOKEN>"
      }
    }
  }
}
```

Example prompts once connected:
- *"Audit `stripe.com` and `linear.app` for AI search readiness and `llms.txt`, and list the top 3 fixes."*
- *"Enrich `heise.de` from its German Impressum and verify its EU VAT ID via VIES."*
- *"Find high-install, low-rated WordPress plugins and Hacker News pain points in the `invoice` niche."*
- *"Pull all Remote Engineering jobs at `ashby:linear` and `greenhouse:stripe`."*
- *"Show the hottest MyDealz deals above 150° under €50."*

---

## 2. Ready-to-Import n8n Workflows

Import any JSON file from [`n8n/`](./n8n/) directly into **n8n** (`Workflows → Import from File`) and add your `APIFY_TOKEN` header:

1. **[`global-kyb-onboarding-check.json`](./n8n/global-kyb-onboarding-check.json)** — Webhook-triggered Global KYB & Sanctions pre-screening (GLEIF LEI + EU VIES + SEC + OFAC + RDAP) routing non-`LOW` risk entities to manual review.
2. **[`public-tenders-daily-alert.json`](./n8n/public-tenders-daily-alert.json)** — Daily EU TED + UK Contracts Finder + USAspending procurement monitor filtering for high Bid-Fit (`>= 70`) tenders.
3. **[`ai-readiness-audit-slack.json`](./n8n/ai-readiness-audit-slack.json)** — Weekly AI-Search & `llms.txt` health check for your domains (or client sites) with automatic alert when score drops below 80.
3. **[`dach-lead-enrichment-vies.json`](./n8n/dach-lead-enrichment-vies.json)** — Webhook-triggered DACH company enrichment from Impressum + live EU VIES VAT check (GDPR-safe default, zero personal emails).
4. **[`ats-hiring-signals-monitor.json`](./n8n/ats-hiring-signals-monitor.json)** — Scheduled B2B hiring-intent monitor watching target accounts across Greenhouse, Lever & Ashby.
5. **[`eu-deals-price-alert.json`](./n8n/eu-deals-price-alert.json)** — Scheduled MyDealz / HotUKDeals / Dealabs keyword & temperature filter for Telegram/Discord/Slack deal alerts.

---

## 3. Quick Python & cURL Usage

See [`examples/quickstart.py`](./examples/quickstart.py) for a single-file Python client calling any of the 5 hosted actors via Apify's synchronous dataset endpoint (`run-sync-get-dataset-items`):

```bash
curl -X POST "https://api.apify.com/v2/acts/3DPrintHelmstedt~ai-readiness-geo-auditor/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domains": ["https://apify.com"], "checkDns": true}'
```

## License

MIT — templates, configs, and benchmark datasets in this repository are free to use and adapt.
