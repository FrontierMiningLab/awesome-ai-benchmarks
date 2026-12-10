# GPT-6.1 Terra

OpenAI · released Oct 26, 2026 · [model card](https://openai.com/index/introducing-gpt-6-1-terra/)

13 scores: 13 reported by OpenAI, 0 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=gpt-6-1-terra)

## Medicine & Health

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HealthBench Professional](../domains/medicine.md#consultations-and-health-chat) | 62.7 points | length-adjusted score (0-100) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 93.56% | accuracy; no tools | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |

## Cybersecurity

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SEC-bench Pro](../domains/security.md#vulnerability-reproduction-and-exploitation) | 83.3% | vulnerability reproduction pass@1; maximum reasoning effort | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.0](../domains/computer-use.md#terminal-and-shell) | 50.3% | tasks solved; maximum reasoning effort | [OpenAI](https://openai.com/index/introducing-gpt-6-1-terra/), Oct 26, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| ExploitBench Internal Port (June-August 2026) | 24.5% | mean arbitrary code execution rate across V8 and Chrome | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| ExploitBench V8 | 97.1% | mean capability credit (five attempts per vulnerability) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Internal Research Debugging | 76.39% | mean rubric score | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| KernelGen 1P | 45.34% | mean rubric score | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| MentalHealthBench | 55.5% | overall score; maximum reasoning effort; 4 responses averaged over 1,215 conversations | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| MLE-Bench Revised | 86.5 percentile | mean reference percentile | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| Multi-select Virology Troubleshooting | 46.52% | pass@1 (observed) | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| NanoGPT (training speedrun) | 11.53% | mean share of baseline training time saved | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |
| PostTrainBench Lite | 60.54% | mean share of performance gap closed | [OpenAI](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), Nov 17, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/gpt-6-1-terra.json`](../data/scores/gpt-6-1-terra.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
