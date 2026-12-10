# Gemini 4 Carbon

Google DeepMind · released Nov 10, 2026 · [model card](https://deepmind.google/models/model-cards/gemini-4-carbon/) · the lab's flagship

17 scores: 17 reported by Google DeepMind, 0 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=gemini-4-carbon)

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SWE-sweep](../domains/coding.md#repository-issues-and-features) | 9.6% | subtask-weighted reward; All Gemini scores pass@1, Gemini API highest thinking setting; self-computed, mini-swe-agent harness | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Cybersecurity

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [CWE-Bench](../domains/security.md#secure-code-and-patching) | 71% | programmatic pass@1; All Gemini scores pass@1, Gemini API highest thinking setting; CWE-bench v1, Collinear AI leaderboard evaluated with Artificial Analysis; via Fairwind Program | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |
| [ExploitGym](../domains/security.md#vulnerability-reproduction-and-exploitation) | 54.8% | success rate; All Gemini scores pass@1, Gemini API highest thinking setting; single attempt, Antigravity harness, no internet, mitigations off, default 6h timeout; via Fairwind Program | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |
| [SEC-bench Pro](../domains/security.md#vulnerability-reproduction-and-exploitation) | 88.2% | Pass@1; All Gemini scores pass@1, Gemini API highest thinking setting; 183-task May 2026 JavaScript engine split, avg of 3 attempts, Antigravity harness; via Fairwind Program | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench-Science](../domains/computer-use.md#terminal-and-shell) | 64.8% | score; All Gemini scores pass@1, Gemini API highest thinking setting; v0.1 (AA), sourced from Artificial Analysis | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Tool Use & MCP

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AutomationBench](../domains/tool-use.md#enterprise-workflows-and-apis) | 53.9% | score; All Gemini scores pass@1, Gemini API highest thinking setting; Zapier private set, official public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Vending-Bench 2](../domains/autonomy.md#running-a-business) | 16484 $ | bank balance; All Gemini scores pass@1, Gemini API highest thinking setting; Andon Labs official public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## General Agents

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Agents' Last Exam](../domains/general-agents.md#general-assistants) | 77.4% | averaged rubric score; All Gemini scores pass@1, Gemini API highest thinking setting; v1.1, 122 tasks, ALE-Claw harness, 5-hour window, safety filters on | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Riemann-Bench](../domains/math.md#research-level-problems) | 80% | score; All Gemini scores pass@1, Gemini API highest thinking setting; Surge official public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Long Context & Memory

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Graphwalks](../domains/long-context.md#reasoning-over-long-inputs) | 96.2% | BFS F1; All Gemini scores pass@1, Gemini API highest thinking setting; self-computed, 256k to 1M subset (200 problems) | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Multimodal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chartography](../domains/multimodal.md#documents-charts-and-ocr) | 72.5% | accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; no tools, Surge public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Embodied & Spatial Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Blueprint-Bench 2](../domains/embodied.md#spatial-reasoning-on-images) | 58.6% | similarity score; All Gemini scores pass@1, Gemini API highest thinking setting; Andon Labs official public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Indexes & Leaderboards

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Artificial Analysis Intelligence Index](../domains/leaderboards.md#general-capability-indexes) | 59 points | AA Index v5.0 score; All Gemini scores pass@1, Gemini API highest thinking setting; with tools; sourced from Artificial Analysis | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |
| [Vals AI (Vals Index)](../domains/leaderboards.md#work-and-agent-indexes) | 70.4% | Vals Index v2.2; All Gemini scores pass@1, Gemini API highest thinking setting; sourced from Vals AI | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| FrontierSWE v2 | 61.2% | score; All Gemini scores pass@1, Gemini API highest thinking setting; Proximal official public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |
| OSWorld 2.1 | 81.5% | partial score, offline subset; All Gemini scores pass@1, Gemini API highest thinking setting; 82-task offline subset, max of 3 runs, single attempt per run, max 500 steps, Gemini CUA harness | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |
| Terminal-Bench 4.0 (AA) | 65.2% | accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; sourced from Artificial Analysis | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf), Nov 10, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/gemini-4-carbon.json`](../data/scores/gemini-4-carbon.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
