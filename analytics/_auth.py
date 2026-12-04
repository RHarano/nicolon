"""Shared auth helper for nicolon analytics scripts.

Credentials are resolved in this order:
1. A service-account JSON in analytics/secrets/ (any *.json) — fully non-interactive.
2. Application Default Credentials (gcloud auth application-default login) with the
   analytics.readonly + webmasters.readonly scopes.

No secrets are ever printed or committed (analytics/secrets/ is gitignored).
"""
import glob
import os
import warnings

warnings.filterwarnings("ignore", category=FutureWarning)

SCOPES = [
    "https://www.googleapis.com/auth/analytics.readonly",
    "https://www.googleapis.com/auth/webmasters.readonly",
]

HERE = os.path.dirname(os.path.abspath(__file__))
SECRETS_DIR = os.path.join(HERE, "secrets")


def get_credentials():
    import google.auth
    from google.oauth2 import service_account

    # 1) service account key dropped into analytics/secrets/
    keys = sorted(glob.glob(os.path.join(SECRETS_DIR, "*.json")))
    if keys:
        creds = service_account.Credentials.from_service_account_file(
            keys[0], scopes=SCOPES
        )
        return creds, f"service-account:{os.path.basename(keys[0])}"

    # 2) Application Default Credentials (user OAuth via gcloud)
    creds, project = google.auth.default(scopes=SCOPES)
    return creds, f"adc(project={project})"
