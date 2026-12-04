"""List the GBP accounts and locations the authenticated owner manages.

Prints the `accounts/{id}/locations/{id}` path you need for posting.
Run after setup_oauth.py:
  python list_locations.py
"""
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from _auth import get_credentials
from google.auth.transport.requests import AuthorizedSession


def main():
    sess = AuthorizedSession(get_credentials())

    # 1) accounts (Account Management API)
    r = sess.get("https://mybusinessaccountmanagement.googleapis.com/v1/accounts")
    r.raise_for_status()
    accounts = r.json().get("accounts", [])
    if not accounts:
        print("アカウントが見つかりません（このGoogleアカウントがGBPの管理者か確認）")
        return

    for acc in accounts:
        name = acc["name"]  # accounts/123
        print(f"\n=== {name}  ({acc.get('accountName','')}) type={acc.get('type','')} ===")
        # 2) locations (Business Information API); request readMask
        url = ("https://mybusinessbusinessinformation.googleapis.com/v1/"
               f"{name}/locations?readMask=name,title,storefrontAddress&pageSize=100")
        lr = sess.get(url)
        if lr.status_code != 200:
            print(f"  locations error {lr.status_code}: {lr.text[:300]}")
            continue
        locs = lr.json().get("locations", [])
        if not locs:
            print("  (ロケーションなし)")
        for loc in locs:
            # loc['name'] is like locations/456  -> full post path = {account}/locations/456
            loc_id = loc["name"].split("/")[-1]
            print(f"  POST PATH: {name}/locations/{loc_id}   | {loc.get('title','')}")


if __name__ == "__main__":
    main()
