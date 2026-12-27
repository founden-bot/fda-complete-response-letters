"""Write one release per year: every drug the FDA refused in it, and why, in the FDA's own words.

Reads data/fda-complete-response-letters.json, which update.py wrote just before, and keeps the releases of this year
and the year before. Python 3.9 or newer, no packages.

    python years.py                          prints the pages
    GITHUB_TOKEN=... python years.py         writes them (what the workflow does after update.py)
"""
import datetime as dt
import json
import os
import re
import urllib.parse
import urllib.request

from update import DATA, LETTERS, REASONS, name, outcome, when

API = f"https://api.github.com/repos/{os.environ.get('GITHUB_REPOSITORY', 'founden-bot/fda-complete-response-letters')}/releases"
SITE = "https://newscience.ac"


def github(method, url, body=None):
    ask = urllib.request.Request(url, json.dumps(body).encode() if body else None, method=method, headers={
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(ask, timeout=60) as answer:
        return json.load(answer)


def page(year, feed):
    letters = sorted(((l, r) for r in feed["refusals"] for l in r["letters"] if l["date"][:4] == year), key=lambda x: x[0]["date"], reverse=True)
    if len(letters) < 5:
        return None
    count = {k: sum(any(x["kind"] == k for x in l["reasons"]) for l, _ in letters) for k in REASONS}
    top = [f"{REASONS[k]} ({n})" for k, n in sorted(count.items(), key=lambda x: -x[1])[:3]]
    out = [f"**The FDA refused {len({r['slug'] for _, r in letters})} drug applications in {year}, in {len(letters)} letters it has published so far** "
           f"(last added on {when(feed['letters_published_on'])}). What stood in the way most often: {', '.join(top)}. A refusal is called a complete response "
           "letter (CRL): the company can answer it and apply again. The FDA publishes some letters weeks later, so a refusal a company announced can be missing here.", ""]
    for l, r in letters:
        why = "; ".join(dict.fromkeys(REASONS[x["kind"]] for x in l["reasons"]))
        first = next((x["quote"] for x in l["reasons"] if x["quote"]), "")
        quote = f' The FDA: "{first}"' if 0 < len(first) <= 330 else ""
        use = f", for {r['use']}" if r.get("use") else ""
        out.append(f"- **{when(l['date'])}: [{name(r)}]({r['url']})**, {r['company']}{use}. {why[:1].upper() + why[1:]}.{quote} "
                   f"{outcome(r)[:1].upper() + outcome(r)[1:]}. [Letter]({LETTERS + urllib.parse.quote(l['file'])})")
    out += ["", f"Search every published letter by drug, company or reason: [{SITE[8:]}/complete-response-letters]({SITE}/complete-response-letters). "
            f"What the FDA decides next: [PDUFA calendar](https://github.com/founden-bot/pdufa-calendar). To see only your own companies, [paste your tickers]({SITE}/biotech-watchlist).", "",
            "Refreshed twice a week. Data: CC BY 4.0. This is not investment or medical advice."]
    return f"FDA complete response letters {year}: every drug refused, and why", "\n".join(out)


def main():
    feed = json.loads((DATA / "fda-complete-response-letters.json").read_text(encoding="utf-8"))
    write = "GITHUB_TOKEN" in os.environ
    there = {r["tag_name"]: r for r in github("GET", API + "?per_page=100")} if write else {}
    now = dt.date.today().year
    for year in (str(now), str(now - 1)):
        made = page(year, feed)
        if not made:
            continue
        title, body = made
        if not write:
            print(f"# {title} ({len(body)} characters)\n\n{body}\n\n")
            continue
        old = there.get(year)
        plain = lambda text: re.sub(r"\s+", " ", text or "")
        if old and old["name"] == title and plain(old["body"]) == plain(body):
            print(year, "the same already")
            continue
        sent = {"tag_name": year, "name": title, "body": body, "make_latest": "false"}
        done = github("PATCH", f"{API}/{old['id']}", sent) if old else github("POST", API, {**sent, "target_commitish": "main"})
        print(year, done["html_url"])


if __name__ == "__main__":
    main()
