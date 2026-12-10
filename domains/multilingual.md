# Multilingual

Knowledge, reasoning and conversation beyond English.

20 benchmarks (20 open, 0 partial, 0 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=multilingual)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Cultural and local knowledge](#cultural-and-local-knowledge) (5) · [Knowledge exams](#knowledge-exams) (5) · [Agents and broad suites](#agents-and-broad-suites) (4) · [Reasoning, instructions and judging](#reasoning-instructions-and-judging) (4) · [Translation and speech](#translation-and-speech) (2)

## Cultural and local knowledge

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **CulturALL**<br><sub>🟢 open<br>Alibaba Group; LMU Munich; MBZUAI (AI lab) · 2,610 samples</sub> | Apr&nbsp;21,&nbsp;2026 | Context-rich grounded tasks testing multilingual and multicultural competence across 14 languages and 51 regions; accuracy. | [paper](https://arxiv.org/abs/2604.19262) · [code](https://github.com/ATH-MaaS/Marco-LLM) |
| **Global PIQA**<br><sub>🟢 open<br>UC San Diego; MRL workshop participants (academia) · 116 language varieties</sub> | Oct&nbsp;28,&nbsp;2025 | Native-speaker-written physical commonsense items in 116 language varieties, PIQA-style two-choice format; accuracy. | [paper](https://arxiv.org/abs/2510.24081) · [data](https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel) |
| **MultiLoKo**<br><sub>🟢 open<br>Meta (AI lab) · 31 languages</sub> | Apr&nbsp;14,&nbsp;2025 | Locally sourced knowledge questions for 31 languages with human and machine translations, separating local knowledge from transfer; exact match. | [paper](https://arxiv.org/abs/2504.10356) · [code](https://github.com/facebookresearch/multiloko) · [data](https://huggingface.co/datasets/facebook/multiloko) |
| **JEEM**<br><sub>🟢 open<br>Toloka AI (company)</sub> | Mar&nbsp;27,&nbsp;2025 | Image captioning and visual question answering on culturally specific images in Jordanian, Emirati, Egyptian and Moroccan Arabic dialects. | [paper](https://arxiv.org/abs/2503.21910) · [data](https://huggingface.co/datasets/toloka/JEEM) |
| **ECLeKTic**<br><sub>🟢 open<br>Google (AI lab) · 12 languages</sub> | Feb&nbsp;28,&nbsp;2025 | Questions about facts found in only one language's Wikipedia, asked in other languages to test cross-lingual knowledge transfer. | [paper](https://arxiv.org/abs/2502.21228) |

## Knowledge exams

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Kaleidoscope**<br><sub>🟢 open<br>Cohere For AI (AI lab) · 20,911 questions</sub> | Apr&nbsp;9,&nbsp;2025 | In-language exam questions with images across 18 languages and 14 subjects for multilingual vision models; accuracy. | [paper](https://arxiv.org/abs/2504.07072) · [code](https://github.com/israfelsr/kaleidoscope) · [data](https://huggingface.co/datasets/CohereLabs/kaleidoscope) |
| **MMLU-ProX**<br><sub>🟢 open<br>University of Tokyo; Duke-NUS Medical School; Waseda University (academia) · 11,829 questions per language</sub> | Mar&nbsp;13,&nbsp;2025 | MMLU-Pro's ten-option reasoning questions translated into 29 languages with expert review; accuracy, with a Lite subset. | [paper](https://arxiv.org/abs/2503.10497) · [data](https://huggingface.co/datasets/li-lab/MMLU-ProX) · [site](https://mmluprox.github.io/) |
| **TUMLU**<br><sub>🟢 open<br>New York University; KAIST; LMU Munich (academia) · 38,139 questions</sub> | Feb&nbsp;16,&nbsp;2025 | Native school-exam questions in nine Turkic languages, several in two scripts; multiple-choice accuracy. | [paper](https://arxiv.org/abs/2502.11020) · [code](https://github.com/ceferisbarov/TUMLU) · [data](https://huggingface.co/datasets/jafarisbarov/TUMLU-mini) |
| **Global-MMLU** ★<br><sub>🟢 open<br>Cohere For AI (AI lab) · 42 languages</sub> | Dec&nbsp;4,&nbsp;2024 | MMLU translated and post-edited into 42 languages, with questions labeled culturally sensitive or agnostic; accuracy. | [paper](https://arxiv.org/abs/2412.03304) · [data](https://huggingface.co/datasets/CohereLabs/Global-MMLU) |
| **MILU** ★<br><sub>🟢 open<br>AI4Bharat (academia) · 11 languages</sub> | Nov&nbsp;4,&nbsp;2024 | Multiple-choice questions in 11 Indic languages from regional and national exams across eight domains; accuracy. | [paper](https://arxiv.org/abs/2411.02538) · [code](https://github.com/AI4Bharat/MILU) · [data](https://huggingface.co/datasets/ai4bharat/MILU) |

## Agents and broad suites

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **BabelArena**<br><sub>🟢 open · 🤖 agent<br>Alibaba Group; University of Illinois Urbana-Champaign; Northeastern University (AI lab) · 16,146 instances</sub> | Sep&nbsp;20,&nbsp;2026 | Agent tasks from four benchmark families translated with verification into 23 languages, scoring task success per language. | [paper](https://arxiv.org/abs/2609.23490) · [code](https://github.com/QwenLM/BabelArena) · [data](https://huggingface.co/datasets/Qwen/BabelArena) |
| **PolyWorkBench**<br><sub>🟢 open · 🤖 agent<br>Beijing Jiaotong University; Tencent WeChat AI (academia) · 67 tasks</sub> | Jul&nbsp;7,&nbsp;2026 | Long-horizon workplace agent tasks over multilingual inputs in ten languages, graded by rubrics, tests and an LLM judge. | [paper](https://arxiv.org/abs/2607.06008) · [code](https://github.com/polyworkbench/PolyworkBench) |
| **SEA-HELM**<br><sub>🟢 open<br>AI Singapore (nonprofit)</sub> | Feb&nbsp;20,&nbsp;2025 | Holistic evaluation of Southeast Asian languages covering NLP tasks, chat, instruction following, linguistics and cultural safety; leaderboard. | [paper](https://arxiv.org/abs/2502.14301) · [code](https://github.com/aisingapore/SEA-HELM) · [site](https://leaderboard.sea-lion.ai/) |
| **BenchMAX**<br><sub>🟢 open<br>Nanjing University; Shanghai AI Laboratory (academia) · 17 languages</sub> | Feb&nbsp;11,&nbsp;2025 | Human-post-edited multilingual versions of instruction following, code, reasoning, long-context, tool-use and translation tasks in 17 languages. | [paper](https://arxiv.org/abs/2502.07346) · [code](https://github.com/CONE-MT/BenchMAX) · [data](https://huggingface.co/datasets/LLaMAX/BenchMAX_Science) |

## Reasoning, instructions and judging

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **PRIMEAPE**<br><sub>🟢 open<br>Toloka AI; University of Oslo; MBZUAI (company) · 2,205 response pairs</sub> | Nov&nbsp;23,&nbsp;2026 | LLM judges compare response pairs in seven languages; their verdicts and rationales are scored against 11k human preferences and written rationales. | [paper](https://arxiv.org/abs/2611.30925) · [code](https://github.com/Toloka/primeape) · [data](https://huggingface.co/datasets/toloka/primeape) |
| **MultiNRC**<br><sub>🟢 open<br>Scale AI (company) · 1,055 questions</sub> | Jul&nbsp;23,&nbsp;2025 | Native-written reasoning questions in French, Spanish and Chinese on language-specific, wordplay, cultural and math reasoning; accuracy. | [paper](https://arxiv.org/abs/2507.17476) · [data](https://huggingface.co/datasets/ScaleAI/MultiNRC) |
| **M-IFEval**<br><sub>🟢 open<br>Lightblue (company) · 3 languages</sub> | Feb&nbsp;7,&nbsp;2025 | IFEval-style verifiable instructions written for French, Japanese and Spanish, including language-specific constraints; accuracy. | [paper](https://arxiv.org/abs/2502.04688) · [code](https://github.com/lightblue-tech/M-IFEval) |
| **MGSM** ★<br><sub>🟢 open<br>Google (AI lab) · 250 problems x 10 languages</sub> | Oct&nbsp;6,&nbsp;2022 | GSM8K problems translated by humans into ten typologically diverse languages; final-answer accuracy per language. | [paper](https://arxiv.org/abs/2210.03057) · [code](https://github.com/google-research/url-nlp) · [data](https://huggingface.co/datasets/juletxara/mgsm) |

## Translation and speech

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **μ-Bench (MU-Bench)**<br><sub>🟢 open<br>Sierra (company) · 4270</sub> | Apr&nbsp;2026 | Speech-to-text systems transcribe real 8kHz customer-service calls in five locales; scored by WER, utterance error rate and latency. | [code](https://github.com/sierra-research/mu-bench) · [data](https://huggingface.co/datasets/sierra-research/mu-bench) |
| **WMT24++**<br><sub>🟢 open<br>Google (AI lab) · 55 languages</sub> | Feb&nbsp;18,&nbsp;2025 | WMT24 English source documents with human references in 55 languages and dialects; scored with MetricX, COMET and similar metrics. | [paper](https://arxiv.org/abs/2502.12404) · [data](https://huggingface.co/datasets/google/wmt24pp) |
