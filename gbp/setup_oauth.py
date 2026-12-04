"""One-time OAuth bootstrap: creates gbp/secrets/token.json (refresh token).

Prereq: gbp/secrets/client_secret.json (Desktop OAuth client from GCP Console),
and your Google account added as a Test user (or the app Published to Production)
on the OAuth consent screen, with scope business.manage.

Run:
  cd gbp && . ../analytics/.venv/bin/activate && python setup_oauth.py

A browser opens. If you see "このアプリは確認されていません", click
"詳細" → "（安全でないページ）に移動" (it is your own app), then allow.
"""
import os
import warnings

warnings.filterwarnings("ignore", category=FutureWarning)
from google_auth_oauthlib.flow import InstalledAppFlow

HERE = os.path.dirname(os.path.abspath(__file__))
SECRETS = os.path.join(HERE, "secrets")
CLIENT_SECRET = os.path.join(SECRETS, "client_secret.json")
TOKEN = os.path.join(SECRETS, "token.json")
SCOPES = ["https://www.googleapis.com/auth/business.manage"]


def main():
    if not os.path.exists(CLIENT_SECRET):
        raise SystemExit(f"{CLIENT_SECRET} がありません。GCPでOAuthクライアント(デスクトップ)を作成し、JSONをここに置いてください。")
    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
    # access_type=offline + prompt=consent => always get a refresh token
    creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
    with open(TOKEN, "w") as f:
        f.write(creds.to_json())
    os.chmod(TOKEN, 0o600)
    print(f"OK: {TOKEN} を作成しました（refresh_token あり: {bool(creds.refresh_token)}）")


if __name__ == "__main__":
    main()
