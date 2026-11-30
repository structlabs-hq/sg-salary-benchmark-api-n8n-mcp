# SG Salary Benchmark API — n8n Workflow & MCP Server

Singapore's public MyCareersFuture feed turned into compensation intelligence for AI agents, n8n automations and recruiting-analytics pipelines. One row per qualified posting with annualised employer-stated salary bands, band width, SSOC occupation benchmarks, a within-run salary percentile and live application competition.

- **Apify Actor:** [SG Salary Benchmark API](https://apify.com/structlabs/sg-salary-benchmark-api)
- **MCP server:** `https://mcp.apify.com/?actors=structlabs/sg-salary-benchmark-api`
- **n8n workflow:** [`n8n/sg-salary-benchmark-api-workflow.json`](n8n/sg-salary-benchmark-api-workflow.json)
- **Category:** Job market intelligence
- **Pricing (Gold):** $12.00 per 1,000 qualified rows + $0.05 per 1,000 starts. [Full pricing](https://apify.com/structlabs/sg-salary-benchmark-api)

## What it returns

39 fields per qualified posting: `job_id`, `title`, `company`, `company_uen`, `country`, `location`, `category`, `occupation_code`, `benchmark_group`, `seniority`, `min_years_experience`, `employment_type`, `work_arrangement`, `salary_min`, `salary_max`, `salary_currency`, `salary_period`, `salary_min_annual`, `salary_max_annual`, `salary_mid_annual`, `salary_band_width_pct`, `salary_source`, `skills`, `vacancies`, `applications`, `views`, `competition_level`, `posted_at`, `expiry_date`, `posting_age_days`, `company_open_roles`, `benchmark_group_open_roles`, `benchmark_group_median_annual`, `salary_percentile`, `qualified`, `qualification_reasons`, `url`, `scraped_at` and `dedupe_key`.

Salary is employer-stated only. Unqualified rows are free.

## Quick start with n8n

1. Download [`n8n/sg-salary-benchmark-api-workflow.json`](n8n/sg-salary-benchmark-api-workflow.json).
2. In n8n: **Workflows → Import from File**.
3. Add `APIFY_TOKEN` to the n8n environment (Settings → Environment Variables).
4. Set your searches and schedule, then run once.
5. The HTTP Request node calls `run-sync-get-dataset-items` and returns the salary rows.

## Quick start with Python

```bash
export APIFY_TOKEN=<your-token>
python examples/quickstart.py
```

## Quick start with Node.js

```bash
export APIFY_TOKEN=<your-token>
node examples/quickstart.mjs
```

## Input

```json
{
  "searches": [
    "software engineer"
  ],
  "pageStart": 0,
  "pageEnd": 1,
  "maxItems": 40
}
```

`searches` is one keyword per entry. Optional filters: `categories`, `employmentTypes`, `onlyWithSalary`, `computeBenchmarks`, `onlyNewJobs`, `pageStart`, `pageEnd`, `maxItems`, `requestDelayMs`, `maxRetries`, `requestTimeoutSecs`.

## Sample output

Two real sanitized rows from the published prefill.

```json
[
  {
    "job_id": "5937cf374c5ef3c74e9015d1a6b0f5e0",
    "title": "Lead Software Engineer",
    "company": "EOS INNOVATION SINGAPORE PTE. LTD.",
    "company_uen": "202414852H",
    "country": "SG",
    "location": "D22 Jurong, Jurong Island, Tuas",
    "category": "Engineering",
    "occupation_code": "13304",
    "benchmark_group": "1",
    "seniority": "manager",
    "min_years_experience": 10,
    "employment_type": "Full Time",
    "work_arrangement": "unspecified",
    "salary_min": 9500.0,
    "salary_max": 12500.0,
    "salary_currency": "SGD",
    "salary_period": "monthly",
    "salary_min_annual": 114000.0,
    "salary_max_annual": 150000.0,
    "salary_mid_annual": 132000.0,
    "salary_band_width_pct": 2.3,
    "salary_source": "employer_stated",
    "skills": [
      "Computer Engineering",
      "leading technical teams",
      "Aerospace",
      "Software Engineering",
      "Software Architecture",
      "Linux Platforms",
      "Mentoring for Developers",
      "Project Planning",
      "Technical Development",
      "Coding Standards"
    ],
    "vacancies": 1,
    "applications": 12,
    "views": 122,
    "competition_level": "medium",
    "posted_at": "2026-11-17",
    "expiry_date": "2026-12-17",
    "posting_age_days": 13,
    "company_open_roles": 1,
    "benchmark_group_open_roles": 12,
    "benchmark_group_median_annual": 99000.0,
    "salary_percentile": 91.7,
    "qualified": true,
    "qualification_reasons": [
      "salary:employer_stated",
      "filters:passed"
    ],
    "url": "https://www.mycareersfuture.gov.sg/job/engineering/lead-software-engineer-eos-innovation-singapore-5937cf374c5ef3c74e9015d1a6b0f5e0",
    "scraped_at": "2026-11-30T11:02:57.596728+00:00",
    "dedupe_key": "5c270ca8ebe3b735"
  },
  {
    "job_id": "0be12f51dbe42ca1f14d3d47152195e0",
    "title": "Senior Software Engineer",
    "company": "CODEX SOLUTIONS PTE. LTD.",
    "company_uen": "202513114E",
    "country": "SG",
    "location": "D05 Pasir Panjang, Hong Leong Garden, Clementi New Town",
    "category": "Engineering",
    "occupation_code": "21522",
    "benchmark_group": "21522",
    "seniority": "senior",
    "min_years_experience": 4,
    "employment_type": "Permanent",
    "work_arrangement": "unspecified",
    "salary_min": 6000.0,
    "salary_max": 7500.0,
    "salary_currency": "SGD",
    "salary_period": "monthly",
    "salary_min_annual": 72000.0,
    "salary_max_annual": 90000.0,
    "salary_mid_annual": 81000.0,
    "salary_band_width_pct": 1.9,
    "salary_source": "employer_stated",
    "skills": [
      "Writing Technical Specifications",
      "Code Review",
      "Collaborate With Engineers",
      "RESTful API",
      "guiding team members",
      "Experimentation",
      "Software Architecture",
      "C Language",
      "Microsoft SQL Server",
      "Container Orchestration"
    ],
    "vacancies": 2,
    "applications": 2,
    "views": 85,
    "competition_level": "low",
    "posted_at": "2026-11-24",
    "expiry_date": "2026-12-24",
    "posting_age_days": 6,
    "company_open_roles": 4,
    "benchmark_group_open_roles": 42,
    "benchmark_group_median_annual": 102000.0,
    "salary_percentile": 28.6,
    "qualified": true,
    "qualification_reasons": [
      "salary:employer_stated",
      "filters:passed"
    ],
    "url": "https://www.mycareersfuture.gov.sg/job/engineering/senior-software-engineer-codex-solutions-0be12f51dbe42ca1f14d3d47152195e0",
    "scraped_at": "2026-11-30T11:02:57.596728+00:00",
    "dedupe_key": "0e31cbc4bc0fbc86"
  }
]
```

## Benchmark disclaimer

`benchmark_group_median_annual` and `salary_percentile` are within-run statistics over the rows fetched in that run, grouped by SSOC code with a 5→3→1 digit fallback at 10+ rows. They are not national statistics and not a salary recommendation. A group with fewer than 10 priced rows gets `null`, never a guess.

## Pricing

| Event | Price | Charged when |
|---|---:|---|
| `apify-actor-start` | $0.05 / 1,000 runs | One per run |
| `salary-benchmarked` | **$15.00 / 1,000 rows** | Salary bounds, open status, benchmark group and filters pass |
| `salary-benchmarked` Gold | $12.00 / 1,000 rows | 20% Store discount |

No charge for missing salary, hidden salary, closed postings, unqualified rows or duplicates.

## MCP configuration

Copy [`mcp.json`](mcp.json) into your MCP client:

```json
{
  "mcpServers": {
    "apify-sg-salary-benchmark-api": {
      "url": "https://mcp.apify.com/?actors=structlabs/sg-salary-benchmark-api"
    }
  }
}
```

## Limits and honest notes

- Salary is employer-stated only; the Actor never imputes or benchmarks against other companies' named postings.
- The percentile is a within-run rank, labelled as such.
- No street address, postal code, contact name, email or phone is emitted.
- Respect MyCareersFuture's terms and Singapore employment-data rules.

## License

MIT
