# Law

Legal research, drafting, contracts, litigation and legal reasoning.

39 benchmarks (19 open, 7 partial, 13 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=law)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Legal agents and practice](#legal-agents-and-practice) (9) · [Legal research and citations](#legal-research-and-citations) (8) · [Contracts](#contracts) (6) · [Exams and legal reasoning](#exams-and-legal-reasoning) (5) · [Client advice and consultation](#client-advice-and-consultation) (4) · [Litigation and drafting](#litigation-and-drafting) (4) · [Indexes and product comparisons](#indexes-and-product-comparisons) (3)

## Legal agents and practice

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Malpractice Bench**<br><sub>🟡 partial · 🤖 agent<br>Litil Labs (company) · 641 representations across 6 public cases</sub> | Dec&nbsp;8,&nbsp;2026 | Agents act as lawyers over email and phone with simulated clients, clerks and opposing counsel; each representation is judged served, fell short or malpractice. | [paper](https://litil.ai/malpractice-bench-paper) · [site](https://litil.ai/malpractice-bench) |
| **DAYJOB: Law**<br><sub>🟡 partial · 🤖 agent<br>Surge AI (company) · 71</sub> | Nov&nbsp;18,&nbsp;2026 | Agents complete long legal jobs; a task passes only when at least 95% of expert rubric items are met. | [code](https://github.com/surge-ai/dayjob) · [data](https://huggingface.co/datasets/surgeai/DAYJOB-law) · [site](https://surgehq.ai/benchmarks/dayjob-law) |
| **SnorkelLegal**<br><sub>🔒 closed · 🤖 agent<br>Snorkel AI (company) · 200</sub> | Oct&nbsp;1,&nbsp;2026 | Agents complete legal tasks in a tool environment; graded against lawyer-written rubrics. | [site](https://snorkel.ai/leaderboard/snorkel-legal/) |
| **LegalReasonBench**<br><sub>🟡 partial · 🤖 agent<br>micro1 (company) · 50 matters</sub> | Oct&nbsp;2026 | Expert-written long-horizon legal matters, some requiring the agent's own legal research; weighted criteria mapped to IRAC steps are graded by a judge panel. | [data](https://huggingface.co/datasets/micro1-inc/LegalReasonBench) · [site](https://www.micro1.ai/benchmark/legal-reason-bench) |
| **BAR (Benchmark for Agentic Reasoning)**<br><sub>🟡 partial · 🤖 agent<br>Legora; AfterQuery (company)</sub> | Jul&nbsp;2026 | Legal agents work private cases across 28 practice areas; monthly editions rank them by rubric-graded quality, cost, speed and citation grounding. | [code](https://github.com/legora-oss/legora-bar-tax-case) · [site](https://legora.com/bar) |
| **Legal Agent Benchmark (LAB)** ★<br><sub>🟢 open · 🤖 agent<br>Harvey (company) · 1,200+ tasks</sub> | May&nbsp;6,&nbsp;2026 | Long-horizon legal work tasks with client materials across 24 practice areas; outputs graded on expert rubrics, a task passing only if every criterion passes. | [code](https://github.com/harveyai/harvey-labs) · [site](https://www.harvey.ai/blog/introducing-harveys-legal-agent-benchmark) |
| **CoCoBench**<br><sub>🔒 closed · 🤖 agent<br>Thomson Reuters (company)</sub> | May&nbsp;4,&nbsp;2026 | Legal AI systems complete hundreds of attorney-written tasks; outputs judged against an ideal-response standard set by lawyers. | [site](https://www.thomsonreuters.com/en-us/posts/innovation/why-legal-ai-needs-a-new-standard-inside-thomson-reuters-cocobench/) |
| **BigLaw Bench: Global**<br><sub>🔒 closed · 📣 announced<br>Harvey; Mercor (company)</sub> | Feb&nbsp;18,&nbsp;2026 | Planned extension of BigLaw Bench to legal tasks from the UK, Australia and Spain, graded with lawyer rubrics. | [site](https://www.harvey.ai/blog/introducing-big-law-bench-global) |
| **BigLaw Bench** ★<br><sub>🟡 partial<br>Harvey (company)</sub> | Aug&nbsp;29,&nbsp;2024 | Real billable law-firm tasks across transactional, litigation and advisory work; answers scored by rubrics crediting needed content and penalizing errors. | [code](https://github.com/harveyai/biglaw-bench) · [site](https://www.harvey.ai/blog/introducing-biglaw-bench) |

## Legal research and citations

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **PWS-Legal**<br><sub>🔒 closed · 🤖 agent<br>Parallel Web Systems (company) · 238</sub> | Nov&nbsp;2026 | Held-out legal research questions answered with web search tools; accuracy reported on Parallel's benchmarks page. | [site](https://parallel.ai/benchmarks) |
| **LegalCiteTrust**<br><sub>🟢 open<br>City University of Macau; Shenzhen Institutes of Advanced Technology (academia) · 72 tasks</sub> | Jul&nbsp;23,&nbsp;2026 | Chinese long-form legal research reports scored on coverage, claim support and whether cited legal authorities exist and are described faithfully. | [paper](https://arxiv.org/abs/2607.20872) · [code](https://github.com/lyxx3rd/LegalCiteTrust) |
| **Legal Research Bench** ★<br><sub>🟡 partial · 🤖 agent<br>Vals AI (company) · 413 questions</sub> | Jun&nbsp;23,&nbsp;2026 | Open-ended U.S. legal research questions for tool-using agents; correct only if every attorney rubric criterion passes and every cited authority verifies. | [paper](https://arxiv.org/abs/2610.00609) · [code](https://github.com/vals-ai/legal-research-bench) · [site](https://www.vals.ai/benchmarks/legal_research) |
| **LegalCiteBench**<br><sub>🟢 open<br>Northeastern University; Phala (academia) · ~24,000 instances</sub> | May&nbsp;11,&nbsp;2026 | Closed-book legal citation retrieval, completion, error detection and verification built from 1,000 U.S. judicial opinions; also reports misleading-answer rates. | [paper](https://arxiv.org/abs/2605.10186) · [code](https://github.com/Sijia711/LegalCiteBench) · [data](https://huggingface.co/datasets/legalcitebench/LegalCiteBench) |
| **BigLaw Bench: Research**<br><sub>🔒 closed · 🤖 agent<br>Harvey; Snorkel AI (company)</sub> | Mar&nbsp;11,&nbsp;2026 | Agentic U.S. case-law research across 15 practice areas: systems search, reason and give cited answers graded against expert rubrics. | [site](https://snorkel.ai/biglaw-bench-research/) |
| **Bar Exam QA and Housing Statute QA**<br><sub>🟢 open<br>Stanford University (academia)</sub> | May&nbsp;6,&nbsp;2025 | Legal retrieval benchmarks pairing bar exam questions and housing-law questions with the passages needed to answer them; scored on retrieval and answer accuracy. | [paper](https://arxiv.org/abs/2505.03970) |
| **LexRAG**<br><sub>🟢 open<br>Tsinghua University (academia) · 1,013 dialogues</sub> | Feb&nbsp;28,&nbsp;2025 | Multi-turn Chinese legal consultations where systems retrieve relevant law articles from 17,228 candidates and answer; scored on retrieval and response quality. | [paper](https://arxiv.org/abs/2502.20640) · [code](https://github.com/CSHaitao/LexRAG) |
| **NitiBench**<br><sub>🟢 open<br>VISTEC (academia)</sub> | Feb&nbsp;15,&nbsp;2025 | Thai legal question answering on financial law and real tax cases, comparing RAG and long-context systems on retrieval and answer correctness. | [paper](https://arxiv.org/abs/2502.10868) · [code](https://github.com/vistec-AI/nitibench) · [data](https://huggingface.co/datasets/VISAI-AI/nitibench) |

## Contracts

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Ivo-micro1 ContractBench**<br><sub>🟡 partial · 🤖 agent<br>micro1; Ivo (company) · 350</sub> | Oct&nbsp;20,&nbsp;2026 | Models redline contracts and answer counterparty markups in Word files across 35 scenarios; graded by three LLM judges. | [code](https://github.com/micro1-research/contract-bench) · [data](https://huggingface.co/datasets/micro1-inc/ContractBench) · [site](https://www.micro1.ai/benchmarks/ivo-micro1-contract-bench) |
| **Crosby-micro1 RedlineBench**<br><sub>🟢 open · 🤖 agent<br>Crosby; micro1 (company) · 12</sub> | Jun&nbsp;17,&nbsp;2026 | Models negotiate SaaS master service agreements over four redline turns in three scenarios; scored against lawyer rubrics. | [code](https://github.com/crosbylegal/redline-bench) · [data](https://huggingface.co/datasets/crosbylegal/RedlineBench) · [site](https://www.micro1.ai/benchmarks/crosby-micro1-redlinebench) |
| **Contract Review Benchmark 2026 (LegalOn)**<br><sub>🔒 closed<br>LegalOn (company)</sub> | Jun&nbsp;2026 | Lawyers compare contract reviews by 11 AI systems against 21 review guidelines in 3,282 pairwise judgments; systems ranked by Elo. | [site](https://us-direct.legalontech.com/post/the-contract-review-benchmark-2026) |
| **Contract Intelligence Benchmark**<br><sub>🔒 closed<br>Harvey (company)</sub> | Nov&nbsp;21,&nbsp;2025 | Systems extract and analyse terms from contracts across 4,000+ data points; accuracy compared with attorney answers. | [site](https://www.harvey.ai/blog/contract-intelligence-benchmark) |
| **CLAUSE**<br><sub>🟢 open<br>Arizona State University (academia) · 7,500+ contracts</sub> | Nov&nbsp;1,&nbsp;2025 | Detect and explain fine-grained discrepancies in real contracts perturbed with ten anomaly types, checked against statutes; scored on detection and reasoning. | [paper](https://arxiv.org/abs/2511.00340) · [code](https://github.com/mannanxanand/CLAUSE-Benchmark) · [site](https://clause-legal.github.io/) |
| **ContractEval**<br><sub>🟢 open<br>Carnegie Mellon University; Rutgers University; New Jersey Institute of Technology (academia)</sub> | Aug&nbsp;5,&nbsp;2025 | Clause-level legal risk identification on CUAD contracts, comparing proprietary and open-source LLMs on correctness (F1) and output quality. | [paper](https://arxiv.org/abs/2508.03080) · [code](https://github.com/olivialiu121/ContractEval) |

## Exams and legal reasoning

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **MASLegalBench**<br><sub>🟢 open · 🤖 agent<br>Hong Kong University of Science and Technology; Tsinghua University (academia)</sub> | Sep&nbsp;29,&nbsp;2025 | GDPR-based deductive legal reasoning questions designed for multi-agent systems with task decomposition and specialized agents; scored by answer accuracy. | [paper](https://arxiv.org/abs/2509.24922) · [code](https://github.com/HKUST-KnowComp/MASLegalBench) |
| **CLaw**<br><sub>🔒 closed<br>Xiaomi; Peking University (AI lab)</sub> | Sep&nbsp;25,&nbsp;2025 | Recall all 306 Chinese national statutes at subparagraph level with revision history, plus case-based legal reasoning questions; scored on recall and reasoning quality. | [paper](https://arxiv.org/abs/2509.21208) |
| **LEXam**<br><sub>🟢 open<br>University of Zurich; ETH Zurich; Max Planck Institute for Research on Collective Goods (academia) · 7,537 questions</sub> | May&nbsp;19,&nbsp;2025 | Law school exam questions in English and German, open-ended and multiple choice; open answers graded by an LLM-judge ensemble on reasoning steps. | [paper](https://arxiv.org/abs/2505.12864) · [code](https://github.com/LEXam-Benchmark/LEXam) · [data](https://huggingface.co/datasets/LEXam-Benchmark/LEXam) · [site](https://lexam-benchmark.github.io/) |
| **oab-bench**<br><sub>🟢 open<br>Maritaca AI (company) · 105 questions</sub> | Apr&nbsp;29,&nbsp;2025 | Written questions and legal drafting tasks from Brazil's bar exam across seven areas of law; answers graded by an LLM judge using official guidelines. | [paper](https://arxiv.org/abs/2504.21202) · [code](https://github.com/maritaca-ai/oab-bench) |
| **LegalBench** ★<br><sub>🟢 open<br>Stanford University (academia) · 162 tasks</sub> | Aug&nbsp;20,&nbsp;2023 | 162 tasks built with legal professionals covering six kinds of legal reasoning, such as issue spotting and rule application; mostly scored by accuracy. | [paper](https://arxiv.org/abs/2308.11462) · [code](https://github.com/HazyResearch/legalbench) · [data](https://huggingface.co/datasets/nguha/legalbench) · [site](https://hazyresearch.stanford.edu/legalbench) |

## Client advice and consultation

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Access to Justice Benchmark** ★<br><sub>🔒 closed · 🤖 agent<br>Vals AI (company)</sub> | Nov&nbsp;10,&nbsp;2026 | Simulated clients bring real legal-aid problems; the model may search the web and ask up to five exchanges, graded on legal-aid experts' rubric criteria. | [site](https://www.vals.ai/benchmarks/a2j) |
| **Immigration Bench** ★<br><sub>🔒 closed<br>Vals AI (company) · 262 questions</sub> | Oct&nbsp;28,&nbsp;2026 | Expert-written U.S. immigration law questions from seven personas such as students and employers, scored by rubric items met, with and without web search. | [site](https://www.vals.ai/benchmarks/immigration) |
| **LexRubric**<br><sub>🟢 open<br>Tsinghua University; Alibaba Group (academia) · 649 instances</sub> | Jun&nbsp;8,&nbsp;2026 | Open-ended Chinese legal consultation and judicial-exam answers graded against 12,337 expert-written atomic criteria in six dimensions. | [paper](https://arxiv.org/abs/2606.09389) · [code](https://github.com/foggpoy/LexRubric) · [data](https://huggingface.co/datasets/chenyifan0929/LexRubric) |
| **PLawBench**<br><sub>🟢 open<br>Alibaba Group; Skylenage; Tsinghua University (AI lab) · 850 questions</sub> | Jan&nbsp;23,&nbsp;2026 | Chinese legal practice tasks: consultation with clarifying questions, case analysis and document drafting, graded on about 12,500 expert rubric items by an LLM judge. | [paper](https://arxiv.org/abs/2601.16669) · [code](https://github.com/skylenage/PLawbench) |

## Litigation and drafting

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **LegalWorld**<br><sub>🟢 open · 🤖 agent<br>Fudan University (academia)</sub> | Jun&nbsp;17,&nbsp;2026 | Simulated Chinese civil litigation from consultation through appeal; the target lawyer agent is scored on eight capabilities by exact match and rubric judges. | [paper](https://arxiv.org/abs/2606.18728) · [code](https://github.com/chidaic/Legal-world) · [site](https://chidaic.github.io/Legal-world/) |
| **J1-ENVS**<br><sub>🟢 open · 🤖 agent<br>Fudan University (academia)</sub> | Jul&nbsp;5,&nbsp;2025 | Interactive Chinese legal environment with six scenarios from consultation to court proceedings; the J1-EVAL framework scores task performance and procedural compliance. | [paper](https://arxiv.org/abs/2507.04037) · [code](https://github.com/FudanDISC/J1Bench) |
| **JuDGE**<br><sub>🟢 open<br>Tsinghua University (academia)</sub> | Mar&nbsp;18,&nbsp;2025 | Generate a complete Chinese court judgment document from a case's factual description; scored with automated metrics designed with legal professionals. | [paper](https://arxiv.org/abs/2503.14258) · [code](https://github.com/oneal2000/JuDGE) |
| **CaseGen**<br><sub>🟢 open<br>Tsinghua University (academia) · 500 cases</sub> | Feb&nbsp;25,&nbsp;2025 | Multi-stage drafting of Chinese legal case documents across seven sections, built from expert-annotated cases; scored by an LLM judge validated by humans. | [paper](https://arxiv.org/abs/2502.17943) · [code](https://github.com/CSHaitao/CaseGen) |

## Indexes and product comparisons

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Vals Legal Index** ★<br><sub>🔒 closed<br>Vals AI (company)</sub> | Oct&nbsp;23,&nbsp;2026 | Composite score over Vals legal research and drafting benchmarks, weighted by each practice area's share of U.S. law-office revenue. | [site](https://www.vals.ai/benchmarks/legal_index) |
| **BigLaw Bench: Arena**<br><sub>🔒 closed<br>Harvey (company)</sub> | Nov&nbsp;7,&nbsp;2025 | Lawyers compare paired outputs from legal AI systems on real tasks; systems ranked by Elo from preferences. | [site](https://www.harvey.ai/blog/introducing-biglaw-bench-arena) |
| **Vals Legal AI Report (VLAIR)**<br><sub>🔒 closed<br>Vals AI (company)</sub> | Feb&nbsp;27,&nbsp;2025 | Head-to-head study of legal AI products against a lawyer baseline on tasks like legal research and document questions, graded by expert reviewers. | [site](https://www.vals.ai/vlair) |
