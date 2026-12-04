"""List the GA4 properties and Search Console sites the authenticated account can read.

Run this first to confirm the connection works and to find the GA4 property ID.
    python discover.py
"""
import sys
from _auth import get_credentials


def main():
    creds, how = get_credentials()
    print(f"[auth] {how}\n")

    # --- Search Console sites ---
    try:
        from googleapiclient.discovery import build

        sc = build("searchconsole", "v1", credentials=creds, cache_discovery=False)
        sites = sc.sites().list().execute().get("siteEntry", [])
        print("=== Search Console properties ===")
        if not sites:
            print("  (none — is this the right Google account?)")
        for s in sites:
            print(f"  {s['siteUrl']:45}  perm={s.get('permissionLevel')}")
    except Exception as e:
        print(f"[Search Console] error: {e}")
    print()

    # --- GA4 properties (via Admin API over account summaries) ---
    try:
        from google.analytics.admin import AnalyticsAdminServiceClient

        admin = AnalyticsAdminServiceClient(credentials=creds)
        print("=== GA4 properties ===")
        found = False
        for summary in admin.list_account_summaries():
            for p in summary.property_summaries:
                found = True
                # p.property is like "properties/123456789"
                pid = p.property.split("/")[-1]
                print(f"  property_id={pid:12}  {p.display_name}  (account: {summary.display_name})")
        if not found:
            print("  (none — is this the right Google account?)")
    except Exception as e:
        print(f"[GA4 Admin] error: {e}")


if __name__ == "__main__":
    sys.exit(main())
