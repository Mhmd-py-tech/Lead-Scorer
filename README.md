# Lead Scoring & Enrichment System

Automatically validates, scores, and prioritizes sales leads using data quality checks and API verification.

## Problem It Solves
Sales teams waste 10-15 hours per week manually researching and qualifying leads. This tool does it instantly.

## What It Does
- Validates email formats
- Identifies business vs personal emails (Gmail, Yahoo, etc.)
- Verifies companies are real using Logo.dev API
- Scores leads based on data quality
- Outputs prioritized list (best leads first)

## Scoring System

| Criteria | Points |
|----------|--------|
| Valid email format | +10 |
| Business email (not Gmail/Yahoo) | +10 |
| Name provided | +5 |
| Company name provided | +5 |
| Verified company logo (API) | +20 |

**Maximum score: 50 points**

## Results Example

| Name | Email | Company | Score | Quality |
|------|-------|---------|-------|---------|
| John Doe | john@techstartup.com | TechStartup Inc | 50 | 🔥 Hot Lead |
| Jane Smith | invalid-email | MissingData Co | 10 | ⚠️ Poor Quality |
| Bad Entry | notanemail | | 5 | ❌ Junk Data |

Leads scoring 40+ are verified, high-priority prospects worth immediate follow-up.

## How To Use
1. Add your leads to `leads.csv` (format: name, email, company)
2. Run `python lead_scorer.py`
3. Get scored and sorted leads in `scored_leads.csv`

## Time Saved
**Manual qualifying:** 2-3 hours per 100 leads  
**With this tool:** 30 seconds

## Business Value
For a sales team making $50/hour, this saves $100-150 per 100 leads processed.

At scale: **$2,000-5,000/month in time savings** for active sales teams.

## Technical Stack
- Python 3
- CSV processing
- Logo.dev API for company verification
- Email validation and domain analysis

## What I Learned
- API integration and authentication
- Data enrichment from external sources
- Rate limiting and error handling
- Building tools that solve real business problems
- Scoring algorithms for lead qualification
