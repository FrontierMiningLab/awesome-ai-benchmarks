# Claude Opus 5.5

Anthropic · released Sep 22, 2026 · [model card](https://www.anthropic.com/news/claude-opus-5-5)

74 scores: 37 reported by Anthropic, 37 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=claude-opus-5-5)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [APEX-Agents](../domains/professional.md#cross-occupation-expert-work) | 73.5% ◦ | Pass@1; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 48.8% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDPval-AA](../domains/professional.md#cross-occupation-expert-work) | 1846 Elo | Elo; GDPval-AA v2.1, max effort, run by Artificial Analysis | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |
| [OfficeQA](../domains/professional.md#documents-spreadsheets-and-data) | 78.9% | accuracy; max effort, mean of 5 runs | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [OfficeQA Pro](../domains/professional.md#documents-spreadsheets-and-data) | 67.7% | accuracy; 133-question subset, max effort, mean of 5 runs | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [Remote Labor Index](../domains/professional.md#cross-occupation-expert-work) | 21.25% ◦ | automation rate | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Law

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Legal Agent Benchmark (LAB)](../domains/law.md#legal-agents-and-practice) | 8.3% | all-pass rate; held-out 120 problems, max effort, run by Artificial Analysis | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |

## Medicine & Health

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HealthBench](../domains/medicine.md#consultations-and-health-chat) | 68.1% | raw score; max effort, Opus 4.8 grader, safety classifiers on | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [HealthBench Professional](../domains/medicine.md#consultations-and-health-chat) | 65.6% | length-adjusted score; max effort, Opus 4.8 grader (headline table value) | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [BioMysteryBench](../domains/science.md#biology-and-life-sciences) | 89.3% | accuracy; Human Solvable subset (73 problems), max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [CritPt](../domains/science.md#physics) | 31.714% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 90.593% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 22, 2026 |
| [SciCode](../domains/science.md#literature-and-research-coding) | 66.898% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ALE-Bench](../domains/coding.md#code-generation-and-competitions) | 2147.38 rating ◦ | performance rating; high effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [CursorBench](../domains/coding.md#repository-issues-and-features) | 58.1% ◦ | score; claude-opus-5-5_max; Reasoning level: Max | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [DeepSWE](../domains/coding.md#repository-issues-and-features) | 74.2% | average score; DeepSWE v1.1, mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [FrontierCode](../domains/coding.md#repository-issues-and-features) | 54.4% | overall score (mean@5); FrontierCode v1.1 Main, max effort (headline table) | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |
| [FrontierCode](../domains/coding.md#repository-issues-and-features) | 54.64% ◦ | main score (Mean@5); claude-opus-5-5_medium; Harness: claude-code; Reasoning effort: medium | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [FrontierSWE](../domains/coding.md#building-apps-sites-and-programs) | 62.331% ◦ | score (Mean@5); claude-opus-5-5_max; Harness: proximus | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GBA Eval](../domains/coding.md#building-apps-sites-and-programs) | 90.555% ◦ | overall score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [MirrorCode](../domains/coding.md#building-apps-sites-and-programs) | 95.556% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 30, 2026 |
| [ProgramBench](../domains/coding.md#building-apps-sites-and-programs) | 91.2% | hidden-test pass rate; 166 golden tasks, mini-swe-agent harness, 1M context | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [SWE-bench Multilingual](../domains/coding.md#repository-issues-and-features) | 93.9% | resolved rate; 300 problems, mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [SWE-bench Multimodal](../domains/coding.md#repository-issues-and-features) | 61.4% | resolved rate; mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [SWE-Bench Pro](../domains/coding.md#repository-issues-and-features) | 89.9% | resolved rate; mean of 5 trials, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [WebDev Arena](../domains/coding.md#building-apps-sites-and-programs) | 1820.31 Elo ◦ | arena score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.0](../domains/computer-use.md#terminal-and-shell) | 66.4% | task success rate; 66 tasks, Claude Code --bare, xhigh effort, safeguards on, 5 trials/task | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 65.8% ◦ | resolution rate; Claude Code; reasoning effort max; ± 3.1% 95% CI | [tbench.ai](https://www.tbench.ai/leaderboard), Sep 22, 2026 |
| [Terminal-Bench-Science](../domains/computer-use.md#terminal-and-shell) | 58.7% | task success rate; Terminal-Bench-Science 0.1, Claude Code --bare, max effort, safeguards on | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |

## Tool Use & MCP

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AutomationBench](../domains/tool-use.md#enterprise-workflows-and-apis) | 40% | pass rate; run by Zapier, no fallback models (safeguard interventions count as failures) | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |
| [Toolathlon (The Tool Decathlon)](../domains/tool-use.md#mcp-servers) | 77.8% | Pass@1; Toolathlon-Verified (108 tasks), internal harness, max effort, avg of 3 trials, safety classifiers on | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [PostTrainBench](../domains/autonomy.md#open-ended-ai-research) | 43.8% ◦ | average; claude-opus-5-5_max; Scaffold: Claude Code | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [Vending-Bench 2](../domains/autonomy.md#running-a-business) | 9235.248 USD ◦ | final money balance | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [WeirdML v3](../domains/autonomy.md#ml-engineering) | 31.2% ◦ | score; claude-opus-5-5_xhigh; Agent: claude_code; Reasoning effort: xhigh | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Games & Simulations

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chess Puzzles](../domains/games.md#puzzles) | 67% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 13, 2026 |
| [SpireClimb](../domains/games.md#video-games) | 5.833% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 4, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ARC-AGI-1](../domains/reasoning.md#abstract-reasoning) | 98.5% ◦ | score; high effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [ARC-AGI-2](../domains/reasoning.md#abstract-reasoning) | 93.333% ◦ | score; high effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [ForecastBench](../domains/reasoning.md#forecasting) | 66.6 score ◦ | overall score; high effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [Humanity's Last Exam (HLE)](../domains/reasoning.md#expert-knowledge-exams) | 67.7% | accuracy; with tools, max effort | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |
| [SimpleBench](../domains/reasoning.md#general-and-commonsense-reasoning) | 88.4% ◦ | AVG@5 score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ArXivMath](../domains/math.md#research-level-problems) | 91.2% | accuracy; August 2026 release (57 problems), no tools, max effort, 4 attempts | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [FrontierMath Erdős](../domains/math.md#formal-proofs-in-lean) | 2.94% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 24, 2026 |
| [OTIS Mock AIME](../domains/math.md#competition-final-answers) | 100% ◦ | accuracy (OTIS Mock AIME 2024-2025); max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 22, 2026 |
| [ProofBench](../domains/math.md#proof-grading-and-verification) | 100% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Factuality & Hallucination

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SimpleQA Verified](../domains/factuality.md#short-form-recall-and-abstention) | 72.2% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 22, 2026 |

## Multimodal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chartography](../domains/multimodal.md#documents-charts-and-ocr) | 89% | accuracy; with tools, max effort | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |

## Multilingual

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Global-MMLU](../domains/multilingual.md#knowledge-exams) | 94.3% | average accuracy; 42 languages, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| [MILU](../domains/multilingual.md#knowledge-exams) | 93.1% | average accuracy; 11 languages, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |

## Embodied & Spatial Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Blueprint-Bench 2](../domains/embodied.md#spatial-reasoning-on-images) | 51.193% ◦ | score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [Furniture Assembly Benchmark](../domains/embodied.md#spatial-reasoning-on-images) | 83.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 22, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| AA-Briefcase v1.1 | 1822 Elo | Elo; max effort, run by Artificial Analysis | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| BenchCAD Vision2Code | 0.962 IoU | voxel IoU; 1,000-file subset, with tools, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| Biomedical image analysis | 71.4% | relative competition score; 1 attempt per problem | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| CursorBench 4.0 | 57.8% | score; max effort, Cursor harness, reported by Cursor | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |
| De novo protein binder design | 82.6% | score; 15 targets, 24 h budget, 5 runs per target | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| DTBench | 98.93% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| EBR-bench | 71.429% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 22, 2026 |
| FrontierMath Tier 4 v2 (Private) | 95% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 22, 2026 |
| FrontierMath Tiers 1-3 v2 (Private) | 91.228% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 22, 2026 |
| FrontierSWE v2 | 62.3% | mean score over 5 trials; max effort, Proximal harness | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| LatchBio SingleCellBench | 61.2% | score; max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| LatchBio SpatialBench Verified | 72% | score; max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| LMCA | 68.23% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| Medicinal chemistry (ADME) | 63.5% | accuracy; 504 questions, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| Morphology-to-molecule matching | 34% | score; Axiom Bio benchmark, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| Mystery Game Puzzles | 71% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 29, 2026 |
| OSWorld 2.1 | 81.8% | partial score; max effort, Pass@1 over 5 attempts (page labels it OSWorld 2.1; the system card calls the same figures OSWorld 2.0) | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5), Sep 22, 2026 |
| Protein design: Library Ranking | 56% | chance-normalized average precision; 83 problems, no tools, 3 attempts | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| Protein design: Sequence Generation | 60.2% | score; 336 design briefs, no tools, 1 attempt | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| Protocols (Troubleshooting) | 73.7% | score; max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| Protocols (Understanding V2) | 69% | score; Benchling set, max effort | [Anthropic](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf), Sep 22, 2026 |
| SpireClimb (Slay the Spire 1, A20 Heart) | 5% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 4, 2026 |
| SpireClimb (Slay the Spire 2, A10) | 6.667% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Sep 23, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/claude-opus-5-5.json`](../data/scores/claude-opus-5-5.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
