# Contributing

Thanks for helping keep this list current. There are four ways in, from quickest to most involved.

1. **Suggest a benchmark or report a mistake.** Comment on the [pinned issue](https://github.com/FrontierMiningLab/awesome-ai-benchmarks/issues/1)
   with a name and a link, or [open an issue](https://github.com/FrontierMiningLab/awesome-ai-benchmarks/issues/new/choose).
   No code and no format to follow; a maintainer writes the entry.
2. **Add or fix an entry yourself.** Edit one JSON file and open a pull request (below). You can do it all in the
   browser: open `data/benchmarks/<domain>.json` on GitHub and click the pencil icon.
3. **Pick a [good first issue](https://github.com/FrontierMiningLab/awesome-ai-benchmarks/labels/good%20first%20issue):**
   entries that need a release day or a code or data link (all of them are on [help wanted](help-wanted.md)).
4. **Add a model's score** with the page it came from (below).

Benchmark authors are especially welcome: a pull request from you about your own benchmark is the quickest to review.

Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).

You only ever edit files under `data/`. The README, the domain and model pages, `help-wanted.md` and the site's
`benchmarks.json` are built from them,
and rebuilt automatically once a pull request is merged, so never edit those by hand and never commit them.

## Add a benchmark

1. Check it belongs here ([What belongs here](#what-belongs-here)), pick its domain ([Which domain](#which-domain))
   and open `data/benchmarks/<domain>.json`. If an earlier version is already listed, see [New versions](#new-versions).
2. Add an object:

   ```json
   {
     "name": "SWE-Bench Pro",
     "domain": "coding",
     "category": "Software engineering agents",
     "date": "2025-09-21",
     "org": "Scale AI",
     "maker": "company",
     "description": "Long-horizon, multi-file issue tasks from 41 repositories split into public, held-out and commercial sets; graded by tests.",
     "size": "1,865 tasks",
     "access": "partial",
     "status": "released",
     "featured": true,
     "agentic": true,
     "paper": "https://arxiv.org/abs/2509.16941",
     "site": "https://labs.scale.com/leaderboard/swe_bench_pro_public",
     "code": "https://github.com/scaleapi/SWE-bench_Pro-os",
     "data": "https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro"
   }
   ```

   - **Required:** `name`, `domain`, `category`, `date`, `org`, `maker`, `description`, `access`, `status`, and at least one of `paper`, `code`, `data`, `site`.
   - **date:** the day the benchmark first became public, `YYYY-MM-DD` (or `YYYY-MM` when no source gives the day): its paper's first arXiv version, or its announcement, leaderboard or dataset when that came first. For an announced benchmark, the day it was announced.
   - **maker:** who leads it: `company` (startups and other companies), `ai-lab` (companies that train frontier models, including big-tech research), `academia`, `nonprofit` (nonprofits, foundations, government institutes) or `community` (independent researchers, open communities).
   - **access:** `open` (anyone can download or run the tasks), `partial` (a public sample or split, or the harness, while the scored set is held back or gated) or `closed` (tasks private; only results or a method are public).
   - **status:** `released` (tasks or results are out) or `announced` (announced, nothing out yet).
   - **featured:** `true` only for benchmarks that are widely cited: on a major index (Artificial Analysis, Epoch AI, Vals AI, Scale SEAL, LiveBench, LMArena), in frontier model cards, or the reference benchmark of its field.
   - **category:** reuse a category already in that file when one fits.
   - **description:** one sentence, 25 words or fewer, in your own words: what the model has to do and how it is scored.
   - **agentic:** `true` when the model acts over several steps (tools, a browser, a terminal, an operating system).
   - **Links:** the paper (arXiv abstract page preferred), the official code repository, the official dataset and the official site or leaderboard.

3. Open a pull request. A check validates your entry (required fields, date format, links, duplicates) and tells
   you what to fix. To check before you push: `python3 scripts/build.py --validate` (Python 3.8+, no packages needed).

## Add a score

The by-model view lists what the current frontier models scored. `data/models.json` names them (one row each: `id`,
`name`, `lab`, `released`, `card`, and `flagship: true` for one model per lab), and each has a file of scores,
`data/scores/<id>.json`:

```json
{
  "benchmark": "SWE-Bench Pro",
  "score": 61.5,
  "unit": "%",
  "metric": "pass@1",
  "setting": "averaged over 5 attempts, high effort",
  "source": "https://example.com/the-page-that-states-it",
  "by": "lab",
  "date": "2026-11-09",
  "note": ""
}
```

- **Required:** `benchmark`, `score` (a number, as the source states it: no rounding, no conversion), `source` (the page,
  model card, paper or leaderboard that states it), `by` and `date` (the day the source published it).
- **benchmark:** its name on this list when it is listed, so the score joins its entry; otherwise the name the source uses.
  A score on a benchmark the list does not have yet is welcome too: it shows under "Reported, not on the list yet" until
  someone adds the entry.
- **by:** `lab` when the model's own lab reported it, `independent` when a leaderboard or evaluator measured it. One score
  of each kind per benchmark: keep the headline number and put any other setting in `note`.
- **unit:** `%` for percentages, else what the number counts (`Elo`, `points`, `USD`).
- Scores where lower is better (attack success, refusal or hallucination rates) are left out, so the best score in a row
  is always the highest.
- A model leaves the list when its lab supersedes it; its scores leave with it.

## What belongs here

A benchmark that evaluates LLMs, AI agents or physical AI (robots, embodied models, world models, driving), first
released or announced on or after 1 January 2025. Older benchmarks stay only when they are featured: still reported on
the major indexes or in frontier model cards.

A benchmark here has all four of these:

1. A defined set of tasks, or an environment that generates them.
2. A stated way to score an answer or a run.
3. Results for at least one named model, in its paper, on its site or leaderboard, or in a model card. An announced
   benchmark needs only its announcement.
4. A public paper, site, leaderboard or dataset. Closed benchmarks count when their results are public.

Left out:

- training-only datasets;
- tools and harnesses that run other benchmarks but bring no tasks of their own;
- a test set built only to evaluate one paper's own method, with no name of its own;
- surveys and position papers.

An index or arena that scores models across many benchmarks counts; it goes under Indexes & Leaderboards.

## Which domain

Each benchmark goes in one domain, chosen by what the tasks are about, in this order:

1. **A field of work** (Domain work: knowledge work, law, finance, medicine, science, software, security). A benchmark
   set in one field goes there, even when it tests an agent, safety or a single skill such as reading documents. Mark
   an agent benchmark `"agentic": true`; the site's Agents filter finds it in any domain.
2. **The physical world** (Physical AI: robots, embodied and spatial reasoning, world models and physical video,
   driving).
3. **An agent skill that is not tied to one field** (Agents: using a computer or terminal, browsing and research, tool
   use, long autonomous work and AI R&D, general assistants, games).
4. **A model capability that is not tied to one field** (LLM capabilities: reasoning, math, factuality, long context,
   multimodal, multilingual, instruction following, writing, safety).
5. **Several domains at once:** Indexes & Leaderboards. A leaderboard for one field goes in that field.

If two still fit, choose the one whose readers would look for it first, and say why in the pull request.

## New versions

A new version gets its own entry when its tasks or scored set are new and its results are reported separately from
the old one: a new major number (2.0), or a new variant name (Pro, Verified, Lite). Give it its own date.

A revision updates the existing entry instead: a minor number (v1.1), fixed or replaced tasks, more tasks of the same
kind, or a new harness. Keep the entry's first date. Update its links and size, and its description if what it tests
changed.

## Fix something

A wrong date, a dead link, a benchmark that is really closed, a better description: edit the entry and open a pull
request, or open an issue if you'd rather we make the change. A weekly job also reports dead links.
