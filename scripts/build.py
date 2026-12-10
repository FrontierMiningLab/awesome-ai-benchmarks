#!/usr/bin/env python3
"""Validate the benchmark and score data and build README.md, domains/<domain>.md, models/<model>.md, help-wanted.md
and benchmarks.json (what https://frontiermining.ai/bench/ renders) from it.

    python3 scripts/build.py           # validate, then write every built file
    python3 scripts/build.py --check   # validate, and fail if any built file is out of date
    python3 scripts/build.py --validate  # validate the data only (what a pull request is checked for)

Standard library only. The data lives in data/domains.json (the domains, in order, with their group) and
data/benchmarks/<domain>.json (one JSON array per domain).
"""

import datetime
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scores  # noqa: E402  the by-model axis: data/models.json and data/scores/

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
README = ROOT / "README.md"
SITE_DATA = ROOT / "benchmarks.json"
MODEL_PAGES = ROOT / "models"
PAGES = ROOT / "domains"
HELP = ROOT / "help-wanted.md"

SITE_URL = scores.SITE   # https://frontiermining.ai/bench/
LAB_URL = "https://frontiermining.ai"
REPO_URL = "https://github.com/FrontierMiningLab/awesome-ai-benchmarks"
SUGGEST_URL = REPO_URL + "/issues/new/choose"
MISSING_URL = REPO_URL + "/issues/1"                      # the pinned "missing a benchmark?" issue
STARTER_URL = REPO_URL + "/labels/good%20first%20issue"

FIELDS = ["name", "domain", "category", "date", "org", "maker", "description", "size",
          "access", "status", "featured", "agentic", "paper", "site", "code", "data"]
REQUIRED = ["name", "domain", "category", "date", "org", "maker", "description", "access", "status"]
LINKS = ["paper", "code", "data", "site"]
CHOICES = {
    "access": ["open", "partial", "closed"],
    "status": ["released", "announced"],
    "maker": ["company", "ai-lab", "academia", "nonprofit", "community"],
}
MAKER_LABEL = {"company": "company", "ai-lab": "AI lab", "academia": "academia", "nonprofit": "nonprofit",
               "community": "community"}
ACCESS_BADGE = {"open": "🟢 open", "partial": "🟡 partial", "closed": "🔒 closed"}
MAX_WORDS = 30
SINCE = "2025-01-01"   # the list covers benchmarks first released on or after this day, plus featured older ones
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
LEGEND = ("🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back "
          "· 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the "
          "model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)")


def parse_date(value):
    """'YYYY-MM-DD' or 'YYYY-MM' -> (year, month, day or None); None if malformed."""
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", str(value or ""))
    if not m:
        return None
    y, mo, d = int(m.group(1)), int(m.group(2)), m.group(3)
    try:
        datetime.date(y, mo, int(d) if d else 1)
    except ValueError:
        return None
    return y, mo, int(d) if d else None


def show_date(value):
    """'2025-03-12' -> 'Mar 12, 2025'; '2025-03' -> 'Mar 2025'."""
    y, mo, d = parse_date(value)
    return f"{MONTHS[mo - 1]} {d}, {y}" if d else f"{MONTHS[mo - 1]} {y}"


def load():
    domains = json.loads((DATA / "domains.json").read_text())
    entries = []
    for d in domains:
        path = DATA / "benchmarks" / f"{d['id']}.json"
        if path.exists():
            entries.extend(json.loads(path.read_text()))
    return domains, entries


def validate(domains, entries):
    errors, warnings = [], []
    ids = {d["id"] for d in domains}
    today = datetime.date.today().isoformat()
    seen = {}
    for i, e in enumerate(entries):
        where = f"{e.get('domain', '?')}/{e.get('name', f'#{i}')}"
        for f in REQUIRED:
            if e.get(f) in (None, ""):
                errors.append(f"{where}: missing {f}")
        for f in e:
            if f not in FIELDS:
                errors.append(f"{where}: unknown field {f}")
        if e.get("domain") not in ids:
            errors.append(f"{where}: unknown domain {e.get('domain')!r}")
        for f, allowed in CHOICES.items():
            if e.get(f) not in (None, "") and e[f] not in allowed:
                errors.append(f"{where}: {f} must be one of {', '.join(allowed)}, got {e[f]!r}")
        for f in ("agentic", "featured"):
            if f in e and not isinstance(e[f], bool):
                errors.append(f"{where}: {f} must be true or false")
        date = e.get("date")
        if not parse_date(date):
            errors.append(f"{where}: date must be YYYY-MM-DD or YYYY-MM, got {date!r}")
        elif str(date) < SINCE[:len(str(date))] and not e.get("featured"):
            errors.append(f"{where}: first released {date}, before {SINCE}; only featured benchmarks may be older")
        elif str(date) > today:
            errors.append(f"{where}: date {date} is in the future")
        if not any(e.get(k) for k in LINKS):
            errors.append(f"{where}: needs at least one of {', '.join(LINKS)}")
        for k in LINKS:
            url = e.get(k)
            if url and not re.match(r"^https?://\S+$", url):
                errors.append(f"{where}: {k} is not a URL: {url!r}")
        words = len(str(e.get("description", "")).split())
        if words > MAX_WORDS:
            warnings.append(f"{where}: description has {words} words (aim for 25 or fewer)")
        key = re.sub(r"[\W_]", "", str(e.get("name", "")).lower())
        if key in seen:
            errors.append(f"{where}: duplicate of {seen[key]}")
        seen[key] = where
    return errors, warnings


