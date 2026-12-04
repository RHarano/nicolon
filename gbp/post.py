"""Create a Google Business Profile local post (What's new).

Requires the project to be allowlisted for the Business Profile API
(mybusiness.googleapis.com) — see README. Location path comes from
gbp/secrets/config.json: {"location": "accounts/XXX/locations/YYY"}

Usage:
  # from a prepared payload (see generate_post.py)
  python post.py --payload out/post_2026-12-10.json
  # or inline
  python post.py --summary "本文…" --url https://nicosand.com/event/ \
                 --cta LEARN_MORE --image https://nicosand.com/img/xxx.jpg
  # preview only, do not publish
  python post.py --payload out/post.json --dry-run
"""
import argparse
import json
import os
import warnings

warnings.filterwarnings("ignore", category=FutureWarning)
from _auth import get_credentials
from google.auth.transport.requests import AuthorizedSession

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, "secrets", "config.json")
V4 = "https://mybusiness.googleapis.com/v4"

CTAS = {"LEARN_MORE", "BOOK", "ORDER", "SHOP", "SIGN_UP", "CALL"}


def load_location():
    if not os.path.exists(CONFIG):
        raise SystemExit("gbp/secrets/config.json がありません。list_locations.py の POST PATH を "
                         '{"location": "accounts/XXX/locations/YYY"} として保存してください。')
    return json.load(open(CONFIG))["location"]


def build_payload(a):
    body = {"languageCode": "ja", "summary": a.summary, "topicType": "STANDARD"}
    if a.url:
        action = "CALL" if a.cta == "CALL" else (a.cta or "LEARN_MORE")
        body["callToAction"] = {"actionType": action, "url": a.url}
    if a.image:
        body["media"] = [{"mediaFormat": "PHOTO", "sourceUrl": a.image}]
    return body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload", help="JSON file with the LocalPost body")
    ap.add_argument("--summary")
    ap.add_argument("--url")
    ap.add_argument("--cta", choices=sorted(CTAS), default="LEARN_MORE")
    ap.add_argument("--image", help="public JPG/PNG url (GBP does not accept webp)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    if a.payload:
        body = json.load(open(a.payload))
    elif a.summary:
        body = build_payload(a)
    else:
        raise SystemExit("--payload か --summary のどちらかが必要です。")

    if len(body.get("summary", "")) > 1500:
        raise SystemExit("summary が1500文字を超えています（GBPの上限）。")

    loc = load_location()
    print(f"[location] {loc}")
    print("[payload]\n" + json.dumps(body, ensure_ascii=False, indent=2))
    if a.dry_run:
        print("\n[dry-run] 公開していません。")
        return

    sess = AuthorizedSession(get_credentials())
    r = sess.post(f"{V4}/{loc}/localPosts", json=body)
    if r.status_code >= 400:
        raise SystemExit(f"投稿失敗 {r.status_code}: {r.text[:800]}")
    out = r.json()
    print(f"\n投稿OK: {out.get('name')}  state={out.get('state')}")
    if out.get("searchUrl"):
        print(f"表示URL: {out['searchUrl']}")


if __name__ == "__main__":
    main()
