# Gemini 4 Neon

Google DeepMind · released Nov 18, 2026 · [model card](https://deepmind.google/models/model-cards/gemini-4-neon/)

46 scores: 19 reported by Google DeepMind, 27 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=gemini-4-neon)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [APEX-Agents](../domains/professional.md#cross-occupation-expert-work) | 82.9% ◦ | Pass@1; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 53.4% ◦ | score; high effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [MKA (Multimodal Knowledge Agent)](../domains/professional.md#documents-spreadsheets-and-data) | 56.5% | Climb WSR; All Gemini scores pass@1, Gemini API highest thinking setting; sourced from Artificial Analysis leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 96.275% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ALE-Bench](../domains/coding.md#code-generation-and-competitions) | 2571.62 rating ◦ | performance rating; high effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [CursorBench](../domains/coding.md#repository-issues-and-features) | 65.4% ◦ | score; gemini-4-neon_xhigh; Reasoning level: Extra High | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [FrontierCode](../domains/coding.md#repository-issues-and-features) | 46.2% | main score; All Gemini scores pass@1, Gemini API highest thinking setting; v2.0, official public leaderboard, high thinking | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |
| [FrontierSWE](../domains/coding.md#building-apps-sites-and-programs) | 62.428% ◦ | score (Mean@5); gemini-4-neon_unknown; Harness: proximus | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [MirrorCode](../domains/coding.md#building-apps-sites-and-programs) | 61.111% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |
| [SWE-sweep](../domains/coding.md#repository-issues-and-features) | 39% | subtask-weighted reward; All Gemini scores pass@1, Gemini API highest thinking setting; provider harness (Antigravity-CLI v1.5.9), self-computed | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Cybersecurity

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SEC-bench Pro](../domains/security.md#vulnerability-reproduction-and-exploitation) | 90.5% | Pass@1; All Gemini scores pass@1, Gemini API highest thinking setting; 183-task May 2026 JavaScript engine split, avg of 3 attempts, Antigravity harness | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 65.2% | cheating-adjusted accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; Antigravity-CLI harness v1.5.9, sourced from Artificial Analysis | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 61.2% ◦ | resolution rate; Antigravity CLI; reasoning effort xhigh; ± 2.8% 95% CI | [tbench.ai](https://www.tbench.ai/leaderboard), Nov 18, 2026 |
| [Terminal-Bench-Science](../domains/computer-use.md#terminal-and-shell) | 70.5% | average reward; All Gemini scores pass@1, Gemini API highest thinking setting; v0.1, self-computed, mini-swe-agent vision harness, avg of 5 attempts per task | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Tool Use & MCP

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [AutomationBench](../domains/tool-use.md#enterprise-workflows-and-apis) | 56.3% | score; All Gemini scores pass@1, Gemini API highest thinking setting; official public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [PostTrainBench](../domains/autonomy.md#open-ended-ai-research) | 40.61% ◦ | average; gemini-4-neon_xhigh; Scaffold: OpenCode | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [Vending-Bench 2](../domains/autonomy.md#running-a-business) | 16843.41 USD ◦ | final money balance | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## General Agents

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Agents' Last Exam](../domains/general-agents.md#general-assistants) | 75.8% | averaged rubric score; All Gemini scores pass@1, Gemini API highest thinking setting; v1.1, 122 tasks, Antigravity-CLI v1.4.8, 5-hour window, safety filters on | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Games & Simulations

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chess Puzzles](../domains/games.md#puzzles) | 83% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |
| [SpireClimb](../domains/games.md#video-games) | 51.167% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 23, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ARC-AGI-1](../domains/reasoning.md#abstract-reasoning) | 98.5% ◦ | score; medium effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [ARC-AGI-2](../domains/reasoning.md#abstract-reasoning) | 93.75% ◦ | score; medium effort | [arcprize.org](https://arcprize.org/leaderboard), Dec 10, 2026 |
| [HLE-Diamond](../domains/reasoning.md#expert-knowledge-exams) | 71.3% | accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; Artificial Analysis leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |
| [SimpleBench](../domains/reasoning.md#general-and-commonsense-reasoning) | 94.4% ◦ | AVG@5 score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [FrontierMath Erdős](../domains/math.md#formal-proofs-in-lean) | 7.353% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 20, 2026 |
| [OTIS Mock AIME](../domains/math.md#competition-final-answers) | 100% ◦ | accuracy (OTIS Mock AIME 2024-2025); xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |
| [Riemann-Bench](../domains/math.md#research-level-problems) | 84% | score; All Gemini scores pass@1, Gemini API highest thinking setting; official public leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Factuality & Hallucination

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SimpleQA Verified](../domains/factuality.md#short-form-recall-and-abstention) | 75.2% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |

## Long Context & Memory

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Graphwalks](../domains/long-context.md#reasoning-over-long-inputs) | 95.2% | BFS F1; All Gemini scores pass@1, Gemini API highest thinking setting; self-computed, 256k to 1M subset (200 problems) | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Multimodal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chartography](../domains/multimodal.md#documents-charts-and-ocr) | 73.5% | accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; self-computed, no tools, Surge public leaderboard method | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |
| [LVBench](../domains/multimodal.md#video-and-audio-visual) | 89% | accuracy; All Gemini scores pass@1, Gemini API highest thinking setting; self-computed, no tools (vision-only), 1 FPS low resolution | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Embodied & Spatial Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Furniture Assembly Benchmark](../domains/embodied.md#spatial-reasoning-on-images) | 89.167% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |

## Indexes & Leaderboards

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Artificial Analysis Intelligence Index](../domains/leaderboards.md#general-capability-indexes) | 61 points | AA Index v5.0.1 score; All Gemini scores pass@1, Gemini API highest thinking setting; sourced from Artificial Analysis | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |
| [Vals AI (Vals Index)](../domains/leaderboards.md#work-and-agent-indexes) | 70.9% | Vals Index v2.2; All Gemini scores pass@1, Gemini API highest thinking setting; sourced from Vals AI | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| CursorBench 4.1 | 65.4% | score; All Gemini scores pass@1, Gemini API highest thinking setting; sourced from Cursor | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |
| CWE-bench v2 | 70.7% | programmatic pass@1; All Gemini scores pass@1, Gemini API highest thinking setting; Collinear AI official leaderboard | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |
| DTBench | 99.19% ◦ | accuracy; high effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| EBR-bench | 98.095% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |
| FrontierMath Tier 4 v2 (Private) | 97.561% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |
| FrontierMath Tiers 1-3 v2 (Private) | 91.228% ◦ | accuracy; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |
| LMCA | 66.54% ◦ | score; high effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| Mystery Game Puzzles | 85% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 19, 2026 |
| SpireClimb (Slay the Spire 1, A20 Heart) | 51.667% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 23, 2026 |
| SpireClimb (Slay the Spire 2, A10) | 50.667% ◦ | score; xhigh effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 23, 2026 |
| SWE-sweep (mini-SWE harness) | 12.8% | subtask-weighted reward; All Gemini scores pass@1, Gemini API highest thinking setting; mini-swe-agent vision harness, self-computed | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |
| WebExploitBench v1.2 | 51.3% | vulnerabilities exploited; All Gemini scores pass@1, Gemini API highest thinking setting; self-evaluated, validated by AgentCyberRange; 15 targets, 277 vulnerabilities | [Google DeepMind](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), Nov 18, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/gemini-4-neon.json`](../data/scores/gemini-4-neon.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
