# Long Context & Memory

Finding and reasoning over information spread across very long inputs, and remembering across sessions.

27 benchmarks (24 open, 2 partial, 1 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=long-context)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Reasoning over long inputs](#reasoning-over-long-inputs) (7) · [Long-term memory](#long-term-memory) (5) · [Retrieval and extraction](#retrieval-and-extraction) (5) · [Agent memory and context](#agent-memory-and-context) (4) · [Learning from context](#learning-from-context) (3) · [Multi-task suites](#multi-task-suites) (3)

## Reasoning over long inputs

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Oolong**<br><sub>🟢 open<br>Carnegie Mellon University (academia)</sub> | Nov&nbsp;4,&nbsp;2025 | Questions that require classifying many chunks of a long input and aggregating results, using synthetic and real transcripts; accuracy. | [paper](https://arxiv.org/abs/2511.02817) · [code](https://github.com/abertsch72/oolong) · [data](https://huggingface.co/datasets/oolongbench/oolong-synth) · [site](https://oolongbench.github.io/) |
| **AA-LCR** ★<br><sub>🟢 open<br>Artificial Analysis (company) · 100 questions</sub> | Aug&nbsp;5,&nbsp;2025 | Questions requiring reasoning across sets of real documents of about 100k tokens, such as reports and legal files; accuracy. | [data](https://huggingface.co/datasets/ArtificialAnalysis/AA-LCR) · [site](https://artificialanalysis.ai/evaluations/artificial-analysis-long-context-reasoning) |
| **Graphwalks** ★<br><sub>🟢 open<br>OpenAI (AI lab)</sub> | Apr&nbsp;14,&nbsp;2025 | Large graphs given as edge lists in context; the model performs breadth-first search or finds parents of nodes; F1. | [data](https://huggingface.co/datasets/openai/graphwalks) · [site](https://openai.com/index/gpt-4-1/) |
| **Fiction.LiveBench** ★<br><sub>🔒 closed<br>Fiction.live (company)</sub> | Feb&nbsp;19,&nbsp;2025 | Comprehension questions on long serialized fiction that track characters' changing knowledge and plot, reported by context length. | [site](https://fiction.live/stories/Fiction-liveBench-Feb-21-2025/oQdzQvKHw8JyXbN87) |
| **GSM-Infinite**<br><sub>🟢 open<br>Carnegie Mellon University; Meta (academia)</sub> | Feb&nbsp;7,&nbsp;2025 | Synthetic grade-school math problems with adjustable reasoning depth and noise padding to very long contexts; accuracy. | [paper](https://arxiv.org/abs/2502.05252) · [code](https://github.com/Infini-AI-Lab/gsm_infinite) |
| **LongReason**<br><sub>🟢 open<br>ByteDance; UC San Diego (AI lab) · 794 questions</sub> | Jan&nbsp;25,&nbsp;2025 | Short reasoning questions expanded with long realistic context so the needed facts are dispersed; multiple-choice accuracy by length. | [paper](https://arxiv.org/abs/2501.15089) · [data](https://huggingface.co/datasets/lz1bytedance/LongReason) |
| **LongProc**<br><sub>🟢 open<br>Princeton University (academia) · 6 tasks</sub> | Jan&nbsp;9,&nbsp;2025 | Procedural tasks that require integrating dispersed information and producing long structured outputs up to 8k tokens; rule-based scores. | [paper](https://arxiv.org/abs/2501.05414) · [code](https://github.com/princeton-pli/LongProc) · [data](https://huggingface.co/datasets/PrincetonPLI/LongProc) |

## Long-term memory

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **RHELM**<br><sub>🟢 open<br>Microsoft (AI lab)</sub> | May&nbsp;29,&nbsp;2026 | Assistants answer time-aware questions over evolving, heterogeneous user histories (dialogues, emails, documents), including misleading trap queries. | [paper](https://arxiv.org/abs/2605.31086) · [code](https://github.com/microsoft/RHELM) |
| **AMA-Bench**<br><sub>🟢 open<br>UC San Diego (academia)</sub> | Feb&nbsp;26,&nbsp;2026 | Questions over real and synthetic agent trajectories of arbitrary length to evaluate memory for long-horizon agentic work. | [paper](https://arxiv.org/abs/2602.22769) · [data](https://huggingface.co/datasets/AMA-bench/AMA-bench) |
| **BEAM**<br><sub>🟢 open<br>University of Alberta; University of Massachusetts Amherst (academia) · 2,000 questions</sub> | Oct&nbsp;31,&nbsp;2025 | Generated conversations up to ten million tokens with questions probing memory abilities such as contradiction resolution and temporal reasoning. | [paper](https://arxiv.org/abs/2510.27246) · [data](https://huggingface.co/datasets/Mohammadta/BEAM) |
| **MemoryAgentBench**<br><sub>🟢 open<br>UC San Diego (academia)</sub> | Jul&nbsp;7,&nbsp;2025 | Feeds information incrementally over many turns to test accurate retrieval, test-time learning, long-range understanding and selective forgetting. | [paper](https://arxiv.org/abs/2507.05257) · [code](https://github.com/HUST-AI-HYZ/MemoryAgentBench) · [data](https://huggingface.co/datasets/ai-hyz/MemoryAgentBench) |
| **MemBench**<br><sub>🟢 open<br>Renmin University of China (academia)</sub> | Jun&nbsp;20,&nbsp;2025 | Evaluates factual and reflective memory of LLM agents in participation and observation scenarios on accuracy, recall, capacity and efficiency. | [paper](https://arxiv.org/abs/2506.21605) · [code](https://github.com/import-myself/Membench) |

## Retrieval and extraction

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **LongExtractionBench**<br><sub>🟡 partial<br>micro1; Reducto (company) · 225</sub> | Jun&nbsp;30,&nbsp;2026 | Models extract schema-defined fields from long, table-heavy business documents; scored against reference extractions. | [code](https://github.com/micro1-research/longextract-bench) · [data](https://huggingface.co/datasets/micro1-inc/longextract-bench-50) · [site](https://www.micro1.ai/benchmarks/long-extraction) |
| **BrowseComp Long Context**<br><sub>🟢 open<br>OpenAI (AI lab)</sub> | Aug&nbsp;6,&nbsp;2025 | BrowseComp questions turned into long-context tasks: required and distractor web pages are placed in context and the model must answer. | [data](https://huggingface.co/datasets/openai/BrowseCompLongContext) |
| **Context Rot**<br><sub>🟢 open<br>Chroma (company)</sub> | Jul&nbsp;14,&nbsp;2025 | Controlled experiments (needle-question similarity, distractors, haystack structure, repeated words) showing how accuracy falls as input grows. | [code](https://github.com/chroma-core/context-rot) · [site](https://www.trychroma.com/research/context-rot) |
| **OpenAI-MRCR** ★<br><sub>🟢 open<br>OpenAI (AI lab)</sub> | Apr&nbsp;14,&nbsp;2025 | Long multi-turn conversations with near-identical requests; the model must reproduce a specified earlier response, scored by string similarity. | [data](https://huggingface.co/datasets/openai/mrcr) · [site](https://openai.com/index/gpt-4-1/) |
| **NoLiMa**<br><sub>🟢 open<br>LMU Munich; Adobe Research (academia)</sub> | Feb&nbsp;7,&nbsp;2025 | Needle tasks where question and needle share minimal wording, so retrieval requires latent associative reasoning; accuracy by length. | [paper](https://arxiv.org/abs/2502.05167) · [code](https://github.com/adobe-research/NoLiMa) · [data](https://huggingface.co/datasets/amodaresi/NoLiMa) |

## Agent memory and context

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **DolphinBench**<br><sub>🟢 open · 🤖 agent<br>Mem0 (company) · 600</sub> | Sep&nbsp;2026 | Agents ingest ~500K tokens of user history, then act through simulated apps; actions graded deterministically and semantically. | [code](https://github.com/mem0ai/dolphinbench) |
| **HANDBOOK.md** ★<br><sub>🟡 partial · 🤖 agent<br>Surge AI (company) · 65 tasks</sub> | Jun&nbsp;25,&nbsp;2026 | Agents do routine company work over MCP tools while obeying 20-124 page standard operating procedures; strict pass rate. | [paper](https://arxiv.org/abs/2607.25398) · [code](https://github.com/surge-ai/handbook) · [data](https://huggingface.co/datasets/surgeai/Handbook-v1.1) · [site](https://surgehq.ai/benchmarks/handbook) |
| **Context-Bench**<br><sub>🟢 open · 🤖 agent<br>Letta (company)</sub> | Oct&nbsp;28,&nbsp;2025 | Agents chain file operations to trace entity relationships (Filesystem suite) and find and load skills (Skills suite); LLM-judge rubrics. | [code](https://github.com/letta-ai/letta-evals) · [site](https://leaderboard.letta.com/) |
| **Letta Leaderboard**<br><sub>🟢 open · 🤖 agent<br>Letta (company)</sub> | May&nbsp;2025 | Models run as Letta stateful agents on memory-management tasks (core and archival memory); LLM-judged scores per model. | [code](https://github.com/letta-ai/letta-leaderboard) · [site](https://leaderboard.letta.com/) |

## Learning from context

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **FrontierMemory**<br><sub>🟢 open · 🤖 agent<br>Letta (company) · 15</sub> | Oct&nbsp;2026 | A memory agent distils 800 past trajectories into memory; task agents then attempt 15 verified tasks; pass-rate gain versus no memory. | [code](https://github.com/letta-ai/frontiermemory) · [data](https://huggingface.co/datasets/letta-ai/frontier-memory-corpus) |
| **CL-bench Life**<br><sub>🟢 open<br>Tencent Hunyuan (AI lab) · 405 tasks</sub> | Apr&nbsp;29,&nbsp;2026 | Real-life contexts such as chats, documents and records that models must learn from to complete tasks; rubric-graded. | [paper](https://arxiv.org/abs/2604.27043) · [data](https://huggingface.co/datasets/tencent/CL-bench-Life) |
| **CL-bench**<br><sub>🟢 open<br>Tencent Hunyuan; Fudan University (AI lab) · 1,899 tasks</sub> | Feb&nbsp;3,&nbsp;2026 | Expert-built contexts holding new knowledge (invented rules, procedures, empirical laws) that models must learn and apply; rubric-graded. | [paper](https://arxiv.org/abs/2602.03587) · [code](https://github.com/Tencent-Hunyuan/CL-bench) · [data](https://huggingface.co/datasets/tencent/CL-bench) · [site](https://epoch.ai/benchmarks/cl-bench) |

## Multi-task suites

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **LongBench Pro**<br><sub>🟢 open<br>Institute of Information Engineering, CAS; Xiaohongshu; Beihang University (academia) · 1,500 samples</sub> | Jan&nbsp;6,&nbsp;2026 | Natural English and Chinese long-context samples across 11 primary tasks and lengths of 8k-256k tokens, tagged by difficulty. | [paper](https://arxiv.org/abs/2601.02872) · [data](https://huggingface.co/datasets/caskcsg/LongBench-Pro) |
| **100-LongBench**<br><sub>🟢 open<br>Case Western Reserve University; Texas A&M University; Meta (academia)</sub> | May&nbsp;25,&nbsp;2025 | Length-controllable real-task benchmark with a metric that separates long-context ability from baseline knowledge. | [paper](https://arxiv.org/abs/2505.19293) · [code](https://github.com/uservan/100-LongBench) |
| **LongBench v2** ★<br><sub>🟢 open<br>Tsinghua University; Zhipu AI (academia) · 503 questions</sub> | Dec&nbsp;19,&nbsp;2024 | Hard multiple-choice questions over 8k-2M word contexts (documents, dialogues, code, structured data) that experts often miss; accuracy. | [paper](https://arxiv.org/abs/2412.15204) · [data](https://huggingface.co/datasets/zai-org/LongBench-v2) · [site](https://longbench2.github.io/) |
