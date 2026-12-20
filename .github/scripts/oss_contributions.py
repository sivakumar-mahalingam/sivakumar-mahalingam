"""Rebuild the Open Source Contributions table in README.md.

Lists every GitHub organization (not personal accounts) where USERNAME has
opened pull requests, excluding USERNAME's own repositories, with merged and
open PR counts. CNCF membership is read from the CNCF landscape.
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict

USER = os.environ["USERNAME"]
TOKEN = os.environ["GITHUB_TOKEN"]
README = sys.argv[1] if len(sys.argv) > 1 else "README.md"
START = "<!-- OSS-CONTRIBUTIONS:START -->"
END = "<!-- OSS-CONTRIBUTIONS:END -->"
LANDSCAPE = "https://raw.githubusercontent.com/cncf/landscape/master/landscape.yml"
FOUNDATION_BY_ORG = {"apache": "Apache Software Foundation"}
# GitHub "Organization" accounts that are not real organizations (tutorial repos etc.)
EXCLUDE_ORGS = {o.strip().lower() for o in os.environ.get("EXCLUDE_ORGS", "").split(",") if o.strip()}


def api(path):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-readme-bot",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def search_prs():
    q = urllib.parse.quote(f"author:{USER} type:pr -user:{USER}")
    items, page = [], 1
    while True:
        data = api(f"/search/issues?q={q}&per_page=100&page={page}")
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"] or page >= 10:
            return items
        page += 1
        time.sleep(2)  # search API: 30 requests/minute


def cncf_orgs():
    """Map GitHub org login -> CNCF maturity (sandbox/incubating/graduated)."""
    try:
        text = urllib.request.urlopen(LANDSCAPE, timeout=60).read().decode()
    except Exception as e:  # landscape is optional; keep the table working
        print(f"CNCF landscape unavailable: {e}", file=sys.stderr)
        return {}
    orgs = {}
    for block in re.split(r"\n\s*- item:", text):
        m = re.search(r"project:\s*(sandbox|incubating|graduated)\b", block)
        if not m:
            continue
        for org in re.findall(r"https://github\.com/([A-Za-z0-9-]+)/", block):
            orgs.setdefault(org.lower(), m.group(1))
    return orgs


def main():
    merged, opened = defaultdict(int), defaultdict(int)
    repos = defaultdict(set)
    for it in search_prs():
        full = it["repository_url"].split("/repos/", 1)[1]
        owner = full.split("/")[0]
        repos[owner].add(full)
        if it.get("pull_request", {}).get("merged_at"):
            merged[owner] += 1
        elif it["state"] == "open":
            opened[owner] += 1

    cncf = cncf_orgs()
    rows = []
    for owner in repos:
        if owner.lower() in EXCLUDE_ORGS:
            continue
        if api(f"/users/{owner}").get("type") != "Organization":
            continue
        if merged[owner] == 0 and opened[owner] == 0:
            continue
        org = api(f"/orgs/{owner}")
        name = org.get("name") or owner
        site = (org.get("blog") or "").strip()
        if site and not site.startswith("http"):
            site = "https://" + site
        foundation = FOUNDATION_BY_ORG.get(owner.lower(), "")
        if owner.lower() in cncf:
            foundation = f"CNCF ({cncf[owner.lower()].capitalize()})"
        projects = ", ".join(
            f"[{r.split('/')[1]}](https://github.com/{r})" for r in sorted(repos[owner], key=str.lower)
        )
        rows.append((merged[owner], opened[owner], name, owner, site, foundation, projects))

    rows.sort(key=lambda r: (-r[0], -r[1], r[2].lower()))
    lines = [
        "| Organization | Website | Foundation | Projects | Merged PRs | Open PRs |",
        "|---|---|---|---|---:|---:|",
    ]
    for m, o, name, owner, site, foundation, projects in rows:
        label = re.sub(r"^https?://(www\.)?", "", site).rstrip("/")
        web = f"[{label}]({site})" if site else "-"
        lines.append(
            f"| [{name}](https://github.com/{owner}) | {web} | {foundation or '-'} | {projects} | {m} | {o} |"
        )

    readme = open(README, encoding="utf-8").read()
    block = f"{START}\n" + "\n".join(lines) + f"\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, readme, flags=re.S)
    if START not in readme:
        sys.exit("Markers not found in README")
    open(README, "w", encoding="utf-8").write(new)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
