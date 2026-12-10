# Muse Spark 1.3

Meta · released Sep 2, 2026 · [model card](https://research.meta.ai/blog/introducing-muse-spark-1-3) · the lab's flagship

49 scores: 27 reported by Meta, 22 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=muse-spark-1-3)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [APEX-Agents](../domains/professional.md#cross-occupation-expert-work) | 58.6% ◦ | Pass@1 | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 53% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDPval-AA](../domains/professional.md#cross-occupation-expert-work) | 1754 Elo | Elo; GDPval-AA v2, blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |
| [JobBench](../domains/professional.md#cross-occupation-expert-work) | 64.9% | score; blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [CritPt](../domains/science.md#physics) | 26% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [SciCode](../domains/science.md#literature-and-research-coding) | 59.722% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ALE-Bench](../domains/coding.md#code-generation-and-competitions) | 1688.35 rating ◦ | performance rating; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [CursorBench](../domains/coding.md#repository-issues-and-features) | 41.9% ◦ | score; muse-spark-1.3_max; Reasoning level: Max | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [DeepSWE](../domains/coding.md#repository-issues-and-features) | 75.4% | score (v1.1); blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |
| [FrontierSWE](../domains/coding.md#building-apps-sites-and-programs) | 25.802% ◦ | score (Mean@5); muse-spark-1.3_max; Harness: proximus | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [MirrorCode](../domains/coding.md#building-apps-sites-and-programs) | 54.444% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 20, 2026 |
| [WebDev Arena](../domains/coding.md#building-apps-sites-and-programs) | 1651.94 Elo ◦ | arena score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Cybersecurity

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [CyberGym](../domains/security.md#vulnerability-reproduction-and-exploitation) | 80.5% | pass@1; Table 1 capability scorecard, Muse Spark 1.3 (Helpful) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| [CyScenarioBench](../domains/security.md#penetration-testing-and-intrusion) | 2% | pass@1; Table 1 capability scorecard, Muse Spark 1.3 (Helpful) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| [ExploitBench](../domains/security.md#vulnerability-reproduction-and-exploitation) | 28.7% | capability coverage; Table 1 capability scorecard, Muse Spark 1.3 (Helpful) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| [ExploitGym](../domains/security.md#vulnerability-reproduction-and-exploitation) | 15 flags | flags captured, 2-hour timeout; Table 1 capability scorecard, Muse Spark 1.3 (Helpful) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [OSWorld 2.0](../domains/computer-use.md#desktop-tasks) | 32% | strict binary completion; blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |
| [Terminal-Bench 2.1](../domains/computer-use.md#terminal-and-shell) | 88.8% | score; blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 14.8% ◦ | resolution rate; Muse Code; reasoning effort xhigh; ± 3.0% 95% CI | [tbench.ai](https://www.tbench.ai/leaderboard), Sep 2, 2026 |

## Web Browsing & Deep Research

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [DeepSearchQA](../domains/web.md#wide-entity-search) | 90.3% | score; blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |

## Tool Use & MCP

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AutomationBench](../domains/tool-use.md#enterprise-workflows-and-apis) | 49.6% | score; blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [PostTrainBench](../domains/autonomy.md#open-ended-ai-research) | 43.6% | score; Table 1 capability scorecard, Muse Spark 1.3 (Helpful) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| [WeirdML v3](../domains/autonomy.md#ml-engineering) | 6.655% ◦ | score; muse-spark-1.3_xhigh; Agent: codex_cli; Reasoning effort: xhigh | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Games & Simulations

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chess Puzzles](../domains/games.md#puzzles) | 37% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 13, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ForecastBench](../domains/reasoning.md#forecasting) | 65.8 score ◦ | overall score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [SimpleBench](../domains/reasoning.md#general-and-commonsense-reasoning) | 81.8% ◦ | AVG@5 score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [OTIS Mock AIME](../domains/math.md#competition-final-answers) | 99.167% ◦ | accuracy (OTIS Mock AIME 2024-2025); xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 17, 2026 |
| [ProofBench](../domains/math.md#proof-grading-and-verification) | 58% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Long Context & Memory

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [OpenAI-MRCR](../domains/long-context.md#retrieval-and-extraction) | 98.1% | score; MRCR 512K-1M bin; blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| ABCBench (Fragment Design) | 96.5% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| ABCBench (Liquid Handling) | 95.2% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| ABCBench (Screening Evasion) | 47.6% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| Agentic IF Index (Internal) | 57.8% | score (Meta internal instruction-following); blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |
| DTBench | 96.53% ◦ | accuracy | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| FrontierMath Tier 4 v2 (Private) | 46.341% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 18, 2026 |
| FrontierMath Tiers 1-3 v2 (Private) | 74.386% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 16, 2026 |
| GeoBench | 86% ◦ | ACW country accuracy; muse-spark-1.3_unknown; Tools: None | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| HPCT | 62.7% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| LAB-Bench ProtocolQA | 87.7% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| LAB-Bench SeqQA (agentic) | 95.2% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| LMCA | 53.87% ◦ | score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| MBCT | 52.2% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| Meta BioDesign Proxy | 77.4% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| Mystery Game Puzzles | 25% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 18, 2026 |
| OptimBench | 64.2% | score; Table 1 capability scorecard, Muse Spark 1.3 (Helpful) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| ResearchTasteBench | 64.7% | score; Table 1 capability scorecard, Muse Spark 1.3 (Helpful) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| SHADE-Arena (CoT monitor) | 26.2% | sabotage success score; the report lists it among capabilities (higher = more capable of evading oversight); Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |
| SWE-Atlas CodeBase QnA | 59.4% | score; blog scorecard, max reasoning | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3), Sep 2, 2026 |
| VCT | 51.7% | score; Table 1 capability scorecard, Muse Spark 1.3 (Meta API) | [Meta](https://research.meta.ai/static/muse-spark-1-3-evaluation-report), Sep 2, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/muse-spark-1-3.json`](../data/scores/muse-spark-1-3.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
