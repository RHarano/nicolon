"""Search Console report for nicosand.com.

Usage:
    python gsc_report.py [--site sc-domain:nicosand.com] [--days 90] [--rows 50]

Shows: top queries, top pages, and a corporate-intent query slice
(社内 / 企業 / 法人 / 福利厚生 / 周年 / 研修 / 施設 ...), so we can see what
business keywords already bring impressions and where the clicks leak.
"""
import argparse
import datetime as dt
from _auth import get_credentials
from googleapiclient.discovery import build

CORP_TERMS = ["社内", "企業", "法人", "福利厚生", "周年", "記念", "研修", "懇親",
              "チームビルディング", "施設", "老人", "介護", "福祉", "出張", "イベント 企画"]


def query(sc, site, start, end, dimensions, row_limit=50, dim_filters=None):
    body = {
        "startDate": start,
        "endDate": end,
        "dimensions": dimensions,
        "rowLimit": row_limit,
    }
    if dim_filters:
        body["dimensionFilterGroups"] = dim_filters
    return sc.searchanalytics().query(siteUrl=site, body=body).execute().get("rows", [])


def show(title, rows, keylabel):
    print(f"\n=== {title} ===")
    if not rows:
        print("  (no data)")
        return
    print(f"  {'clicks':>7} {'impr':>8} {'ctr':>6} {'pos':>6}  {keylabel}")
    for r in rows:
        k = " / ".join(r.get("keys", []))
        print(f"  {r['clicks']:>7.0f} {r['impressions']:>8.0f} "
              f"{r['ctr']*100:>5.1f}% {r['position']:>6.1f}  {k}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="sc-domain:nicosand.com",
                    help="e.g. sc-domain:nicosand.com or https://nicosand.com/")
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--rows", type=int, default=50)
    args = ap.parse_args()

    creds, how = get_credentials()
    print(f"[auth] {how}  [site] {args.site}  [window] last {args.days}d")
    sc = build("searchconsole", "v1", credentials=creds, cache_discovery=False)

    end = dt.date.today()
    start = end - dt.timedelta(days=args.days)
    s, e = start.isoformat(), end.isoformat()

    all_q = query(sc, args.site, s, e, ["query"], 2000)
    show("Top queries", all_q[:args.rows], "query")
    show("Top pages", query(sc, args.site, s, e, ["page"], args.rows), "page")

    # Search Console API only supports groupType "and", so OR across terms is done client-side.
    corp = [r for r in all_q
            if any(t in (r.get("keys", [""])[0]) for t in CORP_TERMS)]
    corp.sort(key=lambda r: r["impressions"], reverse=True)
    show("Corporate-intent queries (by impressions)", corp[:args.rows], "query")


if __name__ == "__main__":
    main()
