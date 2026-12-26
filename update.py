"""Write the FDA's complete response letters, by drug and reason, into this repository.

Reads the open feed of NewScience (or a saved copy of it), then writes data/fda-complete-response-letters.csv,
data/fda-complete-response-letters.json and the table in README.md. Python 3.9 or newer, no packages.

    python update.py                  read the live feed
    python update.py feed.json        read a saved copy
"""
import csv
import datetime as dt
import itertools
import json
import pathlib
import sys
import urllib.parse
import urllib.request

FEED = "https://newscience.ac/api/v1/fda-refusals"
HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"
LETTERS = "https://download.open.fda.gov/crl/"
REASONS = {
    "benefit": "not shown to work well enough",
    "safety": "safety",
    "trial": "how a trial was run",
    "manufacturing": "how the drug is made",
    "inspection": "a factory inspection",
    "comparison": "not shown to match an earlier drug or dose",
    "device": "the device that gives the drug",
    "nonclinical": "animal and laboratory studies",
    "labeling": "the label or the name",
    "legal": "patents and legal rules",
}
FIELDS = ["letter_date", "drug", "brand", "company", "application", "for", "reason", "reason_text", "fda_sentence",
          "new_trial_sentence", "approved_on", "letter_url", "url"]
START, END = "<!-- letters:start -->", "<!-- letters:end -->"


def read_feed():
    if len(sys.argv) > 1:
        return json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    ask = urllib.request.Request(FEED, headers={"User-Agent": "fda-letters-repo/1.0"})
    with urllib.request.urlopen(ask, timeout=60) as answer:
        return json.load(answer)


def when(value):
    day = dt.date.fromisoformat(value)
    return f"{day:%b} {day.day}, {day.year}"


def cell(value):
    return str(value or "").replace("|", "\\|").replace("\n", " ").strip()


def name(row):
    drug, brand = row["drug"], row.get("brand")
    if brand and drug:
        return f"{brand} ({drug})"
    return brand or drug or f"the drug in {row['application']}"


def outcome(row):
    if not row["approved_on"]:
        return "not approved so far"
    if row["approved_on"] <= row["letters"][0]["date"]:
        return "approved for another use or form"
    return f"approved {when(row['approved_on'])}"


def last(row):
    return row["letters"][-1]["date"]


def main():
    feed = read_feed()
    rows = sorted(feed["refusals"], key=lambda r: (last(r), r["slug"]), reverse=True)
    if len(rows) < 300:
        sys.exit(f"The feed gave only {len(rows)} applications, so nothing was changed.")
    DATA.mkdir(exist_ok=True)
    with (DATA / "fda-complete-response-letters.csv").open("w", newline="", encoding="utf-8") as out:
        table = csv.DictWriter(out, FIELDS)
        table.writeheader()
        for r in rows:
            for letter in r["letters"]:
                for x in letter["reasons"]:
                    table.writerow({
                        "letter_date": letter["date"], "drug": r["drug"], "brand": r["brand"], "company": r["company"],
                        "application": r["application"], "for": r["use"], "reason": x["kind"],
                        "reason_text": REASONS.get(x["kind"], x["kind"]), "fda_sentence": x["quote"],
                        "new_trial_sentence": letter["new_trial_quote"], "approved_on": r["approved_on"],
                        "letter_url": LETTERS + urllib.parse.quote(letter["file"]), "url": r["url"],
                    })
    text = json.dumps({**feed, "refusals": rows}, indent=1, ensure_ascii=False)
    (DATA / "fda-complete-response-letters.json").write_text(text + "\n", encoding="utf-8")

    letters = sum(len(r["letters"]) for r in rows)
    later = sum(bool(r["approved_on"] and r["approved_on"] > r["letters"][0]["date"]) for r in rows)
    count = {k: sum(any(x["kind"] == k for l in r["letters"] for x in l["reasons"]) for r in rows) for k in REASONS}
    lines = [f"**{letters} letters about {len(rows)} applications.** {later} of the applications were approved later. "
             f"The FDA last added letters on {when(feed['letters_published_on'])}.", "",
             "| What stood in the way | Applications |", "|---|---:|"]
    lines += [f"| {REASONS[k].capitalize()} | {n} |" for k, n in sorted(count.items(), key=lambda x: -x[1])]
    for year, group in itertools.groupby(rows, key=lambda r: last(r)[:4]):
        lines += ["", f"### {year}", "", "| Last letter | Drug | Company | What stood in the way | Since then |", "|---|---|---|---|---|"]
        for r in group:
            why = "; ".join(dict.fromkeys(REASONS[x["kind"]] for l in r["letters"] for x in l["reasons"]))
            lines.append(f"| {when(last(r))} | [{cell(name(r))}]({r['url']}) | {cell(r['company'])} | {why} | {outcome(r)} |")
    page = HERE / "README.md"
    before, rest = page.read_text(encoding="utf-8").split(START)
    page.write_text(before + START + "\n" + "\n".join(lines) + "\n" + END + rest.split(END)[1], encoding="utf-8")
    print(f"{len(rows)} applications, {letters} letters")


if __name__ == "__main__":
    main()
