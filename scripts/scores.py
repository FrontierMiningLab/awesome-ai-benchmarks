#!/usr/bin/env python3
"""The by-model axis: the current frontier models (data/models.json) and the scores each one reported or was
measured at (data/scores/<model id>.json), every score with the page it came from.

build.py uses it to validate the scores, add the "By model" section to the README, write one page per model under
models/, and put the models and scores in benchmarks.json, which https://frontiermining.ai/bench/ renders:

    import scores
    models, rows = scores.load(ROOT)
    errors, warnings = scores.validate(models, rows, entries)
    lines = scores.readme_section(models, rows, entries)          # a list of Markdown lines
    pages = scores.model_pages(models, rows, entries, domains)    # {Path: text}
    data = scores.site_data(models, rows, entries)                # {"models": [...], "scores": [...]}

    python3 scripts/scores.py    # validate the scores alone and print a summary

Standard library only.
"""

import datetime
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

SITE = "https://frontiermining.ai/bench/"
MODEL_FIELDS = ["id", "name", "lab", "released", "card", "flagship"]
MODEL_REQUIRED = ["id", "name", "lab", "released", "card"]
SCORE_FIELDS = ["benchmark", "score", "unit", "metric", "setting", "source", "by", "date", "note"]
SCORE_REQUIRED = ["benchmark", "score", "source", "by", "date"]
BY = {"lab": "reported by the lab", "independent": "measured independently"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def key(name):
    """Names compare without case, spaces or punctuation: 'SWE-bench Verified' == 'swe bench verified'."""
    return re.sub(r"[\W_]+", "", str(name).lower())


def load(root):
    root = Path(root)
    path = root / "data" / "models.json"
    models = json.loads(path.read_text()) if path.exists() else []
    rows = {}
    for p in sorted((root / "data" / "scores").glob("*.json")):
        rows[p.stem] = json.loads(p.read_text())
    return models, rows


def _date(value):
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", str(value or ""))
    if not m:
        return None
    try:
        datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3) or 1))
    except ValueError:
        return None
    return value


def show_date(value):
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", str(value or ""))
    if not m:
        return str(value or "")
    y, mo, d = m.group(1), int(m.group(2)), m.group(3)
    return f"{MONTHS[mo - 1]} {int(d)}, {y}" if d else f"{MONTHS[mo - 1]} {y}"


def validate(models, rows, entries=None):
    """Errors stop the build; warnings are printed. entries is accepted for symmetry with the other calls."""
    errors, warnings = [], []
    ids, names = set(), set()
    for i, m in enumerate(models):
        where = f"models.json/{m.get('id', f'#{i}')}"
        for f in MODEL_REQUIRED:
            if m.get(f) in (None, ""):
                errors.append(f"{where}: missing {f}")
        for f in m:
            if f not in MODEL_FIELDS:
                errors.append(f"{where}: unknown field {f}")
        if m.get("id") and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", m["id"]):
            errors.append(f"{where}: id must be lowercase letters, digits and hyphens")
        if m.get("id") in ids:
            errors.append(f"{where}: duplicate id")
        ids.add(m.get("id"))
        if key(m.get("name", "")) in names:
            errors.append(f"{where}: duplicate name {m.get('name')!r}")
        names.add(key(m.get("name", "")))
        if m.get("released") and not _date(m["released"]):
            errors.append(f"{where}: released must be YYYY-MM-DD or YYYY-MM")
        if m.get("card") and not re.match(r"^https?://\S+$", m["card"]):
            errors.append(f"{where}: card is not a URL")
        if "flagship" in m and not isinstance(m["flagship"], bool):
            errors.append(f"{where}: flagship must be true or false")
    flagships = Counter(m["lab"] for m in models if m.get("flagship"))
    for lab, n in flagships.items():
        if n > 1:
            errors.append(f"models.json: {lab} has {n} flagships; mark one")
    for mid, lst in rows.items():
        if mid not in ids:
            errors.append(f"scores/{mid}.json: no model with id {mid!r} in models.json")
        seen = set()
        for j, s in enumerate(lst):
            where = f"scores/{mid}.json/{s.get('benchmark', f'#{j}')}"
            for f in SCORE_REQUIRED:
                if s.get(f) in (None, ""):
                    errors.append(f"{where}: missing {f}")
            for f in s:
                if f not in SCORE_FIELDS:
                    errors.append(f"{where}: unknown field {f}")
            if not isinstance(s.get("score"), (int, float)) or isinstance(s.get("score"), bool):
                errors.append(f"{where}: score must be a number")
            if s.get("by") not in BY:
                errors.append(f"{where}: by must be one of {', '.join(BY)}")
            if s.get("source") and not re.match(r"^https?://\S+$", s["source"]):
                errors.append(f"{where}: source is not a URL")
            if s.get("date") and not _date(s["date"]):
                errors.append(f"{where}: date must be YYYY-MM-DD or YYYY-MM")
            k = (key(s.get("benchmark", "")), s.get("by"))
            if k in seen:
                errors.append(f"{where}: two {s.get('by')} scores for the same benchmark; keep the headline one")
            seen.add(k)
    for m in models:
        if not rows.get(m.get("id")):
            warnings.append(f"models.json/{m.get('id')}: no scores yet")
    return errors, warnings


def _index(entries):
    return {key(e["name"]): e for e in entries}


def _value(s):
    v = s["score"]
    v = int(v) if isinstance(v, float) and v.is_integer() else v
    unit = s.get("unit") or ""
    return f"{v}%" if unit == "%" else f"{v} {unit}".strip()