def slug(title):
    """The anchor GitHub gives a heading."""
    s = title.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def ordered(entries):
    by_name = sorted(entries, key=lambda e: e["name"].lower())
    return sorted(by_name, key=lambda e: e["date"], reverse=True)


def categories(entries):
    groups = defaultdict(list)
    for e in entries:
        groups[e["category"]].append(e)
    return sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0].lower()))


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def links(e):
    return " · ".join(f"[{k}]({e[k]})" for k in LINKS if e.get(k))


def name_cell(e, domain_title=None):
    name = f"**{cell(e['name'])}**" + (" ★" if e.get("featured") else "")
    tags = [ACCESS_BADGE[e["access"]]]
    if e["status"] == "announced":
        tags.append("📣 announced")
    if e.get("agentic"):
        tags.append("🤖 agent")
    extra = [f"{cell(e['org'])} ({MAKER_LABEL[e['maker']]})"]
    if e.get("size"):
        extra.append(cell(e["size"]))
    if domain_title:
        extra.insert(0, domain_title)
    return f"{name}<br><sub>{' · '.join(tags)}<br>{' · '.join(extra)}</sub>"


def table(items, dmap=None):
    out = ["| Benchmark | Released | What it tests | Links |", "|---|---|---|---|"]
    for e in items:
        dt = dmap[e["domain"]]["title"] if dmap else None
        out.append(f"| {name_cell(e, dt)} | {show_date(e['date']).replace(' ', '&nbsp;')} | "
                   f"{cell(e['description'])} | {links(e)} |")
    return out


def access_line(items):
    c = Counter(e["access"] for e in items)
    return f"{c['open']} open, {c['partial']} partial, {c['closed']} closed"


def domain_page(d, items):
    """One generated page per domain: its sub-categories, each a table."""
    cats = categories(items)
    out = [f"# {d['title']}", "", d["blurb"], "",
           f"{len(items)} benchmarks ({access_line(items)}). "
           f"[All domains](../README.md#domains) · [Search and filter them on the site]({SITE_URL}?domain={d['id']})", "",
           LEGEND, ""]
    if len(cats) > 1:
        out += ["Sub-categories: " + " · ".join(f"[{c}](#{slug(c)}) ({len(g)})" for c, g in cats), ""]
    for cat, group in cats:
        out += [f"## {cat}", ""] + table(ordered(group)) + [""]
    return "\n".join(out)


