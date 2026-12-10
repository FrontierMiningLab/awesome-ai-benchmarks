# MiniMax M4

MiniMax · released Dec 3, 2026 · [model card](https://minimax.io/blog/m4) · the lab's flagship

30 scores: 30 reported by MiniMax, 0 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=minimax-m4)

## Finance & Accounting

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [BankerToolBench](../domains/finance.md#banking-deals-and-modeling) | 75.5% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, OpenCode 1.17.18, M3.1-Flash judge | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| [Excel Modeling Benchmark (EMB)](../domains/finance.md#banking-deals-and-modeling) | 72.8% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); evaluated and provided by Vals.ai | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| [Tax Agent Bench](../domains/finance.md#accounting-and-tax) | 44.5% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); evaluated and provided by Vals.ai | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| [Vals Finance Index](../domains/finance.md#indexes-and-verifier-tests) | 63.7% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); evaluated and provided by Vals.ai | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ProgramBench](../domains/coding.md#building-apps-sites-and-programs) | 40% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, OpenCode v2.2.7 | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| [SWE-sweep](../domains/coding.md#repository-issues-and-features) | 3.9% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, mini-swe-agent 2.4.5, four runs per task, scored by bugs resolved | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| [Vibe Code Bench](../domains/coding.md#building-apps-sites-and-programs) | 76.4% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); evaluated by Vals.ai on a private test set | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 56.6% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); competitor scores from Artificial Analysis; M4 internal/AA mini-swe-agent | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| [Terminal-Bench-Science](../domains/computer-use.md#terminal-and-shell) | 42.9% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); official leaderboard configuration varies by model | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [PostTrainBench](../domains/autonomy.md#open-ended-ai-research) | 38.2% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, official v1.2 configuration | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |

## General Agents

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Agent Arena](../domains/general-agents.md#general-assistants) | 1194 Elo | rating as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); overall Agent Arena Index, as of 2026-12-03 | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |

## Indexes & Leaderboards

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Vals AI (Vals Index)](../domains/leaderboards.md#work-and-agent-indexes) | 61.7% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); evaluated and provided by Vals.ai | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| Analog Design Bench | 88.7% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, Claude Code, three runs per task | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| Code Arena (WebDev Overall) | 1725 Elo | rating as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); MiniMax-M4 uses AutoEval; competitor scores based on human votes; as of 2026-12-03 | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| Code++ (Internal) | 50.3% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, 50 tasks x 8 runs, mean pass rate, Claude Code | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| DesignArena (HTML) | 1440 Elo | rating as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); human preference votes, as of 2026-12-03 | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| Finance Agent v2 | 66.7% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); evaluated and provided by Vals.ai | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| Frontier Finance | 64.1% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, LangChain reimplementation of Finance Agent v2, M3.1-Flash judge x3 majority vote | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| FrontierCode-AA 2.0 | 33% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); evaluated by Artificial Analysis using Stirrup | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| FrontierCS 2 (FCI) | 46.6% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); official protocol | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| FrontierRSI v1.1 | 15.8% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); official leaderboard results | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| FrontierSWE v2 | 38.8% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal evaluation | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| GDPx v1.0 | 5.3% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); evaluated and provided by SemiAnalysis | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| NL2Repo-Pro Bench | 44.3% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); tokenwave.ai | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| OSWorld 2.1 | 80% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, Full Set, Claude Code and MiniMax Computer-Use MCP | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| PMPP-Hard | 85.5% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, Claude Code v2.1.126, one run per task | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| Razavi-Bench | 94.3% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); internal, official protocol | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| RSI-Infra Bench | 22.5% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); official evaluation results | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| SWE-Marathon v1.2 | 44% | score as printed in Table 2; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image); scores from abundant.ai | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |
| YC-Bench (Net Worth, USD) | 2900000 USD | mean net worth across seeds 1,2,3; official harness, latest 20 conversation turns retained; Max reasoning effort, temperature 1.0, top-p 0.95; Table 2 of tech report (also in launch blog image) | [MiniMax](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf), Dec 3, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/minimax-m4.json`](../data/scores/minimax-m4.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
