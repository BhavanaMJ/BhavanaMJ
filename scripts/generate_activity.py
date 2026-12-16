#!/usr/bin/env python3
"""Generate a reliable dark-theme GitHub Activity & Language SVG for BhavanaMJ."""

from __future__ import annotations
import html
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "activity.svg"
USERNAME = os.getenv("GITHUB_USERNAME", "BhavanaMJ")

FONT_MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"


def fetch_json(url: str) -> dict | list | None:
    headers = {"User-Agent": "BhavanaMJ-Profile-Generator"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def main() -> None:
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")

    if isinstance(user, dict) and isinstance(repos, list):
        public_repos = user.get("public_repos", len(repos))
        followers = user.get("followers", 0)
        source_repos = [r for r in repos if not r.get("fork")]
        lang_counts: dict[str, int] = {}
        for r in source_repos:
            lang = r.get("language")
            if lang:
                lang_counts[lang] = lang_counts.get(lang, 0) + 1
        top_langs = sorted(lang_counts.items(), key=lambda kv: kv[1], reverse=True)[:5]
        status_note = f"SYNCED {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}"
    else:
        # Graceful fallback using verified audit snapshot (never fails the workflow)
        public_repos = 37
        followers = 5
        top_langs = [("Python", 7), ("TypeScript", 3), ("JavaScript", 5), ("HTML", 5), ("Dart", 1)]
        status_note = "CACHED SNAPSHOT (API RATE-LIMITED)"

    total_lang = sum(c for _, c in top_langs) or 1
    colors = ["#22D3EE", "#8B5CF6", "#C4B5FD", "#38BDF8", "#A78BFA"]

    bars = []
    for idx, (lang, count) in enumerate(top_langs):
        pct = round(100 * count / total_lang)
        bar_w = max(12, int(290 * count / total_lang))
        y = 74 + idx * 24
        col = colors[idx % len(colors)]
        bars.append(
            f'<text x="430" y="{y}" class="mono" font-size="11.5" fill="#E5E7EB">{html.escape(lang)}</text>'
            f'<rect x="530" y="{y - 10}" width="290" height="10" rx="5" fill="#11172A" stroke="#1E293B"/>'
            f'<rect x="530" y="{y - 10}" width="{bar_w}" height="10" rx="5" fill="{col}"/>'
            f'<text x="832" y="{y}" class="mono" font-size="11" fill="#94A3B8">{pct}%</text>'
        )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 206" width="900" height="206" role="img" aria-label="GitHub Activity Summary for {USERNAME}">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>
  <rect width="900" height="206" rx="12" fill="#0D1224" stroke="#1E293B" stroke-width="1.5"/>
  <text x="26" y="34" class="mono" font-size="12" fill="#22D3EE">TELEMETRY // @{html.escape(USERNAME)}</text>
  <text x="874" y="34" text-anchor="end" class="mono" font-size="10.5" fill="#94A3B8">{html.escape(status_note)}</text>
  <line x1="26" y1="46" x2="874" y2="46" stroke="#1E293B"/>

  <!-- Left stats panel -->
  <rect x="26" y="62" width="176" height="56" rx="8" fill="#11172A" stroke="#1E293B"/>
  <text x="40" y="84" class="mono" font-size="10.5" fill="#94A3B8">PUBLIC REPOS</text>
  <text x="40" y="108" class="sans" font-size="22" font-weight="700" fill="#E5E7EB">{public_repos}</text>

  <rect x="216" y="62" width="176" height="56" rx="8" fill="#11172A" stroke="#1E293B"/>
  <text x="230" y="84" class="mono" font-size="10.5" fill="#94A3B8">FOLLOWERS</text>
  <text x="230" y="108" class="sans" font-size="22" font-weight="700" fill="#22D3EE">{followers}</text>

  <rect x="26" y="130" width="366" height="56" rx="8" fill="#11172A" stroke="#1E293B"/>
  <text x="40" y="152" class="mono" font-size="10.5" fill="#94A3B8">PORTFOLIO FOCUS</text>
  <text x="40" y="173" class="mono" font-size="12" fill="#C4B5FD">AI/ML · Computer Vision · Agentic Backends</text>

  <!-- Right language distribution -->
  <text x="430" y="58" class="mono" font-size="10.5" fill="#94A3B8">SOURCE REPOSITORY LANGUAGES</text>
  {"".join(bars)}
</svg>'''
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg.strip() + "\n", encoding="utf-8")
    print(f"Wrote {OUT} ({status_note})")


if __name__ == "__main__":
    main()

