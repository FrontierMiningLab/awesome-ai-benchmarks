# Gemini 4 Hydrogen

Google DeepMind · released Nov 12, 2026 · [model card](https://deepmind.google/models/model-cards/gemini-4-hydrogen/)

10 scores: 10 reported by Google DeepMind, 0 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=gemini-4-hydrogen)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [MKA (Multimodal Knowledge Agent)](../domains/professional.md#documents-spreadsheets-and-data) | 53.4% | Climb WSR accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; self-computed | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SWE-sweep](../domains/coding.md#repository-issues-and-features) | 13.5% | subtask-weighted reward; All Gemini scores pass@1, Gemini API highest thinking setting; Antigravity-CLI (agy) v1.4.8 harness, self-computed, safety filters on | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 57% | cheating-adjusted accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; self-computed, mini-swe-agent vision harness, avg of 5 attempts, high effort | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |
| [Terminal-Bench-Science](../domains/computer-use.md#terminal-and-shell) | 51.4% | average reward; All Gemini scores pass@1, Gemini API highest thinking setting; v0.1, self-computed, mini-swe-agent vision harness, avg of 5 attempts | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

## Tool Use & MCP

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AutomationBench](../domains/tool-use.md#enterprise-workflows-and-apis) | 76.1% | score; All Gemini scores pass@1, Gemini API highest thinking setting; printed as AutomationBench-AA; Artificial Analysis leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Vending-Bench 2](../domains/autonomy.md#running-a-business) | 14549 $ | bank balance; All Gemini scores pass@1, Gemini API highest thinking setting; Andon Labs official public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

## General Agents

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Agents' Last Exam](../domains/general-agents.md#general-assistants) | 71.6% | averaged rubric score; All Gemini scores pass@1, Gemini API highest thinking setting; v1.1, 122 tasks, Antigravity-CLI (agy) v1.4.8, 5-hour window, safety filters on | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HLE-Diamond](../domains/reasoning.md#expert-knowledge-exams) | 58.8% | accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; Artificial Analysis leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

## Multimodal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chartography](../domains/multimodal.md#documents-charts-and-ocr) | 66.6% | accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; self-computed, no tools, Surge public leaderboard method | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| OSWorld 2.1 | 77.6% | partial score, offline subset; All Gemini scores pass@1, Gemini API highest thinking setting; 82-task offline subset, max of 3 runs, single attempt per run | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf), Nov 12, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/gemini-4-hydrogen.json`](../data/scores/gemini-4-hydrogen.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
