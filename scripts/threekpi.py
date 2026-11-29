"""Shared settings for the scripts that post to 3kpi.

The 3kpi API needs a token for every write. Put the token in .3kpi_token in the
3kdb folder (one line, gitignored), or in the THREEKPI_TOKEN environment
variable. THREEKPI_URL points the scripts at another server, such as a local
test copy (default https://www.3kpi.icu/api/).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN_FILE = os.path.join(ROOT, ".3kpi_token")
BASE_URL = os.environ.get("THREEKPI_URL", "https://www.3kpi.icu/api/")


def token():
    value = os.environ.get("THREEKPI_TOKEN", "").strip()
    if value:
        return value
    try:
        with open(TOKEN_FILE, encoding="utf-8") as f:
            return f.read().strip() or None
    except FileNotFoundError:
        return None


def headers():
    out = {"Content-Type": "application/json", "Accept": "application/json"}
    key = token()
    if key:
        out["Authorization"] = f"Token {key}"
    else:
        print(f"3kpi: no token found, the server will refuse this post. Put it in {TOKEN_FILE}", file=sys.stderr)
    return out


def url(endpoint):
    """A full URL is used as is, a bare name like 'monster' goes on the end of BASE_URL."""
    if endpoint.startswith(("http://", "https://")):
        return endpoint
    return BASE_URL.rstrip("/") + "/" + endpoint.strip("/") + "/"
