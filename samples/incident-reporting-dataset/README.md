# Sample: national cyber-incident reporting pages

A small sourced dataset: where a business in each of 12 countries reports a cyber incident
to its national cyber security agency.

**File:** `national-incident-reporting-pages.csv`, 12 rows, 7 columns.

| Column | Meaning |
|---|---|
| `country` | Country the agency serves |
| `organisation` | Agency or national CSIRT name |
| `reporting_page_url` | Official page where incidents are reported (the source for the row) |
| `page_title_at_check` | The page's HTML `<title>` when checked, as proof the right page was used |
| `http_status` | HTTP status when checked |
| `language` | Language of the page |
| `checked_utc` | Date the row was checked |

## How to check it

Every row can be re-checked mechanically:

```bash
python3 verify.py national-incident-reporting-pages.csv
```

The script loads each URL and confirms it returns HTTP 200 with the recorded title.
Result on 2026-12-14: **12/12 rows verified.** Government sites change, so titles can drift
over time; a failing row shows what the title is now.

## Left out, and why

A row went in only if its official page loaded and could be checked automatically. These
were tried and left out rather than guessed:

| Country | Reason |
|---|---|
| Nigeria (ngCERT) | Site returned a bot-protection page (HTTP 403) to automated checks |
| Australia (ASD's ACSC) | No response from cyber.gov.au within 25 seconds from the checking network |
| India (CERT-In) | No response from cert-in.org.in within 25 seconds from the checking network |

These could be added after a manual check in a browser.

## Method

1. Listed candidate national agencies from public knowledge.
2. Fetched each agency's site and found its incident-reporting link.
3. Fetched the reporting page itself and recorded its status and title.
4. Kept only rows that passed step 3.
