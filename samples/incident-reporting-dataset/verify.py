"""Re-check every row: the URL must load (HTTP 200) and its <title> must match the recorded one.

Usage: python3 verify.py national-incident-reporting-pages.csv
Standard library only.
"""
import csv, html, re, sys, urllib.request

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (dataset verification)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode("utf-8", "ignore")
        m = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
        return r.status, html.unescape(m.group(1)).strip() if m else ""

ok = 0
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
for row in rows:
    try:
        try:
            status, title = fetch(row["reporting_page_url"])
        except OSError:  # one retry for transient network resets
            status, title = fetch(row["reporting_page_url"])
        good = status == 200 and title == row["page_title_at_check"]
        note = "" if good else f"title now: {title!r}"
    except Exception as e:
        good, status, note = False, "-", str(e)
    ok += good
    print(f"{'PASS' if good else 'FAIL'}  {row['country']:<15} {status}  {note}")
print(f"\n{ok}/{len(rows)} rows verified")
sys.exit(0 if ok == len(rows) else 1)
