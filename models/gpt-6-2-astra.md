# GPT-6.2 Astra

OpenAI · released Nov 17, 2026 · [model card](https://openai.com/index/introducing-gpt-6-2-astra-sol/) · the lab's flagship

44 scores: 19 reported by OpenAI, 25 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=gpt-6-2-astra)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AA-AnalystAgent](../domains/professional.md#documents-spreadsheets-and-data) | 62.5% | questions answered correctly on all five independent attempts; Artificial Analysis benchmark run on the model | [OpenAI](https://openai.com/index/introducing-gpt-6-2-astra-sol/), Nov 17, 2026 |
| [APEX-Agents](../domains/professional.md#cross-occupation-expert-work) | 72.2% ◦ | Pass@1; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 49.2% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Medicine & Health

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HealthBench Professional](../domains/medicine.md#consultations-and-health-chat) | 66.3 points | length-adjusted score (0-100) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 97% | accuracy; no tools | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 96.843% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AA-3D](../domains/coding.md#building-apps-sites-and-programs) | 1318 Elo | blinded human-preference Elo; same-prompt blinded comparisons | [OpenAI](https://openai.com/index/introducing-gpt-6-2-astra-sol/), Nov 17, 2026 |
| [ALE-Bench](../domains/coding.md#code-generation-and-competitions) | 3017.12 rating ◦ | performance rating; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [MirrorCode](../domains/coding.md#building-apps-sites-and-programs) | 67.778% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |

## Cybersecurity

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SEC-bench Pro](../domains/security.md#vulnerability-reproduction-and-exploitation) | 86.75% | vulnerability reproduction pass@1; maximum reasoning effort | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 62.1% ◦ | resolution rate; Codex; reasoning effort max; ± 2.3% 95% CI | [tbench.ai](https://www.tbench.ai/leaderboard), Nov 17, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [PostTrainBench](../domains/autonomy.md#open-ended-ai-research) | 43.49% ◦ | average; gpt-6.2-astra_max; Scaffold: Codex CLI | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Games & Simulations

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chess Puzzles](../domains/games.md#puzzles) | 78% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |
| [SpireClimb](../domains/games.md#video-games) | 41.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ARC-AGI-1](../domains/reasoning.md#abstract-reasoning) | 98.5% ◦ | score; max effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [ARC-AGI-2](../domains/reasoning.md#abstract-reasoning) | 95.833% ◦ | score; xhigh effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [SimpleBench](../domains/reasoning.md#general-and-commonsense-reasoning) | 79.2% ◦ | AVG@5 score; pro max mode | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [FrontierMath Erdős](../domains/math.md#formal-proofs-in-lean) | 10.294% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 28, 2026 |
| [OTIS Mock AIME](../domains/math.md#competition-final-answers) | 100% ◦ | accuracy (OTIS Mock AIME 2024-2025); max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |

## Factuality & Hallucination

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SimpleQA Verified](../domains/factuality.md#short-form-recall-and-abstention) | 78.5% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |

## Embodied & Spatial Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Blueprint-Bench 2](../domains/embodied.md#spatial-reasoning-on-images) | 61.388% ◦ | score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [Furniture Assembly Benchmark](../domains/embodied.md#spatial-reasoning-on-images) | 89.167% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| AAV capsid packaging prediction | 0.5931 correlation | mean Spearman rank correlation | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Coronavirus-ACE2 cell-entry screen | 0.4352 score | median composite score | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| DTBench | 97.6% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| EBR-bench | 92.381% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |
| EUREKA-Bench | 100.33 points | predictive performance | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| ExploitBench Internal Port (June-August 2026) | 53.5% | mean arbitrary code execution rate across V8 and Chrome | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| ExploitBench V8 | 100% | mean capability credit (five attempts per vulnerability) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| FrontierMath Tier 4 v2 (Private) | 100% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |
| FrontierMath Tiers 1-3 v2 (Private) | 92.632% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |
| Internal Research Debugging | 81.85% | mean rubric score | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| KernelGen 1P | 76.92% | mean rubric score | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| LMCA | 62.09% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| MentalHealthBench | 53.3% | overall score; maximum reasoning effort; 4 responses averaged over 1,215 conversations | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| MLE-Bench Revised | 96.06 percentile | mean reference percentile | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Multi-select Virology Troubleshooting | 61.8% | pass@1 (observed) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Mystery Game Puzzles | 95% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Oct 27, 2026 |
| NanoGPT (training speedrun) | 42.87% | mean share of baseline training time saved | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| PostTrainBench Lite | 74.79% | mean share of performance gap closed | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Sequitur Research: Lab Automation | 74.5 points | mean phase-execution score (/100) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| SHP2 protein function prediction | 0.4604 R2 | mean of median R2 across three assays | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| SpireClimb (Slay the Spire 1, A20 Heart) | 33.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| SpireClimb (Slay the Spire 2, A10) | 49.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/gpt-6-2-astra.json`](../data/scores/gpt-6-2-astra.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
