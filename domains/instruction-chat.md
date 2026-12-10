# Instruction Following & Chat

Following explicit instructions, and conversation quality judged by models or people.

21 benchmarks (17 open, 1 partial, 3 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=instruction-chat)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Complex and system instructions](#complex-and-system-instructions) (6) · [Multi-turn and personalization](#multi-turn-and-personalization) (6) · [Chat quality and style](#chat-quality-and-style) (4) · [Verifiable constraints](#verifiable-constraints) (3) · [Judges and reward models](#judges-and-reward-models) (2)

## Complex and system instructions

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **ComplexConstraints**<br><sub>🟢 open<br>Surge AI (company) · 75 prompts</sub> | Jun&nbsp;3,&nbsp;2026 | Professional prompts with interdependent conditional, implicit and planning constraints; an LLM judge scores responses against 1,559 expert rubric items. | [paper](https://arxiv.org/abs/2606.09118) · [code](https://github.com/surge-ai/complex-constraints) · [data](https://huggingface.co/datasets/surgeai/ComplexConstraints-v1.1) · [site](https://surgehq.ai/benchmarks/complex-constraints) |
| **MOSAIC**<br><sub>🟢 open<br>Capital One (company)</sub> | Jan&nbsp;26,&nbsp;2026 | Dynamically generated prompts with up to 20 application-style constraints isolate compliance by constraint type, number and position. | [paper](https://arxiv.org/abs/2601.18554) · [code](https://github.com/CapitalOne-Research/llm-instruction-following-compliance) |
| **AdvancedIF**<br><sub>🟢 open<br>Meta Superintelligence Labs; Princeton University (AI lab) · 1,600+ prompts</sub> | Nov&nbsp;13,&nbsp;2025 | Expert-written complex, multi-turn and system-prompt instructions, each graded against human-written rubrics by an LLM judge. | [paper](https://arxiv.org/abs/2511.10507) · [code](https://github.com/facebookresearch/AdvancedIF) · [data](https://huggingface.co/datasets/facebook/AdvancedIF) |
| **AgentIF**<br><sub>🟢 open<br>Tsinghua University; Zhipu AI (academia) · 707 instructions</sub> | May&nbsp;22,&nbsp;2025 | Long agentic system prompts from real applications carry many constraints; code checks and LLM judges score constraint- and instruction-level success. | [paper](https://arxiv.org/abs/2505.16944) · [code](https://github.com/THU-KEG/AgentIF) · [data](https://huggingface.co/datasets/THU-KEG/AgentIF) |
| **WildIFEval**<br><sub>🟢 open<br>Hebrew University of Jerusalem; IBM Research (academia) · 12,000 instructions</sub> | Mar&nbsp;9,&nbsp;2025 | Real user instructions with naturally occurring multiple constraints; each constraint is judged separately to score compliance. | [paper](https://arxiv.org/abs/2503.06573) · [code](https://github.com/gililior/wild-if-eval-code) · [data](https://huggingface.co/datasets/gililior/wild-if-eval) |
| **IHEval**<br><sub>🟢 open<br>University of Notre Dame; Amazon (academia) · 3,538 examples</sub> | Feb&nbsp;12,&nbsp;2025 | Tests whether models give priority to system over user over tool instructions when they align or conflict, across rule following and task execution. | [paper](https://arxiv.org/abs/2502.08745) · [code](https://github.com/ytyz1307zzh/IHEval) · [data](https://huggingface.co/datasets/zhihz0535/IHEval) |

## Multi-turn and personalization

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **ComplexIF**<br><sub>🟢 open<br>New York University; George Washington University (academia)</sub> | Nov&nbsp;22,&nbsp;2026 | Multi-turn conversations add constraints across turns; a verifiable split is checked by programs and a rubric split by an LLM judge. | [paper](https://arxiv.org/abs/2611.29775) · [code](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) |
| **Lost in Conversation**<br><sub>🟢 open<br>Microsoft Research; Salesforce Research (AI lab)</sub> | May&nbsp;9,&nbsp;2025 | Fully specified tasks are split into shards revealed over simulated turns; score drops versus single-turn versions measure lost aptitude and reliability. | [paper](https://arxiv.org/abs/2505.06120) · [code](https://github.com/microsoft/lost_in_conversation) |
| **PersonaMem**<br><sub>🟢 open<br>University of Pennsylvania; Microsoft (academia)</sub> | Apr&nbsp;19,&nbsp;2025 | Long multi-session user histories with evolving traits; models answer multiple-choice questions requiring the user's current profile and preferences. | [paper](https://arxiv.org/abs/2504.14225) · [code](https://github.com/bowen-upenn/PersonaMem) · [data](https://huggingface.co/datasets/bowen-upenn/PersonaMem-v2) |
| **StructFlowBench**<br><sub>🟢 open<br>Jilin University (academia)</sub> | Feb&nbsp;20,&nbsp;2025 | Multi-turn dialogues annotated with structural flows such as follow-up, refinement and recall; judges check constraint and structure adherence. | [paper](https://arxiv.org/abs/2502.14494) · [code](https://github.com/MLGroupJLU/StructFlowBench) · [data](https://huggingface.co/datasets/Jinnan/StructFlowBench) |
| **PrefEval**<br><sub>🟢 open<br>UCLA; Amazon (academia) · 3,000 preference-query pairs</sub> | Feb&nbsp;13,&nbsp;2025 | Users state preferences early in long conversations; later answers are judged on whether they still honor those preferences. | [paper](https://arxiv.org/abs/2502.09597) · [code](https://github.com/amazon-science/PrefEval) · [data](https://huggingface.co/datasets/siyanzhao/prefeval_explicit) |
| **MultiChallenge** ★<br><sub>🟢 open<br>Scale AI (company) · 273 conversations</sub> | Jan&nbsp;29,&nbsp;2025 | Realistic multi-turn conversations test instruction retention, user-information recall, versioned editing and self-coherence; rubric-guided LLM judging gives pass rates. | [paper](https://arxiv.org/abs/2501.17399) · [code](https://github.com/ekwinox117/multi-challenge) · [data](https://huggingface.co/datasets/nmayorga7/multichallenge) · [site](https://labs.scale.com/leaderboard/multichallenge) |

## Chat quality and style

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **AA-PersonalityBench** ★<br><sub>🟡 partial<br>Artificial Analysis (company) · 900</sub> | Oct&nbsp;19,&nbsp;2026 | Model answers prompts probing 30 traits; LLM judges compare blinded answer pairs per trait, fitted to Elo; measures style, not correctness. | [site](https://artificialanalysis.ai/evaluations/aa-personalitybench) |
| **Antidote**<br><sub>🔒 closed<br>Surge AI (company)</sub> | May&nbsp;21,&nbsp;2026 | Everyday conversations from raters' own experience; doctors, lawyers and engineers check substance, accuracy and candor, reported as Elo scores. | [site](https://surgehq.ai/benchmarks/antidote) |
| **NC-Bench (Natural Conversation Benchmarks)**<br><sub>🟢 open<br>IBM Research (AI lab)</sub> | Jan&nbsp;2026 | Measures how well LLMs handle natural human conversation patterns; responses scored per conversational test. | [code](https://github.com/IBM/nc-bench) |
| **Arena-Hard v2.0**<br><sub>🟢 open<br>LMArena (company) · 750 prompts</sub> | Apr&nbsp;20,&nbsp;2025 | Updated Arena-Hard-Auto with harder fresh prompts plus a creative-writing set; stronger LLM judges compare answers pairwise against a baseline model. | [code](https://github.com/Arena-OSS/arena-hard-auto) |

## Verifiable constraints

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **PLAIDEval**<br><sub>🔒 closed<br>IBM Research (AI lab) · 1,450 items</sub> | Dec&nbsp;3,&nbsp;2026 | Synthetic instruction-following items spanning base, reasoning, in-context, agentic and unsolvable splits, each scored by generated verifiers. | [paper](https://arxiv.org/abs/2612.06258) |
| **Inverse IFEval**<br><sub>🟢 open<br>ByteDance Seed; M-A-P (AI lab)</sub> | Sep&nbsp;4,&nbsp;2025 | Instructions deliberately contradict habits learned in fine-tuning, such as asking for wrong answers or no formatting; judged for counter-intuitive compliance. | [paper](https://arxiv.org/abs/2509.04292) · [data](https://huggingface.co/datasets/m-a-p/Inverse_IFEval) |
| **IFBench** ★<br><sub>🟢 open<br>Allen Institute for AI; University of Washington (nonprofit) · 58 constraints</sub> | Jul&nbsp;3,&nbsp;2025 | Follow out-of-distribution verifiable output constraints unlike IFEval's; each constraint is checked by a verification function to test generalization. | [paper](https://arxiv.org/abs/2507.02833) · [code](https://github.com/allenai/IFBench) · [data](https://huggingface.co/datasets/allenai/IFBench_test) |

## Judges and reward models

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **RubricEval**<br><sub>🔒 closed<br>Fudan University; Ant Group (academia) · 3,486 instances</sub> | Mar&nbsp;26,&nbsp;2026 | Meta-evaluates LLM judges on rubric-level verdicts for instruction-following responses, with easy and hard subsets scored by judge accuracy. | [paper](https://arxiv.org/abs/2603.25133) |
| **RewardBench 2**<br><sub>🟢 open<br>Allen Institute for AI (nonprofit) · 1,865 prompts</sub> | Jun&nbsp;2,&nbsp;2025 | Best-of-four format where reward models must pick the correct completion across factuality, precise instruction following, math, safety, focus and ties. | [paper](https://arxiv.org/abs/2506.01937) · [code](https://github.com/allenai/reward-bench) · [data](https://huggingface.co/datasets/allenai/reward-bench-2) |
