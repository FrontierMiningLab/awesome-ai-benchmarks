# GPT-6.2 Sol

OpenAI · released Nov 17, 2026 · [model card](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

40 scores: 16 reported by OpenAI, 24 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=gpt-6-2-sol)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [APEX-Agents](../domains/professional.md#cross-occupation-expert-work) | 66.6% ◦ | Pass@1; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 48.8% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Medicine & Health

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HealthBench Professional](../domains/medicine.md#consultations-and-health-chat) | 65.9 points | length-adjusted score (0-100) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 96% | accuracy; no tools | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 96.212% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AA-3D](../domains/coding.md#building-apps-sites-and-programs) | 1259 Elo | blinded human-preference Elo; same-prompt blinded comparisons | [OpenAI](https://openai.com/index/introducing-gpt-6-2-astra-sol/), Nov 17, 2026 |
| [ALE-Bench](../domains/coding.md#code-generation-and-competitions) | 3036.03 rating ◦ | performance rating; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [MirrorCode](../domains/coding.md#building-apps-sites-and-programs) | 70% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |

## Cybersecurity

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SEC-bench Pro](../domains/security.md#vulnerability-reproduction-and-exploitation) | 88.34% | vulnerability reproduction pass@1; maximum reasoning effort | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 61.5% ◦ | resolution rate; Codex; reasoning effort max; ± 2.8% 95% CI | [tbench.ai](https://www.tbench.ai/leaderboard), Nov 17, 2026 |

## Games & Simulations

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chess Puzzles](../domains/games.md#puzzles) | 78% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |
| [SpireClimb](../domains/games.md#video-games) | 19.833% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ARC-AGI-1](../domains/reasoning.md#abstract-reasoning) | 97.5% ◦ | score; max effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [ARC-AGI-2](../domains/reasoning.md#abstract-reasoning) | 85.833% ◦ | score; xhigh effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [SimpleBench](../domains/reasoning.md#general-and-commonsense-reasoning) | 69.9% ◦ | AVG@5 score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [FrontierMath Erdős](../domains/math.md#formal-proofs-in-lean) | 11.765% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |
| [OTIS Mock AIME](../domains/math.md#competition-final-answers) | 100% ◦ | accuracy (OTIS Mock AIME 2024-2025); max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |

## Factuality & Hallucination

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SimpleQA Verified](../domains/factuality.md#short-form-recall-and-abstention) | 70.8% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |

## Embodied & Spatial Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Blueprint-Bench 2](../domains/embodied.md#spatial-reasoning-on-images) | 57.05% ◦ | score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [Furniture Assembly Benchmark](../domains/embodied.md#spatial-reasoning-on-images) | 90.833% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| AAV capsid packaging prediction | 0.5736 correlation | mean Spearman rank correlation | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Coronavirus-ACE2 cell-entry screen | 0.4405 score | median composite score | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| DTBench | 97.33% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| EBR-bench | 67.619% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |
| ExploitBench Internal Port (June-August 2026) | 50.5% | mean arbitrary code execution rate across V8 and Chrome | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| ExploitBench V8 | 100% | mean capability credit (five attempts per vulnerability) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| FrontierMath Tier 4 v2 (Private) | 95.122% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |
| FrontierMath Tiers 1-3 v2 (Private) | 92.632% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |
| Internal Research Debugging | 74.66% | mean rubric score | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| KernelGen 1P | 74.71% | mean rubric score | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| LMCA | 57.04% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| MentalHealthBench | 50.9% | overall score; maximum reasoning effort; 4 responses averaged over 1,215 conversations | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| MLE-Bench Revised | 91.38 percentile | mean reference percentile | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Multi-select Virology Troubleshooting | 55.4% | pass@1 (observed) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Mystery Game Puzzles | 93% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |
| NanoGPT (training speedrun) | 14.59% | mean share of baseline training time saved | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| PostTrainBench Lite | 44.89% | mean share of performance gap closed | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| SHP2 protein function prediction | 0.3957 R2 | mean of median R2 across three assays | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| SpireClimb (Slay the Spire 1, A20 Heart) | 18.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |
| SpireClimb (Slay the Spire 2, A10) | 21.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 27, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/gpt-6-2-sol.json`](../data/scores/gpt-6-2-sol.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