def _source(s, model):
    if s["by"] == "lab":
        return f"[{model['lab']}]({s['source']})"
    host = urlparse(s["source"]).netloc
    host = host[4:] if host.startswith("www.") else host
    return f"[{host}]({s['source']})"


def _cell(text):
    return str(text or "").replace("|", "\\|").replace("\n", " ").strip()


def _anchor(name):
    s = name.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def unlisted(models, rows, entries):
    """Benchmarks a model reported that the list does not have yet: {name: [model ids]}."""
    idx = _index(entries)
    out = defaultdict(list)
    for m in models:
        for s in rows.get(m["id"], []):
            if key(s["benchmark"]) not in idx and m["id"] not in out[s["benchmark"]]:
                out[s["benchmark"]].append(m["id"])
    return dict(sorted(out.items(), key=lambda kv: (-len(kv[1]), kv[0].lower())))


def readme_section(models, rows, entries):
    if not models:
        return []
    idx = _index(entries)
    total = sum(len(rows.get(m["id"], [])) for m in models)
    out = ["## By model", "",
           f"What **{len(models)} current frontier models** scored: **{total} scores**, each as the model's lab reported "
           "it or as an independent leaderboard measured it, with the page it came from. Settings differ between "
           f"sources (tools, effort, attempts), so compare with care. **[Compare them side by side on the site →]({SITE}?view=model)**", "",
           "| Model | Lab | Released | Scores | On this list |", "|---|---|---|---:|---:|"]
    for m in models:
        lst = rows.get(m["id"], [])
        on = sum(1 for s in lst if key(s["benchmark"]) in idx)
        c = Counter(s["by"] for s in lst)
        split = f"{len(lst)} <sub>({c['lab']} lab · {c['independent']} independent)</sub>"
        name = f"**[{_cell(m['name'])}](models/{m['id']}.md)**" + (" ★" if m.get("flagship") else "")
        out.append(f"| {name} | {_cell(m['lab'])} | {show_date(m.get('released'))} | {split} | {on} |")
    out += ["", "★ the lab's flagship. A model is listed while it is current: when its lab supersedes it, it makes way "
            "for the newer one.", ""]
    missing = unlisted(models, rows, entries)
    if missing:
        out += ["### Reported, not on the list yet", "",
                f"{len(missing)} benchmarks the labs report that this list does not describe yet. "
                "Adding one is a good first contribution: see [CONTRIBUTING.md](CONTRIBUTING.md).", ""]
        out.append(", ".join(f"{_cell(n)} <sub>({len(ids)})</sub>" for n, ids in missing.items()))
        out.append("")
    return out


def model_pages(models, rows, entries, domains):
    idx = _index(entries)
    dmap = {d["id"]: d for d in domains}
    order = [d["id"] for d in domains]
    pages = {}
    for m in models:
        lst = rows.get(m["id"], [])
        c = Counter(s["by"] for s in lst)
        out = [f"# {m['name']}", "",
               f"{m['lab']} · released {show_date(m.get('released'))} · [model card]({m['card']})"
               + (" · the lab's flagship" if m.get("flagship") else ""), "",
               f"{len(lst)} scores: {c['lab']} reported by {m['lab']}, {c['independent']} measured independently. "
               f"[All models](../README.md#by-model) · [Compare on the site]({SITE}?view=model&models={m['id']})", ""]
        groups = defaultdict(list)
        for s in lst:
            e = idx.get(key(s["benchmark"]))
            groups[e["domain"] if e else None].append((e, s))
        for did in order + [None]:
            items = groups.get(did)
            if not items:
                continue
            title = dmap[did]["title"] if did else "Not on the list yet"
            out += [f"## {title}", "", "| Benchmark | Score | Setting | Source |", "|---|---:|---|---|"]
            items.sort(key=lambda es: (es[1]["benchmark"].lower(), es[1]["by"] != "lab"))
            for e, s in items:
                name = (f"[{_cell(e['name'])}](../domains/{e['domain']}.md#{_anchor(e['category'])})" if e else _cell(s["benchmark"]))
                setting = "; ".join(x for x in [s.get("metric"), s.get("setting")] if x)
                mark = "" if s["by"] == "lab" else " ◦"
                out.append(f"| {name} | {_value(s)}{mark} | {_cell(setting)} | {_source(s, m)}, {show_date(s.get('date'))} |")
            out.append("")
        out += ["◦ measured independently, not by the lab. Found a wrong or missing score? Edit "
                f"[`data/scores/{m['id']}.json`](../data/scores/{m['id']}.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).", ""]
        pages[m["id"]] = "\n".join(out)
    return pages


def site_data(models, rows, entries):
    idx = _index(entries)
    out = []
    for m in models:
        for s in rows.get(m["id"], []):
            e = idx.get(key(s["benchmark"]))
            out.append({"model": m["id"], **{k: s[k] for k in SCORE_FIELDS if k in s},
                        "benchmark": e["name"] if e else s["benchmark"], "listed": bool(e)})
    return {"models": models, "scores": out}


def main():
    root = Path(__file__).resolve().parent.parent
    entries = []
    for p in sorted((root / "data" / "benchmarks").glob("*.json")):
        entries.extend(json.loads(p.read_text()))
    models, rows = load(root)
    errors, warnings = validate(models, rows, entries)
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    idx = _index(entries)
    total = sum(len(v) for v in rows.values())
    on = sum(1 for v in rows.values() for s in v if key(s["benchmark"]) in idx)
    print(f"{len(models)} models, {total} scores, {on} on listed benchmarks, {len(unlisted(models, rows, entries))} benchmarks not listed yet")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
