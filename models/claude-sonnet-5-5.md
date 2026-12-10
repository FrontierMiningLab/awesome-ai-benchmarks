# Claude Sonnet 5.5

Anthropic · released Sep 28, 2026 · [model card](https://www.anthropic.com/news/claude-sonnet-5-5)

38 scores: 38 reported by Anthropic, 0 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=claude-sonnet-5-5)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [GDPval-AA](../domains/professional.md#cross-occupation-expert-work) | 1844 Elo | Elo; GDPval-AA v2.1, max effort, run by Artificial Analysis (pre-release deployment with a structured-outputs bug fixed later) | [Anthropic](https://www.anthropic.com/news/claude-sonnet-5-5), Sep 28, 2026 |
| [OfficeQA](../domains/professional.md#documents-spreadsheets-and-data) | 76.9% | accuracy; max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [OfficeQA Pro](../domains/professional.md#documents-spreadsheets-and-data) | 65.6% | accuracy; hard subset, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Law

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Legal Agent Benchmark (LAB)](../domains/law.md#legal-agents-and-practice) | 10% | all-pass rate; held-out 120 problems, max effort, run by Artificial Analysis | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Medicine & Health

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HealthBench](../domains/medicine.md#consultations-and-health-chat) | 69.4% | raw score; max effort, Opus 4.8 grader, safety classifiers on | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [HealthBench Professional](../domains/medicine.md#consultations-and-health-chat) | 69.2% | length-adjusted score; max effort, Opus 4.8 grader (headline table value) | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [PhysicianBench](../domains/medicine.md#clinical-workflow-agents) | 63.2% | pass rate; max effort, graded with Claude Opus | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [BioMysteryBench](../domains/science.md#biology-and-life-sciences) | 89.2% | accuracy; Human Solvable subset, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [DeepSWE](../domains/coding.md#repository-issues-and-features) | 71% | average score; DeepSWE v1.1, mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [FrontierCode](../domains/coding.md#repository-issues-and-features) | 46.2% | overall score (mean@5); FrontierCode v1.1 Main, max effort (headline table) | [Anthropic](https://www.anthropic.com/news/claude-sonnet-5-5), Sep 28, 2026 |
| [ProgramBench](../domains/coding.md#building-apps-sites-and-programs) | 79.7% | hidden-test pass rate; 166 golden tasks, mini-swe-agent harness | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [SWE-bench Multilingual](../domains/coding.md#repository-issues-and-features) | 90.3% | resolved rate; 300 problems, mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [SWE-bench Multimodal](../domains/coding.md#repository-issues-and-features) | 54.3% | resolved rate; mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [SWE-Bench Pro](../domains/coding.md#repository-issues-and-features) | 81.3% | resolved rate; mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.0](../domains/computer-use.md#terminal-and-shell) | 70.6% | task success rate; 66 tasks, Claude Code, safeguards on, no internet egress | [Anthropic](https://www.anthropic.com/news/claude-sonnet-5-5), Sep 28, 2026 |
| [Terminal-Bench-Science](../domains/computer-use.md#terminal-and-shell) | 59.9% | task success rate; Terminal-Bench-Science 0.1, safeguards on, no internet | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Tool Use & MCP

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AutomationBench](../domains/tool-use.md#enterprise-workflows-and-apis) | 44.7% | pass rate; max effort, run by Zapier, API default fallbacks | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [Toolathlon (The Tool Decathlon)](../domains/tool-use.md#mcp-servers) | 77.8% | Pass@1; Toolathlon-Verified (108 tasks), internal harness, max effort, avg of 3 trials | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Humanity's Last Exam (HLE)](../domains/reasoning.md#expert-knowledge-exams) | 64.5% | accuracy; with tools, max effort | [Anthropic](https://www.anthropic.com/news/claude-sonnet-5-5), Sep 28, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ArXivMath](../domains/math.md#research-level-problems) | 86.8% | accuracy; August 2026 release (57 problems), no tools, max effort, 4 attempts | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Multimodal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chartography](../domains/multimodal.md#documents-charts-and-ocr) | 61.6% | accuracy; no tools, max effort | [Anthropic](https://www.anthropic.com/news/claude-sonnet-5-5), Sep 28, 2026 |

## Multilingual

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Global-MMLU](../domains/multilingual.md#knowledge-exams) | 92.1% | average accuracy; 42 languages, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| [MILU](../domains/multilingual.md#knowledge-exams) | 91.6% | average accuracy; 11 languages, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| AA-Briefcase v1.1 | 1811 Elo | Elo; max effort, run by Artificial Analysis | [Anthropic](https://www.anthropic.com/news/claude-sonnet-5-5), Sep 28, 2026 |
| BenchCAD Vision2Code | 0.963 IoU | voxel IoU; 1,000-file subset, with tools, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| Biomedical image analysis | 72.2% | relative competition score; 1 attempt per problem | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| CursorBench 4.0 | 55.5% | score; max effort, Cursor harness, reported by Cursor | [Anthropic](https://www.anthropic.com/news/claude-sonnet-5-5), Sep 28, 2026 |
| De novo protein binder design | 82.3% | score; 14 targets (Cas9 excluded), 24 h budget | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| FrontierSWE v2 | 61.9% | mean score over 5 trials; max effort, Proximal harness | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| LatchBio SingleCellBench | 59.1% | score; max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| LatchBio SpatialBench Verified | 72.5% | score; max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| Medicinal chemistry (ADME) | 65.3% | accuracy; 504 questions, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| Morphology-to-molecule matching | 25% | score; Axiom Bio benchmark, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| OSWorld 2.1 | 80.1% | partial score; max effort, Pass@1 over 5 runs | [Anthropic](https://www.anthropic.com/news/claude-sonnet-5-5), Sep 28, 2026 |
| Protein design: Library Ranking | 54.8% | chance-normalized average precision; 3 attempts per problem | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| Protein design: Sequence Generation | 51% | score; 1 attempt per problem | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| Protocols (Troubleshooting) | 67.3% | score; max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |
| Protocols (Understanding V2) | 66.6% | score; Benchling set, max effort | [Anthropic](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), Sep 28, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/claude-sonnet-5-5.json`](../data/scores/claude-sonnet-5-5.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
