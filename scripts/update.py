"""Sync the public profile, its PR archive and the pixel garden as one snapshot."""
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

from garden import render

ROOT = Path(__file__).resolve().parents[1]
LOGIN = "apex-mochen"
MERGED = f"is:pr is:public is:merged author:{LOGIN} -user:{LOGIN}"
REVIEWS = f"is:pr is:public reviewed-by:{LOGIN} -author:{LOGIN} -user:{LOGIN}"
FEATURED = {
    "datajuicer/data-juicer": "Data-Juicer", "vllm-project/vllm": "vLLM",
    "sgl-project/sglang": "SGLang", "fsspec/filesystem_spec": "fsspec",
}


def search(query, page=1, size=100):
    params = urlencode(dict(q=query, page=page, per_page=size, sort="created", order="asc"))
    req = Request("https://api.github.com/search/issues?" + params,
                  headers={"Accept": "application/vnd.github+json", "User-Agent": "mochen-profile"})
    if os.getenv("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    for attempt in range(4):
        delay = 4 * 2**attempt
        try:
            with urlopen(req, timeout=35) as response:
                result = json.load(response)
            if result["incomplete_results"] is False:
                return result
        except HTTPError as e:
            if e.code not in (403, 429, 500, 502, 503, 504):
                raise
            delay = min(90, int(e.headers.get("Retry-After", 65 if e.code in (403, 429) else delay)))
        except (URLError, TimeoutError, json.JSONDecodeError):
            pass
        if attempt < 3:
            time.sleep(delay)
    raise RuntimeError("GitHub search unavailable or incomplete. Preserving the last published snapshot.")


def collect(start, end):
    # Search returns at most 1,000 items. Split into disjoint creation windows.
    query = f"{MERGED} created:{start}..{end}"
    first = search(query)
    total = first["total_count"]
    if total > 1000:
        if start == end:
            raise RuntimeError("Too many merges in one day")
        mid = start + timedelta(days=(end - start).days // 2)
        rows = collect(start, mid) + collect(mid + timedelta(days=1), end)
    else:
        rows = first["items"][:]
        for page in range(2, (total + 99) // 100 + 1):
            result = search(query, page)
            if result["total_count"] != total:
                raise RuntimeError("Merge count changed during pagination")
            rows.extend(result["items"])
    if len(rows) != total or len({r["id"] for r in rows}) != total:
        raise RuntimeError("Missing or duplicate PRs in GitHub response")
    return rows


def group(rows):
    groups = defaultdict(list)
    for item in rows:
        repo = item["repository_url"].removeprefix("https://api.github.com/repos/")
        number = item["number"]
        if (not re.fullmatch(r"[\w.-]+/[\w.-]+", repo, re.ASCII)
                or item["user"]["login"].lower() != LOGIN
                or repo.split("/")[0].lower() == LOGIN
                or not item["pull_request"]["merged_at"]
                or item["html_url"] != f"https://github.com/{repo}/pull/{number}"):
            raise ValueError("Unexpected PR metadata")
        groups[repo].append(number)
    return {k: sorted(groups[k], reverse=True)
            for k in sorted(groups, key=lambda k: (-len(groups[k]), k.lower()))}


def link(query):
    return "https://github.com/search?q=" + quote(query, safe="") + "&type=pullrequests"


def section(md, key, content):
    start, end = f"<!-- {key}:start -->", f"<!-- {key}:end -->"
    if md.count(start) != 1 or md.count(end) != 1 or md.index(start) >= md.index(end):
        raise ValueError(f"Check README markers for {key}")
    return md.split(start)[0] + start + "\n" + content + "\n" + end + md.split(end)[1]


def profile(md, groups, reviews, today):
    total = sum(map(len, groups.values()))
    counts = {k.lower(): len(v) for k, v in groups.items()}
    visible = [k for k in FEATURED if k in counts]
    parts = [f"{FEATURED[k]} **{counts[k]}**" for k in visible]
    other = len(groups) - len(visible)
    if other:
        parts.append(f"{other} other {'repository' if other == 1 else 'repositories'} "
                     f"**{total - sum(counts[k] for k in visible)}**")
    stats = (f"[**{total}** merged PRs]({link(MERGED)}) across **{len(groups)}** external repositories"
             f" · [**{reviews}** PRs reviewed]({link(REVIEWS)}) · {today}\n\n" + " · ".join(parts))
    archive = []
    for repo, nums in groups.items():
        links = " · ".join(f"[#{n}](https://github.com/{repo}/pull/{n})" for n in nums)
        archive.append(f"- **{repo} ({len(nums)})**　{links}")
    return section(section(md, "stats", stats), "merges", "\n".join(archive))


def main():
    now = datetime.now(timezone.utc)
    today = now.astimezone(timezone(timedelta(hours=8))).date().isoformat()
    groups = group(collect(date(2008, 1, 1), now.date()))
    reviews = search(REVIEWS, size=1)["total_count"]
    total = sum(map(len, groups.values()))
    assets = ROOT / "assets"
    snapshot = assets / "garden.json"
    if not total or not reviews:
        raise RuntimeError("Unexpected empty search result")
    if snapshot.exists():
        previous = json.loads(snapshot.read_text(encoding="utf-8"))
        if total < previous["merged"] * .9 or reviews < previous["reviewed"] * .9:
            raise RuntimeError("Large drop in public results. Verify before replacing the snapshot.")
    readme = ROOT / "README.md"
    md = profile(readme.read_text(encoding="utf-8"), groups, reviews, today)
    plants = [{"repo": k, "num": len(v)} for k, v in groups.items()]
    data = dict(date=today, merged=total, reviewed=reviews, plants=plants)
    image = render([p["num"] for p in plants])
    (assets / "merge-garden.gif").write_bytes(image)
    snapshot.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
    readme.write_text(md, encoding="utf-8", newline="\n")
    print(f"{today} (UTC+8) | {total} merged | {len(plants)} repositories | {reviews} reviewed")


if __name__ == "__main__":
    main()
