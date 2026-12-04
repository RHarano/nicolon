"""Generate the next GBP post payload (rotates through content.POSTS by ISO week).

Writes gbp/out/post_<date>.json which post.py can publish.
No network / no credentials needed — safe to run anywhere.

Usage:
  python generate_post.py                 # pick by current ISO week
  python generate_post.py --theme corporate   # force a theme
  python generate_post.py --index 0       # force a pool index
"""
import argparse
import datetime as dt
import json
import os

from content import POSTS

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")


def pick(args):
    if args.theme:
        for p in POSTS:
            if p["theme"] == args.theme:
                return p
        raise SystemExit(f"theme '{args.theme}' は見つかりません。")
    if args.index is not None:
        return POSTS[args.index % len(POSTS)]
    week = dt.date.today().isocalendar()[1]
    return POSTS[week % len(POSTS)]


def to_payload(p):
    action, url = p["cta"]
    body = {
        "languageCode": "ja",
        "summary": p["summary"],
        "topicType": "STANDARD",
        "callToAction": {"actionType": action, "url": url},
    }
    if p.get("image"):
        body["media"] = [{"mediaFormat": "PHOTO", "sourceUrl": p["image"]}]
    return body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme")
    ap.add_argument("--index", type=int)
    args = ap.parse_args()

    p = pick(args)
    body = to_payload(p)
    if len(body["summary"]) > 1500:
        raise SystemExit("summary が1500文字を超えています。")

    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"post_{dt.date.today().isoformat()}_{p['theme']}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(body, f, ensure_ascii=False, indent=2)
    print(f"theme={p['theme']}")
    print(json.dumps(body, ensure_ascii=False, indent=2))
    print(f"\nsaved: {path}")
    # emit path for CI (GitHub Actions)
    gha = os.environ.get("GITHUB_OUTPUT")
    if gha:
        with open(gha, "a") as f:
            f.write(f"payload={path}\n")


if __name__ == "__main__":
    main()
