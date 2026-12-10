# Writing & Creativity

Long-form and creative writing, emotional intelligence and role-play.

20 benchmarks (18 open, 0 partial, 2 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=writing)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Emotional intelligence](#emotional-intelligence) (6) · [Creative writing and humor](#creative-writing-and-humor) (5) · [Role-play and persona](#role-play-and-persona) (5) · [General writing and judging](#general-writing-and-judging) (4)

## Emotional intelligence

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **EQ-Bench 4**<br><sub>🟢 open<br>Independent (Sam Paech) (community)</sub> | Jul&nbsp;23,&nbsp;2026 | Multi-turn role-play chats with a simulated persona test active emotional and social intelligence; a three-judge panel compares models pairwise into Elo. | [code](https://github.com/EQ-bench/eqbench4) · [site](https://eqbench.com/) |
| **AttuneBench**<br><sub>🟢 open<br>Pareto; Thoughtful (company) · 200 conversations</sub> | May&nbsp;20,&nbsp;2026 | Real multi-turn human-model conversations with turn-by-turn emotion annotations; models must infer participants' emotional states and preferred responses. | [paper](https://arxiv.org/abs/2605.21739) · [code](https://github.com/Thoughtful-Lab/attunebench) |
| **CAREBench**<br><sub>🟢 open<br>Stanford University; The Alan Turing Institute (academia)</sub> | May&nbsp;16,&nbsp;2026 | Real narratives annotated with full appraisal reasoning chains test whether models explain emotions through cognitive appraisals, not just labels. | [paper](https://arxiv.org/abs/2605.17176) · [code](https://github.com/ZhaoyueSun/CAREBench) · [data](https://huggingface.co/datasets/zhaoyuesun/CAREBench) |
| **LongEmotion**<br><sub>🟢 open<br>Shenzhen MSU-BIT University; University of Hong Kong; Chinese Academy of Sciences (academia)</sub> | Sep&nbsp;9,&nbsp;2025 | Emotion recognition, knowledge application and empathetic generation tasks set in long contexts averaging over 15,000 tokens. | [paper](https://arxiv.org/abs/2509.07403) · [code](https://github.com/LongEmotion/LongEmotion) · [data](https://huggingface.co/datasets/LongEmotion/LongEmotion) |
| **EQ-Bench 3**<br><sub>🟢 open<br>Independent (Sam Paech) (community)</sub> | May&nbsp;5,&nbsp;2025 | Multi-turn role-play and analysis scenarios testing empathy and social skill; an LLM judge rates rubric traits and pairwise Elo comparisons. | [code](https://github.com/EQ-bench/eqbench3) · [site](https://eqbench.com/eqbench3.html) |
| **SAGE (Sentient Agent as a Judge)**<br><sub>🟢 open<br>Tencent Hunyuan (AI lab)</sub> | May&nbsp;1,&nbsp;2025 | A simulated user with hidden emotions and inner thoughts converses with the model; its final emotion score rates empathy and social cognition. | [paper](https://arxiv.org/abs/2505.02847) · [code](https://github.com/Tencent/digitalhuman) |

## Creative writing and humor

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **HumorBench**<br><sub>🟢 open<br>University of Washington; University of Wisconsin-Madison (academia)</sub> | Jul&nbsp;29,&nbsp;2025 | Explain the joke in New Yorker-style cartoon captions; answers are checked against expert-annotated key elements by an LLM judge. | [paper](https://arxiv.org/abs/2507.21476) · [code](https://github.com/ReubenNarad/Humor-Bench) · [site](https://reubennarad.github.io/Humor-Bench/) |
| **NoveltyBench**<br><sub>🟢 open<br>Carnegie Mellon University (academia) · 1,100 prompts</sub> | Apr&nbsp;7,&nbsp;2025 | Sample several generations per prompt and count meaningfully distinct, useful outputs to measure humanlike diversity. | [paper](https://arxiv.org/abs/2504.05228) · [code](https://github.com/novelty-bench/novelty-bench) · [data](https://huggingface.co/datasets/LilaSciences/novelty-bench-llm-judge) · [site](https://novelty-bench.github.io/) |
| **Longform Creative Writing**<br><sub>🟢 open<br>Independent (Sam Paech) (community)</sub> | Apr&nbsp;6,&nbsp;2025 | Plan and write a multi-chapter novella from a prompt; an LLM judge scores chapters and the whole for quality and degradation. | [code](https://github.com/EQ-bench/longform-writing-bench) · [site](https://eqbench.com/creative_writing_longform.html) |
| **Creative Writing Benchmark v3**<br><sub>🟢 open<br>Independent (Sam Paech) (community) · 32 prompts</sub> | Mar&nbsp;28,&nbsp;2025 | Short creative pieces from fixed prompts are rated against a rubric and compared pairwise by an LLM judge to produce Elo scores. | [code](https://github.com/EQ-bench/creative-writing-bench) · [site](https://eqbench.com/creative_writing.html) |
| **LLM Creative Story-Writing Benchmark**<br><sub>🟢 open<br>Independent (Lech Mazur) (community)</sub> | Jan&nbsp;5,&nbsp;2025 | Write short stories that must weave in ten required elements; several LLM graders score element integration and literary quality. | [code](https://github.com/lechmazur/writing) |

## Role-play and persona

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **CHARM**<br><sub>🟢 open<br>Sungkyunkwan University; Adobe Research (academia) · 40 characters</sub> | Sep&nbsp;1,&nbsp;2026 | Characters from five cultural regions face abstention-enabled questions about temporal and cross-universe knowledge boundaries, testing character hallucination. | [paper](https://arxiv.org/abs/2609.01352) · [code](https://github.com/sunkyoung19/CHARM) |
| **PersonaArena**<br><sub>🟢 open<br>Shenzhen University; Microsoft Research (academia)</sub> | May&nbsp;16,&nbsp;2026 | Persona-level role-play in simulated social interactions built from real user-written content, judged for persona consistency and authenticity. | [paper](https://arxiv.org/abs/2605.17044) · [code](https://github.com/microsoft/AnthropomorphicIntelligence/tree/main/PersonaArena) |
| **FURINA**<br><sub>🔒 closed<br>HKUST; University of Hong Kong; Nanyang Technological University (academia)</sub> | Oct&nbsp;8,&nbsp;2025 | A multi-agent pipeline builds customizable role-play test sets for arbitrary characters; judges compare responses pairwise on several dimensions. | [paper](https://arxiv.org/abs/2510.06800) |
| **RMTBench**<br><sub>🟢 open<br>Chinese Academy of Sciences; Alibaba Group (academia) · 80 characters</sub> | Jul&nbsp;27,&nbsp;2025 | User-centric bilingual multi-turn role-play driven by user intentions, with custom and abstract characters judged on several dimensions. | [paper](https://arxiv.org/abs/2507.20352) · [data](https://huggingface.co/datasets/xiangh/RMTBENCH) |
| **CoSER**<br><sub>🟢 open<br>Fudan University (academia) · 771 books</sub> | Feb&nbsp;13,&nbsp;2025 | Given-circumstance acting: models voice characters in multi-character scenes from famous novels, judged against original dialogue with rubrics. | [paper](https://arxiv.org/abs/2502.09082) · [code](https://github.com/Neph0s/CoSER) · [data](https://huggingface.co/datasets/Neph0s/CoSER) |

## General writing and judging

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Hemingway-bench**<br><sub>🔒 closed<br>Surge AI (company)</sub> | Feb&nbsp;4,&nbsp;2026 | Creative, business and everyday writing prompts; professional writers make blind pairwise comparisons, aggregated into Elo-style ratings. | [site](https://surgehq.ai/benchmarks/hemingway-bench) |
| **WritingPreferenceBench**<br><sub>🟢 open<br>M-A-P; ByteDance (community) · 1,800 pairs</sub> | Oct&nbsp;16,&nbsp;2025 | Human-labeled creative writing pairs in English and Chinese, matched for correctness and length; reward models and judges are scored by accuracy. | [paper](https://arxiv.org/abs/2510.14616) · [code](https://github.com/WritingPreferenceBench/Writing-Preference-Bench) · [data](https://huggingface.co/datasets/m-a-p/Writing-Preference-Bench) |
| **LitBench**<br><sub>🟢 open<br>Stanford University (academia) · 2,480 comparisons</sub> | Jul&nbsp;1,&nbsp;2025 | Pairwise comparisons of stories from r/WritingPrompts with human preference labels; judges and reward models are scored by agreement. | [paper](https://arxiv.org/abs/2507.00769) · [data](https://huggingface.co/datasets/SAA-Lab/LitBench-Test) |
| **WritingBench**<br><sub>🟢 open<br>Alibaba Group (AI lab) · 1,239 queries</sub> | Mar&nbsp;7,&nbsp;2025 | Writing queries across six domains and 100 subdomains; a critic model scores outputs against query-specific criteria. | [paper](https://arxiv.org/abs/2503.05244) · [code](https://github.com/X-PLUG/WritingBench) |
