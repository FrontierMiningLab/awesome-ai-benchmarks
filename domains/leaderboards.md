# Indexes & Leaderboards

Indexes, leaderboards and arenas that combine many benchmarks across many models.

29 benchmarks (4 open, 19 partial, 6 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=leaderboards)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Domain-specific indexes](#domain-specific-indexes) (7) · [Leaderboards and evaluation tools](#leaderboards-and-evaluation-tools) (7) · [Work and agent indexes](#work-and-agent-indexes) (6) · [General capability indexes](#general-capability-indexes) (4) · [Human preference arenas](#human-preference-arenas) (3) · [Routers and inference providers](#routers-and-inference-providers) (2)

## Domain-specific indexes

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Artificial Analysis Safety Index** ★<br><sub>🟡 partial<br>Artificial Analysis (company)</sub> | Dec&nbsp;1,&nbsp;2026 | Combines four public safety evaluations with Artificial Analysis's own AA-Safety-Adversarial into one safety score per model. | [site](https://artificialanalysis.ai/methodology/safety-index) |
| **Vals Science Index** ★<br><sub>🟡 partial · 🤖 agent<br>Vals AI (company)</sub> | Oct&nbsp;16,&nbsp;2026 | Averages BioMysteryBench, MysteryMechanism and Terminal-Bench-Science into one agentic science score. | [site](https://www.vals.ai/benchmarks/science_index) |
| **Artificial Analysis Decision Index** ★<br><sub>🟡 partial<br>Artificial Analysis (company)</sub> | Oct&nbsp;13,&nbsp;2026 | Index of six evaluations scoring document decisions, judgment and tool-call choice from answer probabilities, penalising overconfident errors. | [site](https://artificialanalysis.ai/articles/artificial-analysis-decision-index) |
| **Artificial Analysis Cyber Index** ★<br><sub>🟡 partial · 🤖 agent<br>Artificial Analysis (company)</sub> | Sep&nbsp;28,&nbsp;2026 | Equal-weight index of CWE-Bench, DeepsecBench and CyberGym-E2E: agents find, reproduce and patch vulnerabilities in source code. | [site](https://artificialanalysis.ai/articles/artificial-analysis-cyber-index) |
| **Fireworks Specialized Intelligence Index**<br><sub>🔒 closed · 🤖 agent<br>Fireworks AI (company)</sub> | Sep&nbsp;22,&nbsp;2026 | Index running models on partner-contributed domain benchmarks under one serving setup; ranks by win rate per domain section. | [site](https://fireworks.ai/specialized-intelligence-index) |
| **Artificial Analysis Coding Agent Index** ★<br><sub>🟡 partial · 🤖 agent<br>Artificial Analysis (company) · 322</sub> | May&nbsp;2026 | Rates coding agents (harness plus model) by the mean of FrontierCode, Terminal-Bench and SWE-Atlas-QnA scores, three attempts per task. | [site](https://artificialanalysis.ai/agents/coding-agents) |
| **Vals Multimodal Index** ★<br><sub>🟡 partial<br>Vals AI (company)</sub> | Oct&nbsp;29,&nbsp;2025 | GDP-weighted accuracy across finance, coding and education benchmarks involving documents, images and code. | [site](https://www.vals.ai/benchmarks/vals_multimodal_index) |

## Leaderboards and evaluation tools

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **HAL (Holistic Agent Leaderboard)** ★<br><sub>🟢 open · 🤖 agent<br>Princeton University (academia)</sub> | Oct&nbsp;13,&nbsp;2025 | Standardized harness runs agents on many agentic benchmarks across coding, web, science and customer service, reporting accuracy alongside cost. | [paper](https://arxiv.org/abs/2510.11977) · [code](https://github.com/princeton-pli/hal-harness) · [site](https://hal.cs.princeton.edu/) |
| **YourBench**<br><sub>🟢 open<br>Hugging Face (company)</sub> | Apr&nbsp;2,&nbsp;2025 | Generates custom, document-grounded evaluation sets automatically so teams can build fresh, contamination-resistant benchmarks. | [paper](https://arxiv.org/abs/2504.01833) · [code](https://github.com/huggingface/yourbench) |
| **HELM Capabilities**<br><sub>🟢 open<br>Stanford CRFM (academia)</sub> | Mar&nbsp;20,&nbsp;2025 | A HELM leaderboard aggregating a curated set of hard capability benchmarks, such as MMLU-Pro, GPQA, IFEval, WildBench and Omni-MATH. | [code](https://github.com/stanford-crfm/helm) · [site](https://crfm.stanford.edu/helm/capabilities/latest/) |
| **Steel Leaderboards (AI Agent Benchmark Leaderboards)**<br><sub>🟢 open<br>Steel (company)</sub> | Feb&nbsp;2025 | Aggregates published agent scores across 16 browser, computer-use, coding and general-agent benchmarks into open leaderboards. | [code](https://github.com/steel-dev/leaderboard) · [site](https://leaderboard.steel.dev/) |
| **Epoch AI Benchmarking Hub** ★<br><sub>🟡 partial<br>Epoch AI (nonprofit)</sub> | Nov&nbsp;2024 | Runs and collects results of frontier models on many benchmarks, with interactive charts of capability trends over time and compute. | [site](https://epoch.ai/benchmarks) |
| **LiveBench** ★<br><sub>🟡 partial<br>Abacus.AI; New York University; NVIDIA (company)</sub> | Jun&nbsp;12,&nbsp;2024 | Regularly refreshed questions in math, coding, reasoning, data analysis, language and instruction following, scored against objective ground truth. | [paper](https://arxiv.org/abs/2406.19314) · [code](https://github.com/LiveBench/LiveBench) · [site](https://livebench.ai/) |
| **SEAL Leaderboards** ★<br><sub>🟡 partial<br>Scale AI (company)</sub> | May&nbsp;2024 | Expert-built private and public benchmarks covering agents, coding, reasoning, multi-turn chat and safety, evaluated by Scale with leaderboards. | [site](https://scale.com/leaderboard) |

## Work and agent indexes

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **LiveBench 2.0** ★<br><sub>🟡 partial · 🤖 agent<br>LiveBench team (Abacus.AI; New York University) (company)</sub> | Dec&nbsp;1,&nbsp;2026 | Models act as agents in a Linux sandbox on refreshed tasks in coding, browsing, research, design, data analysis and reasoning, each scored by a grader. | [code](https://github.com/LiveBench/LiveBench) · [site](https://livebench.ai) |
| **Digital Work Index**<br><sub>🔒 closed<br>Snorkel AI (company)</sub> | Nov&nbsp;2026 | Composite index ranking models on eight of Snorkel's agentic knowledge-work benchmarks. | [site](https://snorkel.ai/leaderboard/digital-work-index/) |
| **Toloka Arena**<br><sub>🔒 closed · 🤖 agent<br>Toloka (company)</sub> | Nov&nbsp;2026 | Agents complete tasks in private enterprise environments for airlines, banking, logistics and manufacturing; graded by final database state with pass^5. | [site](https://toloka.ai/arena) |
| **Snorkel Digital Work Index**<br><sub>🔒 closed · 🤖 agent<br>Snorkel AI (company)</sub> | Oct&nbsp;1,&nbsp;2026 | Combines pass rates of eight agentic benchmarks (coding, finance, legal, underwriting, manufacturing, RevOps) weighted by the wages of the occupations covered. | [site](https://snorkel.ai/leaderboard/digital-work-index/) |
| **Tuesday@Work Index**<br><sub>🟡 partial<br>Surge AI (company)</sub> | Aug&nbsp;18,&nbsp;2026 | Composite professional-intelligence score combining eight Surge benchmarks (charts, handbooks, writing, constraints, PDFs, enterprise agents, mathematics) into one Tuesday Score. | [site](https://surgehq.ai/benchmarks) |
| **Vals AI (Vals Index)** ★<br><sub>🟡 partial<br>Vals AI (company)</sub> | Oct&nbsp;2025 | Industry benchmarks in finance, law, tax, healthcare and coding, combined into an index of performance on economically relevant tasks. | [site](https://www.vals.ai/benchmarks) |

## General capability indexes

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Artificial Analysis Progress Index** ★<br><sub>🟡 partial<br>Artificial Analysis (company)</sub> | Oct&nbsp;27,&nbsp;2026 | Places language models since 2022 on one capability scale by fitting item response theory to all current and retired AA benchmark results. | [site](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5) |
| **CAIS AI Dashboard**<br><sub>🟡 partial<br>Center for AI Safety (nonprofit)</sub> | Nov&nbsp;2025 | Tracks frontier models on text and vision capability indexes, a risk index and automation measures such as the Remote Labor Index. | [code](https://github.com/centerforaisafety/simple-evals) · [site](https://dashboard.safe.ai/) |
| **Epoch Capabilities Index (ECI)** ★<br><sub>🟡 partial<br>Epoch AI (nonprofit)</sub> | Oct&nbsp;27,&nbsp;2025 | Combines scores from dozens of benchmarks with an item-response model into one capability scale comparable across models and time. | [code](https://github.com/epoch-research/eci-public) · [site](https://epoch.ai/eci) |
| **Artificial Analysis Intelligence Index** ★<br><sub>🟡 partial<br>Artificial Analysis (company)</sub> | Jan&nbsp;2024 | Composite score from independently run reasoning, knowledge, math, coding and agentic benchmarks, reported alongside price, speed and latency. | [site](https://artificialanalysis.ai/) |

## Human preference arenas

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Human Intelligence Index**<br><sub>🔒 closed<br>Intelligence (formerly Design Arena) (company)</sub> | Nov&nbsp;2026 | Combines blind human votes across the site's arenas, weighted by time Americans spend on each capability; score is share preferring a model over Opus 5.5. | [site](https://intelligence.ai/leaderboard) |
| **Arena Expert** ★<br><sub>🟡 partial<br>LMArena (company)</sub> | Nov&nbsp;5,&nbsp;2025 | Arena battles whose prompts an LLM tags as expert-level, plus eight occupational categories, ranked from human pairwise votes. | [data](https://huggingface.co/datasets/lmarena-ai/arena-expert-5k) · [site](https://arena.ai/blog/arena-expert) |
| **Chatbot Arena (LMArena)** ★<br><sub>🟡 partial<br>LMSYS; UC Berkeley; LMArena (nonprofit)</sub> | May&nbsp;3,&nbsp;2023 | Users chat with two anonymous models side by side and vote for the better reply; votes become Bradley-Terry ratings on a public leaderboard. | [paper](https://arxiv.org/abs/2403.04132) · [code](https://github.com/lm-sys/FastChat) · [data](https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k) · [site](https://arena.ai/leaderboard) |

## Routers and inference providers

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Vals Inference Provider Index** ★<br><sub>🔒 closed · 🤖 agent<br>Vals AI (company) · 165</sub> | Oct&nbsp;22,&nbsp;2026 | Runs one open-weight model through different inference providers on agentic finance, coding and legal tasks; compares accuracy, cost, latency and tool-call failures. | [site](https://www.vals.ai/benchmarks/inference_provider) |
| **Vals Router Index** ★<br><sub>🟡 partial · 🤖 agent<br>Vals AI (company)</sub> | Oct&nbsp;14,&nbsp;2026 | Compares model routers with single models on the Vals Index's long agentic finance, coding, legal and tax tasks: accuracy, cost and duration. | [site](https://www.vals.ai/benchmarks/vals_router_index) |
