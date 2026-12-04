"""GA4 Data API report for nicolon (property G-7KTL7G6EMJ).

Usage:
    python ga4_report.py --property <NUMERIC_PROPERTY_ID> [--days 90]

Shows: traffic by channel, top landing pages, how /event/ and /contact/ perform,
and (if configured) key events / conversions — so we can measure the corporate funnel.
Find the numeric property id with: python discover.py
"""
import argparse
import datetime as dt
from _auth import get_credentials


def run(client, prop, dims, mets, days, limit=25, dim_filter=None, order_met=None):
    from google.analytics.data_v1beta.types import (
        DateRange, Dimension, Metric, RunReportRequest, OrderBy)
    req = RunReportRequest(
        property=f"properties/{prop}",
        date_ranges=[DateRange(start_date=f"{days}daysAgo", end_date="today")],
        dimensions=[Dimension(name=d) for d in dims],
        metrics=[Metric(name=m) for m in mets],
        limit=limit,
    )
    if order_met:
        req.order_bys = [OrderBy(metric=OrderBy.MetricOrderBy(metric_name=order_met), desc=True)]
    if dim_filter is not None:
        req.dimension_filter = dim_filter
    return client.run_report(req)


def show(title, resp):
    print(f"\n=== {title} ===")
    rows = getattr(resp, "rows", [])
    if not rows:
        print("  (no data)")
        return
    dh = [h.name for h in resp.dimension_headers]
    mh = [h.name for h in resp.metric_headers]
    print("  " + " | ".join(dh + mh))
    for r in rows:
        dv = [c.value for c in r.dimension_values]
        mv = [c.value for c in r.metric_values]
        print("  " + " | ".join(dv + mv))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--property", required=True, help="numeric GA4 property id")
    ap.add_argument("--days", type=int, default=90)
    args = ap.parse_args()

    creds, how = get_credentials()
    print(f"[auth] {how}  [property] {args.property}  [window] last {args.days}d")

    from google.analytics.data_v1beta import BetaAnalyticsDataClient
    from google.analytics.data_v1beta.types import (
        Filter, FilterExpression)
    client = BetaAnalyticsDataClient(credentials=creds)

    show("Traffic by channel",
         run(client, args.property, ["sessionDefaultChannelGroup"],
             ["sessions", "activeUsers", "conversions"], args.days, 15, order_met="sessions"))

    show("Top landing pages",
         run(client, args.property, ["landingPagePlusQueryString"],
             ["sessions", "activeUsers", "conversions", "averageSessionDuration"],
             args.days, 30, order_met="sessions"))

    show("Top pages by views",
         run(client, args.property, ["pagePath"],
             ["screenPageViews", "activeUsers"], args.days, 30, order_met="screenPageViews"))

    # Corporate funnel: pages under /event/ and /contact/
    for path in ["/event", "/contact"]:
        flt = FilterExpression(filter=Filter(
            field_name="pagePath",
            string_filter=Filter.StringFilter(
                match_type=Filter.StringFilter.MatchType.BEGINS_WITH, value=path)))
        show(f"Pages under {path}/",
             run(client, args.property, ["pagePath"],
                 ["screenPageViews", "activeUsers", "averageSessionDuration"],
                 args.days, 20, dim_filter=flt, order_met="screenPageViews"))

    show("Key events",
         run(client, args.property, ["eventName"],
             ["eventCount"], args.days, 30, order_met="eventCount"))


if __name__ == "__main__":
    main()