def readme(domains, entries, models=(), rows=None):
    by_domain = defaultdict(list)
    for e in entries:
        by_domain[e["domain"]].append(e)
    dmap = {d["id"]: d for d in domains}
    total = len(entries)
    makers = Counter(e["maker"] for e in entries)
    announced = [e for e in entries if e["status"] == "announced"]
    recent = sum(1 for e in entries if e["date"] >= "2025")
    featured = [e for e in entries if e.get("featured")]
    groups = []
    for d in domains:
        if by_domain[d["id"]] and d["group"] not in groups:
            groups.append(d["group"])

    out = ["# Awesome AI Benchmarks", ""]
    out.append(f"A map of **{total:,} benchmarks** for LLMs, AI agents and physical AI, focused on what came out since "
               "2025: the frontier benchmarks every model card cites, and the domain benchmarks that AI labs, startups "
               "and universities publish for law, finance, medicine, science, software and other real work.")
    out.append("")
    out.append(f"**[Browse them by domain and by model, search and filter them on the site →]({SITE_URL})**")
    out.append("")
    out.append(f"> **Know a benchmark that's missing?** [Comment on this issue]({MISSING_URL}) with its name and a "
               f"link; that's all we need. Spot a mistake? [Tell us in an issue]({SUGGEST_URL}), or "
               "[fix it yourself](CONTRIBUTING.md) by editing one JSON file, right in the browser. See "
               "[Contribute](#contribute).")
    out.append("")
    out.append(f"- **{recent}** were first released in 2025 or 2026; the other {total - recent} are featured older "
               "benchmarks still in wide use.")
    out.append(f"- **{access_line(entries)}**; {len(announced)} are announced and not out yet.")
    out.append(f"- **{makers['company']}** come from companies and startups, {makers['ai-lab']} from AI labs, "
               f"{makers['academia']} from universities, {makers['nonprofit']} from nonprofits and institutes and "
               f"{makers['community']} from independent researchers and communities.")
    out.append("")
    out.append(LEGEND)
    out.append("")
    out.append("The date is the day the benchmark first became public: its paper's first arXiv version, or its "
               "announcement, leaderboard or dataset when that came first.")
    out.append("")
    out.append(f"Maintained by [Frontier Mining Lab]({LAB_URL}) with contributions from anyone who wants to help.")
    out.append("")
    out.append("## Domains")
    out.append("")
    for g in groups:
        out.append(f"### {g}")
        out.append("")
        out.append("| Domain | Benchmarks | Open · partial · closed | Sub-categories |")
        out.append("|---|---:|---|---|")
        for d in domains:
            items = by_domain[d["id"]]
            if d["group"] != g or not items:
                continue
            c = Counter(e["access"] for e in items)
            cats = ", ".join(c2 for c2, _ in categories(items))
            out.append(f"| **[{d['title']}](domains/{d['id']}.md)**<br><sub>{cell(d['blurb'])}</sub> | {len(items)} | "
                       f"{c['open']} · {c['partial']} · {c['closed']} | {cell(cats)} |")
        out.append("")
    out += scores.readme_section(list(models), rows or {}, entries)
    if featured:
        out.append("## Featured")
        out.append("")
        out.append(f"The {len(featured)} benchmarks a reader is most likely to meet: on the major indexes "
                   "(Artificial Analysis, Epoch AI, Vals AI, Scale SEAL, LiveBench, LMArena) or in frontier model "
                   "cards. By domain, newest first.")
        out.append("")
        rows = []
        for d in domains:
            rows += ordered([e for e in featured if e["domain"] == d["id"]])
        out += table(rows, dmap)
        out.append("")
    latest = ordered([e for e in entries if e["status"] == "released"])[:30]
    out.append("## Latest releases")
    out.append("")
    out.append(f"The {len(latest)} most recently published, newest first. Each domain page has the full list.")
    out.append("")
    out += table(latest, dmap)
    out.append("")
    if announced:
        out.append("## Announced")
        out.append("")
        out.append("Benchmarks their makers have announced, with no tasks or results out yet.")
        out.append("")
        out += table(ordered(announced), dmap)
        out.append("")
    month_only = sum(1 for e in entries if len(e["date"]) == 7)
    no_link = sum(1 for e in entries if e["access"] != "closed" and not e.get("code") and not e.get("data"))
    out.append("## Contribute")
    out.append("")
    out.append("This list stays current only if people who build and use benchmarks add to it. Four ways to help, "
               "from quickest to most involved:")
    out.append("")
    out.append(f"1. **Suggest a benchmark.** [Comment on the pinned issue]({MISSING_URL}) with its name and a link, "
               f"or [open one]({SUGGEST_URL}). No code, no format to follow; a maintainer writes the entry.")
    out.append("2. **Add or fix an entry yourself.** Every benchmark is one JSON object in `data/benchmarks/<domain>.json`. "
               "Edit it on GitHub with the pencil icon and open a pull request; a check validates it, and the README, "
               "domain pages and site rebuild by themselves once it is merged. [CONTRIBUTING.md](CONTRIBUTING.md) has "
               "the fields.")
    out.append(f"3. **Pick a [good first issue]({STARTER_URL}).** {month_only} entries are dated to the month "
               f"only and need the day; {no_link} open benchmarks have no code or data link yet. All of them are on "
               "[help wanted](help-wanted.md).")
    out.append("4. **Add a model's score.** Each current frontier model has a file, `data/scores/<model>.json`: one row per "
               "score with the page it came from. Add a score its lab or an independent leaderboard published, or "
               f"[open a score issue]({SUGGEST_URL}).")
    out.append("")
    out.append("Benchmark authors are especially welcome: you know your release date, access terms and links better "
               "than anyone.")
    out.append("")
    out.append("## License")
    out.append("")
    out.append("[CC0 1.0](LICENSE): to the extent possible under law, the maintainers have waived all copyright and "
               "related rights to this list. Each benchmark keeps its own license.")
    out.append("")
    return "\n".join(out)


