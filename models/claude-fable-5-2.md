# Claude Fable 5.2

Anthropic · released Nov 9, 2026 · [model card](https://www.anthropic.com/news/claude-fable-and-mythos-5-2) · the lab's flagship

64 scores: 30 reported by Anthropic, 34 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=claude-fable-5-2)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [APEX-Agents](../domains/professional.md#cross-occupation-expert-work) | 80.1% ◦ | Pass@1 | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 51.8% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDPval-AA](../domains/professional.md#cross-occupation-expert-work) | 1831 Elo | Elo; GDPval-AA v2.1, max effort, run by Artificial Analysis, anchored to DeepSeek-V4.1-Flash (max) at 1600 | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [OfficeQA](../domains/professional.md#documents-spreadsheets-and-data) | 83.4% | accuracy; agentic, documents preselected, max effort, mean of 5 runs | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [OfficeQA Pro](../domains/professional.md#documents-spreadsheets-and-data) | 72.9% | accuracy; 133-question hard subset, max effort, mean of 5 runs | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [Remote Labor Index](../domains/professional.md#cross-occupation-expert-work) | 41.3% | automation rate; high effort, 200k context, run by Scale AI (99 of 240 projects) | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |
| [Remote Labor Index](../domains/professional.md#cross-occupation-expert-work) | 41.25% ◦ | automation rate | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Law

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Legal Agent Benchmark (LAB)](../domains/law.md#legal-agents-and-practice) | 7.2% | hallucination-gated all-pass rate; Harvey LAB-AA v1.1, held-out 120 problems, max effort, run by Artificial Analysis | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |

## Medicine & Health

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HealthBench](../domains/medicine.md#consultations-and-health-chat) | 58.8% | raw score; max effort, run by Artificial Analysis, graded by GPT-4.1, with fallbacks on | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [HealthBench Professional](../domains/medicine.md#consultations-and-health-chat) | 67.7% | length-adjusted score; max effort, run by Artificial Analysis, graded by GPT-5.4 at low effort, with fallbacks on | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [PhysicianBench](../domains/medicine.md#clinical-workflow-agents) | 64.4% | pass rate; 100 tasks x 5 attempts, max effort, graded by Opus 5 | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [CritPt](../domains/science.md#physics) | 35.714% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 93.876% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| [SciCode](../domains/science.md#literature-and-research-coding) | 67.708% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ALE-Bench](../domains/coding.md#code-generation-and-competitions) | 2509.8 rating ◦ | performance rating; high effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [CursorBench](../domains/coding.md#repository-issues-and-features) | 61.3% ◦ | score; claude-fable-5-2_max; Reasoning level: Max | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [DeepSWE](../domains/coding.md#repository-issues-and-features) | 74.3% | average score; DeepSWE v1.1 (113 tasks), mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [FrontierCode](../domains/coding.md#repository-issues-and-features) | 49.1% | overall score (mean@5); FrontierCode 2.0 (132 tasks); xhigh effort (best across efforts); Claude Code | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |
| [FrontierSWE](../domains/coding.md#building-apps-sites-and-programs) | 69.94% ◦ | score (Mean@5); claude-fable-5-2_max; Harness: proximus | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GBA Eval](../domains/coding.md#building-apps-sites-and-programs) | 84.801% ◦ | overall score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [MirrorCode](../domains/coding.md#building-apps-sites-and-programs) | 98.889% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| [ProgramBench](../domains/coding.md#building-apps-sites-and-programs) | 85.6% | hidden-test pass rate; 166 golden tasks, mini-swe-agent harness, 1M context, no remaining-context indicator | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [SWE-bench Multilingual](../domains/coding.md#repository-issues-and-features) | 96.6% | resolved rate; 300 problems, 9 languages, mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [SWE-bench Multimodal](../domains/coding.md#repository-issues-and-features) | 74.1% | resolved rate; mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [SWE-Bench Pro](../domains/coding.md#repository-issues-and-features) | 93% | resolved rate; mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.0](../domains/computer-use.md#terminal-and-shell) | 67.6% | task success rate; 66 tasks, Claude Code --bare, max effort, safeguards on (fallback model answered flagged requests), no internet, 10 trials/task | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 65.8% ◦ | resolution rate; Claude Code; reasoning effort max; ± 2.8% 95% CI | [tbench.ai](https://www.tbench.ai/leaderboard), Nov 9, 2026 |
| [Terminal-Bench-Science](../domains/computer-use.md#terminal-and-shell) | 74.6% | task success rate; Terminal-Bench-Science 0.1, max effort, Claude Code --bare, safeguards enabled, no internet | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |

## Web Browsing & Deep Research

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [WANDR](../domains/web.md#wide-entity-search) | 82.1% | relaxed score (soft F1); max effort, 980k-token budget, offline frozen index, modified evaluation | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |

## Tool Use & MCP

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AutomationBench](../domains/tool-use.md#enterprise-workflows-and-apis) | 51.4% | pass rate; max effort, Zapier private held-out set, API default fallbacks | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [PostTrainBench](../domains/autonomy.md#open-ended-ai-research) | 44.64% ◦ | average; claude-fable-5-2_max; Scaffold: Claude Code | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [Vending-Bench 2](../domains/autonomy.md#running-a-business) | 9628.48 USD ◦ | final money balance | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [WeirdML v3](../domains/autonomy.md#ml-engineering) | 43.089% ◦ | score; claude-fable-5-2_xhigh; Agent: claude_code; Reasoning effort: xhigh | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Games & Simulations

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chess Puzzles](../domains/games.md#puzzles) | 79% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| [SpireClimb](../domains/games.md#video-games) | 15.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ARC-AGI-1](../domains/reasoning.md#abstract-reasoning) | 98.5% ◦ | score; xhigh effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [ARC-AGI-2](../domains/reasoning.md#abstract-reasoning) | 93.75% ◦ | score; xhigh effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [ARC-AGI-3](../domains/reasoning.md#abstract-reasoning) | 79.26% | verified score; Standard harness, high effort, reported by ARC Prize Foundation | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [Humanity's Last Exam (HLE)](../domains/reasoning.md#expert-knowledge-exams) | 74.2% | accuracy; with tools (web search, fetch, programmatic tool calling, code execution), max effort | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |
| [SimpleBench](../domains/reasoning.md#general-and-commonsense-reasoning) | 94.9% ◦ | AVG@5 score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [FrontierMath Erdős](../domains/math.md#formal-proofs-in-lean) | 2.941% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| [OTIS Mock AIME](../domains/math.md#competition-final-answers) | 99.722% ◦ | accuracy (OTIS Mock AIME 2024-2025); max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| [ProofBench](../domains/math.md#proof-grading-and-verification) | 100% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Factuality & Hallucination

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SimpleQA Verified](../domains/factuality.md#short-form-recall-and-abstention) | 94% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |

## Multimodal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chartography](../domains/multimodal.md#documents-charts-and-ocr) | 73.4% | accuracy; no tools, max effort | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |

## Multilingual

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Global-MMLU](../domains/multilingual.md#knowledge-exams) | 96% | average accuracy; 42 languages, max effort, safeguards on, single trial, no tools | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| [MILU](../domains/multilingual.md#knowledge-exams) | 94.1% | average accuracy; 11 languages, max effort, safeguards on, 5 trials, no tools | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |

## Embodied & Spatial Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Blueprint-Bench 2](../domains/embodied.md#spatial-reasoning-on-images) | 56.616% ◦ | score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [Furniture Assembly Benchmark](../domains/embodied.md#spatial-reasoning-on-images) | 90% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| AA-Briefcase v1.1 | 1785 Elo | Elo; max effort, run by Artificial Analysis | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |
| BenchCAD 2.1 | 83.5% | mean score (0-100, partial credit); Core set (100 problems), with tools, max effort, mean of 5 runs | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| CursorBench 4.0 | 60% | score; max effort, Cursor production harness, reported by Cursor | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| DTBench | 99.2% ◦ | accuracy | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| EBR-bench | 90.476% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| FrontierMath Tier 4 v2 (Private) | 100% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| FrontierMath Tiers 1-3 v2 (Private) | 95.088% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| FrontierSWE v2 | 69.9% | mean score over 5 trials; max effort, Proximal harness | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |
| LMCA | 70.61% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| Mystery Game Puzzles | 90% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| OSWorld 2.1 | 89.3% | partial score; offline set (82 of 108 tasks), max effort, Pass@1 averaged over 5 attempts | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |
| Real-World Finance v2 | 1637 Elo | Elo; Anthropic internal; 123 tasks, grader built on Opus 5.5, max effort | [Anthropic](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), Nov 9, 2026 |
| RoboDojo Sim | 64.9% | score; simulated two-arm robot, max effort, Anthropic internal runs | [Anthropic](https://www.anthropic.com/news/claude-fable-and-mythos-5-2), Nov 9, 2026 |
| SpireClimb (Slay the Spire 1, A20 Heart) | 13.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| SpireClimb (Slay the Spire 2, A10) | 17.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/claude-fable-5-2.json`](../data/scores/claude-fable-5-2.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
