"""OAuth helper for Google Business Profile automation.

Posting to Google Business Profile REQUIRES the business owner's OAuth credentials
(scope business.manage). Service accounts are NOT supported for a personal-Gmail GBP.

Files (all under gbp/secrets/, gitignored):
  client_secret.json  — OAuth 2.0 Client (Desktop app) downloaded from GCP Console
  token.json          — created by setup_oauth.py; holds the refresh token

Usage:
  from _auth import get_credentials
  creds = get_credentials()
"""
import os
import warnings

warnings.filterwarnings("ignore", category=FutureWarning)

SCOPES = ["https://www.googleapis.com/auth/business.manage"]

HERE = os.path.dirname(os.path.abspath(__file__))
SECRETS = os.path.join(HERE, "secrets")
CLIENT_SECRET = os.path.join(SECRETS, "client_secret.json")
TOKEN = os.path.join(SECRETS, "token.json")


def get_credentials():
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request

    if not os.path.exists(TOKEN):
        raise SystemExit(
            "token.json が見つかりません。先に `python setup_oauth.py` を実行してください。")
    creds = Credentials.from_authorized_user_file(TOKEN, SCOPES)
    if not creds.valid:
        if creds.expired and creds.refresh_token:
            creds.refresh(Request())
            with open(TOKEN, "w") as f:
                f.write(creds.to_json())
        else:
            raise SystemExit(
                "認証が失効しています。`python setup_oauth.py` を再実行してください。")
    return creds