def help_page(domains, entries):
    """Entries a contributor could improve, with what each one needs."""
    dmap = {d["id"]: d for d in domains}
    month_only = ordered([e for e in entries if len(e["date"]) == 7])
    no_link = ordered([e for e in entries if e["access"] != "closed" and not e.get("code") and not e.get("data")])

    def rows(items, need):
        out = ["| Benchmark | Domain | Released | Links we have | Needed |", "|---|---|---|---|---|"]
        for e in items:
            d = dmap[e["domain"]]
            out.append(f"| **{cell(e['name'])}**<br><sub>{cell(e['org'])}</sub> | [{d['title']}](domains/{d['id']}.md) | "
                       f"{show_date(e['date']).replace(' ', '&nbsp;')} | {links(e) or '-'} | {need} |")
        return out

    out = ["# Help wanted", "",
           "Entries that need something a contributor could find in a few minutes. Fix one by editing its object in "
           "`data/benchmarks/<domain>.json` (the domain is in the table) and opening a pull request, or "
           f"[tell us in an issue]({SUGGEST_URL}). This page is rebuilt from the data, so a fixed entry leaves it "
           "by itself.", "",
           f"The same entries are split into a few [good first issues]({STARTER_URL}), where you can also just comment "
           "with what you found.", "",
           "Spotted something else, such as a wrong date, a benchmark that is really closed, or a dead link? Fix it "
           "the same way. [CONTRIBUTING.md](CONTRIBUTING.md) has the fields.", ""]
    out += [f"## The release day ({len(month_only)})", "",
            "We know the month these were released, not the day. The day is usually on the first arXiv version, "
            "the announcement post or the first commit of the dataset.", ""]
    out += rows(month_only, "the day: `YYYY-MM-DD`") + [""]
    out += [f"## A code or data link ({len(no_link)})", "",
            "These are open or partly open, but we have no link to their code or tasks.", ""]
    out += rows(no_link, "`code` or `data`") + [""]
    return "\n".join(out)


def site_data(domains, entries, models=(), rows=None):
    """Everything the site renders. "generated" is the newest date in the data, never the clock, so an unchanged
    list builds byte for byte the same and the rebuild job commits nothing."""
    bench = [{k: e[k] for k in FIELDS if k in e} for e in ordered(entries)]
    axis = scores.site_data(list(models), rows or {}, entries)
    stamps = [str(x.get("date") or "") for x in bench + axis["scores"]]
    generated = max((s for s in stamps if len(s) >= 7), default="")
    return json.dumps({"generated": generated, "repo": "FrontierMiningLab/awesome-ai-benchmarks", "domains": domains,
                       "benchmarks": bench, **axis}, ensure_ascii=False, indent=1) + "\n"


def main():
    check = "--check" in sys.argv[1:]
    domains, entries = load()
    models, rows = scores.load(ROOT)
    errors, warnings = validate(domains, entries)
    s_errors, s_warnings = scores.validate(models, rows, entries)
    errors, warnings = errors + s_errors, warnings + s_warnings
    for w in warnings:
        print(f"warning: {w}")
    if errors:
        for e in errors:
            print(f"error: {e}")
        sys.exit(1)
    if "--validate" in sys.argv[1:]:
        print(f"{len(entries)} benchmarks, {len(models)} models, {sum(map(len, rows.values()))} scores: the data is valid")
        return
    built = {README: readme(domains, entries, models, rows), SITE_DATA: site_data(domains, entries, models, rows),
             HELP: help_page(domains, entries)}
    for mid, text in scores.model_pages(models, rows, entries, domains).items():
        built[MODEL_PAGES / f"{mid}.md"] = text
    for d in domains:
        items = [e for e in entries if e["domain"] == d["id"]]
        if items:
            built[PAGES / f"{d['id']}.md"] = domain_page(d, items)
    stale = []
    for old in [p for folder in (PAGES, MODEL_PAGES) if folder.exists() for p in folder.glob("*.md")]:
        if old not in built:
            if check:
                stale.append(old.relative_to(ROOT))
            else:
                old.unlink()
    for path, text in built.items():
        if check:
            if not path.exists() or path.read_text() != text:
                stale.append(path.relative_to(ROOT))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
    print(f"{len(entries)} benchmarks in {len(Counter(e['domain'] for e in entries))} domains; "
          f"{len(models)} models, {sum(map(len, rows.values()))} scores")
    if stale:
        print("out of date: " + ", ".join(map(str, stale)) + " (run python3 scripts/build.py)")
        sys.exit(1)


if __name__ == "__main__":
    main()
