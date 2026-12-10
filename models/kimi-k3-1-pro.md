# Kimi K3.1 Pro

Moonshot AI · released Nov 2, 2026 · [model card](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · the lab's flagship

61 scores: 38 reported by Moonshot AI, 23 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=kimi-k3-1-pro)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [APEX-Agents](../domains/professional.md#cross-occupation-expert-work) | 69.4% | score as printed in model card table; cited from the official Mercor leaderboard | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [APEX-Agents](../domains/professional.md#cross-occupation-expert-work) | 65.5% ◦ | Pass@1 | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 34.6% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; no tools; strict pass rate among fully scored responses | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 46.6% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GDPval-AA](../domains/professional.md#cross-occupation-expert-work) | 1846 Elo | Elo score; cited from Artificial Analysis; v2.1 | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [OfficeQA Pro](../domains/professional.md#documents-spreadsheets-and-data) | 67.4% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code, PDF corpus as page images | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [OfficeQA Pro V2](../domains/professional.md#documents-spreadsheets-and-data) | 64.4% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code, PDF corpus as page images | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Science & Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [BioMysteryBench](../domains/science.md#biology-and-life-sciences) | 80.6% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Kimi Code harness; judge Kimi K3 | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [CritPt](../domains/science.md#physics) | 24.571% ◦ | accuracy | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 94.2% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95 | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [GPQA Diamond](../domains/science.md#cross-discipline-qa-and-suites) | 94.192% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| [SciCode](../domains/science.md#literature-and-research-coding) | 60.764% ◦ | score | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ALE-Bench](../domains/coding.md#code-generation-and-competitions) | 1932.75 rating ◦ | performance rating; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| [BenchCAD](../domains/coding.md#code-generation-and-competitions) | 92.7% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; with tools (Claude Code), 1,000-case subset of Vision2Code | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [DeepSWE](../domains/coding.md#repository-issues-and-features) | 75.5% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code harness; v1.1 | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [MirrorCode](../domains/coding.md#building-apps-sites-and-programs) | 43.333% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 17, 2026 |
| [ProgramBench](../domains/coding.md#building-apps-sites-and-programs) | 31.5% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code; binary score (task=1 if ProgramBench score >=95%) | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Cybersecurity

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [ExploitBench](../domains/security.md#vulnerability-reproduction-and-exploitation) | 74.7% | score as printed in model card table; 300-turn budget, official harness; pass@5 maximum-capability score | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [ExploitGym](../domains/security.md#vulnerability-reproduction-and-exploitation) | 20.7% | score as printed in model card table; Kimi Code, six-hour wall-clock budget per task | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Computer Use & Terminal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Terminal-Bench 4.0](../domains/computer-use.md#terminal-and-shell) | 65.7% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code harness | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [Terminal-Bench 4.1](../domains/computer-use.md#terminal-and-shell) | 59.7% ◦ | resolution rate; Claude Code; reasoning effort max; ± 4.2% 95% CI | [tbench.ai](https://www.tbench.ai/leaderboard), Oct 24, 2026 |
| [Terminal-Bench-Science](../domains/computer-use.md#terminal-and-shell) | 38.1% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code harness; version 0.1 | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Web Browsing & Deep Research

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [BrowseComp](../domains/web.md#agentic-search) | 92.1% | score as printed in model card table; context compaction at 200K tokens, 500-step max, temperature 1.0, top-p 1.0 | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Long-horizon & AI R&D

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [PostTrainBench](../domains/autonomy.md#open-ended-ai-research) | 36.5% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; v1.2, Claude Code, H20 GPUs, internal run | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [WeirdML v3](../domains/autonomy.md#ml-engineering) | 9.89% ◦ | score; kimi-k3.1-pro_xhigh; Agent: kimi_code; Reasoning effort: xhigh | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## General Agents

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Agents' Last Exam](../domains/general-agents.md#general-assistants) | 43.2% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; ALL tasks, Kimi Code harness | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Games & Simulations

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Chess Puzzles](../domains/games.md#puzzles) | 45% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| [SpireClimb](../domains/games.md#video-games) | 0% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 13, 2026 |

## Knowledge & Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HLE-Diamond](../domains/reasoning.md#expert-knowledge-exams) | 39.4% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; 1,000-question Diamond subset | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [Humanity's Last Exam (HLE)](../domains/reasoning.md#expert-knowledge-exams) | 51.1% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; no tools (HLE-Full, 2,500 questions) | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Math

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [OTIS Mock AIME](../domains/math.md#competition-final-answers) | 100% ◦ | accuracy (OTIS Mock AIME 2024-2025); max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| [ProofBench](../domains/math.md#proof-grading-and-verification) | 91% ◦ | accuracy | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |

## Factuality & Hallucination

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [SimpleQA Verified](../domains/factuality.md#short-form-recall-and-abstention) | 62.2% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |

## Long Context & Memory

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HANDBOOK.md](../domains/long-context.md#agent-memory-and-context) | 44.6% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; official OpenHands-based harness, early open-source v1 tasks | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Multimodal

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [BabyVision](../domains/multimodal.md#visual-reasoning-and-puzzles) | 95.4% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; with python, avg of 4 runs | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [Chartography](../domains/multimodal.md#documents-charts-and-ocr) | 90.2% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; with python, avg of 5 runs | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [CharXiv](../domains/multimodal.md#documents-charts-and-ocr) | 89% | reasoning questions accuracy; reasoning effort max, temperature 1.0, top-p 0.95; no tools | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [MMMU-Pro](../domains/multimodal.md#general-image-understanding) | 84.1% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; no tools | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| [ZeroBench](../domains/multimodal.md#visual-reasoning-and-puzzles) | 29.8% | avg@5 accuracy, main set; reasoning effort max, temperature 1.0, top-p 0.95; no tools | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

## Embodied & Spatial Reasoning

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Furniture Assembly Benchmark](../domains/embodied.md#spatial-reasoning-on-images) | 55.833% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| AA-Briefcase v1.1 | 1678 Elo | Elo score; cited from Artificial Analysis | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| AutomationBench-AA | 73.3% | score as printed in model card table; cited from Artificial Analysis | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| Business Operation (Internal) | 37.8% | score as printed in model card table; internal benchmark | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| DECK-Arena (Internal) | 1456 Elo | Elo score; internal benchmark | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| Design Bench (Internal) | 957 Elo | Elo score; internal benchmark | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| DTBench | 93.33% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| EBR-bench | 37.143% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 13, 2026 |
| Frontier Finance | 58.6% | score as printed in model card table; official Finance Agent v2 harness | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| FrontierMath Tier 4 v2 (Private) | 65.854% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| FrontierMath Tiers 1-3 v2 (Private) | 78.246% ◦ | accuracy; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| Harvey Legal Agent | 23.7% | score as printed in model card table; 1,251 public tasks, Artificial Analysis Stirrup harness; all-pass rate | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| Kimi Code Bench 2.0 (Internal) | 77.1% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code; internal benchmark | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| Kimi Code Bench 3.0 Long-horizon (Internal) | 61.2% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code; internal benchmark | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| LMCA | 57.61% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Dec 10, 2026 |
| Mystery Game Puzzles | 42% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 6, 2026 |
| OSWorld 2.1 | 79.6% | score as printed in model card table; Kimi Agent harness, official OSWorld v2 repo | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| PerceptionBench | 68.3% | score as printed in model card table; in-house atomic visual perception benchmark | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| SpireClimb (Slay the Spire 1, A20 Heart) | 0% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 13, 2026 |
| SpireClimb (Slay the Spire 2, A10) | 0% ◦ | score; max effort | [epoch.ai](https://epoch.ai/benchmarks), Nov 13, 2026 |
| SWE Marathon v1.1 | 51.7% | score as printed in model card table; reasoning effort max, temperature 1.0, top-p 0.95; Claude Code | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |
| xdev-bench-hard (Internal) | 81% | score as printed in model card table; Kimi Code, pass@3 over a random subset; internal benchmark | [Moonshot AI](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), Nov 2, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/kimi-k3-1-pro.json`](../data/scores/kimi-k3-1-pro.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
