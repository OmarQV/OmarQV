#!/usr/bin/env python3
"""Render the OQV profile assets: smart credential (dark + light SVG)
plus the gradient divider.

Standard library only, so it runs on a bare GitHub Actions runner.
Every network call has a fallback: if GitHub is unreachable the card is still
rendered with the values in profile.json and an initials avatar.

Usage:
    python scripts/render_profile.py            # uses GITHUB_TOKEN if present
    python scripts/render_profile.py --offline  # no network (local preview)
"""
from __future__ import annotations

import base64
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from credential import render_desktop, render_mobile

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
USER = os.environ.get("USERNAME_OVERRIDE") or CONFIG["username"]
OFFLINE = "--offline" in sys.argv
TOKEN = os.environ.get("GITHUB_TOKEN", "")


# --------------------------------------------------------------------------- data
def fetch(url: str, raw: bool = False):
    req = urllib.request.Request(url, headers={"User-Agent": f"{USER}-profile-renderer"})
    if TOKEN and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = resp.read()
        return (body, resp.headers.get_content_type()) if raw else json.loads(body)


def collect() -> dict:
    data = {
        "public_repos": CONFIG["fallback"]["public_repos"],
        "followers": CONFIG["fallback"]["followers"],
        "avatar": None,
    }
    if OFFLINE:
        return data
    try:
        user = fetch(f"https://api.github.com/users/{USER}")
        data["public_repos"] = str(user.get("public_repos", data["public_repos"]))
        data["followers"] = str(user.get("followers", data["followers"]))
    except Exception as exc:  # noqa: BLE001 - keep rendering with fallbacks
        print(f"warn: user stats unavailable ({exc})", file=sys.stderr)
    try:
        body, ctype = fetch(f"https://github.com/{USER}.png?size=240", raw=True)
        data["avatar"] = f"data:{ctype};base64,{base64.b64encode(body).decode()}"
    except Exception as exc:  # noqa: BLE001
        print(f"warn: avatar unavailable ({exc})", file=sys.stderr)
    return data


def render_divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="880" height="12" viewBox="0 0 880 12" role="presentation">
<defs><linearGradient id="d" x1="0" y1="0" x2="1" y2="0" spreadMethod="reflect">
<stop offset="0" stop-color="#58a6ff"/><stop offset=".33" stop-color="#a371f7"/><stop offset=".66" stop-color="#f778ba"/><stop offset="1" stop-color="#3fb950"/>
<animate attributeName="x1" values="0;1;0" dur="8s" repeatCount="indefinite"/><animate attributeName="x2" values="1;2;1" dur="8s" repeatCount="indefinite"/>
</linearGradient></defs>
<rect x="0" y="4" width="880" height="4" rx="2" fill="url(#d)"/>
</svg>
"""


def main() -> None:
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=-4))).date()  # La Paz time
    data = collect()
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    for theme in ("dark", "light"):
        mobile_file = "credential-mobile.svg" if theme == "dark" else "credential-mobile-light.svg"
        (assets / f"credential-{theme}.svg").write_text(
            render_desktop(theme, data, CONFIG, USER, today), encoding="utf-8"
        )
        (assets / mobile_file).write_text(
            render_mobile(theme, data, CONFIG, USER, today), encoding="utf-8"
        )
    (assets / "divider.svg").write_text(render_divider(), encoding="utf-8")
    print(f"rendered profile assets for {USER}: repos={data['public_repos']} "
          f"followers={data['followers']} avatar={'yes' if data['avatar'] else 'initials'}")


if __name__ == "__main__":
    main()
