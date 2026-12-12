# Factuality & Hallucination

Whether answers are true, grounded in their sources and honest about what the model doesn't know.

21 benchmarks (19 open, 1 partial, 1 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=factuality)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Grounded and retrieval answers](#grounded-and-retrieval-answers) (7) · [Long-form and multi-turn factuality](#long-form-and-multi-turn-factuality) (4) · [Short-form recall and abstention](#short-form-recall-and-abstention) (4) · [Hallucination and citation detection](#hallucination-and-citation-detection) (3) · [Hallucination suites](#hallucination-suites) (3)

## Grounded and retrieval answers

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **MTRAG-UN**<br><sub>🟢 open<br>IBM Research (AI lab) · 666</sub> | Feb&nbsp;26,&nbsp;2026 | Multi-turn RAG conversations probing open challenges such as unanswerable and underspecified questions across six domains with corpora. | [paper](https://arxiv.org/abs/2602.23184) · [code](https://github.com/IBM/mt-rag-benchmark) |
| **GaRAGe**<br><sub>🟢 open<br>Amazon (AI lab) · 2366</sub> | Jun&nbsp;9,&nbsp;2025 | Models write long-form RAG answers; grounding passages are annotated so relevance use, attribution and deflection are scored. | [paper](https://arxiv.org/abs/2506.07671) · [code](https://github.com/amazon-science/GaRAGe) |
| **BenchmarkQED**<br><sub>🟢 open<br>Microsoft Research (AI lab)</sub> | Jun&nbsp;5,&nbsp;2025 | Synthesises local-to-global queries over datasets and judges RAG answers pairwise on comprehensiveness, diversity, empowerment and relevance. | [code](https://github.com/microsoft/benchmark-qed) · [site](https://www.microsoft.com/en-us/research/blog/benchmarkqed-automated-benchmarking-of-rag-systems/) |
| **SealQA**<br><sub>🟢 open<br>Virginia Tech (academia)</sub> | Jun&nbsp;1,&nbsp;2025 | Fact-seeking questions where web search returns conflicting, noisy or unhelpful results; accuracy with and without search. | [paper](https://arxiv.org/abs/2506.01062) · [data](https://huggingface.co/datasets/vtllms/sealqa) |
| **Open RAG Benchmark**<br><sub>🟢 open<br>Vectara (company)</sub> | Apr&nbsp;2025 | RAG systems answer queries over 1,000 arXiv PDFs mixing text, tables and images; evaluated end to end with Open RAG Eval. | [code](https://github.com/vectara/open-rag-eval) · [data](https://huggingface.co/datasets/vectara/open_ragbench) |
| **MTRAG**<br><sub>🟢 open<br>IBM Research (AI lab) · 842</sub> | Jan&nbsp;7,&nbsp;2025 | Systems answer multi-turn conversational questions with retrieval across four domains; generation judged by human and automatic metrics. | [paper](https://arxiv.org/abs/2501.03468) · [code](https://github.com/IBM/mt-rag-benchmark) |
| **FACTS Grounding**<br><sub>🟢 open<br>Google DeepMind; Google Research (AI lab) · 1,719 examples</sub> | Jan&nbsp;6,&nbsp;2025 | Long documents with user requests; responses must be fully grounded in the document, judged by several LLM judges. | [paper](https://arxiv.org/abs/2501.03200) · [data](https://huggingface.co/datasets/google/FACTS-grounding-public) · [site](https://www.kaggle.com/benchmarks/google/facts-grounding) |

## Long-form and multi-turn factuality

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **HalluHard**<br><sub>🟢 open<br>EPFL; ELLIS Institute Tübingen (academia) · 950 seed questions</sub> | Feb&nbsp;1,&nbsp;2026 | Multi-turn legal, research, medical and coding conversations requiring inline citations, checked against fetched sources for support. | [paper](https://arxiv.org/abs/2602.01031) · [code](https://github.com/epfml/halluhard) · [data](https://huggingface.co/datasets/dyfan/halluhard-seed-questions) |
| **HaluMem**<br><sub>🟢 open<br>MemTensor; Harbin Engineering University (company)</sub> | Nov&nbsp;5,&nbsp;2025 | Locates hallucinations in agent memory systems through memory extraction, updating and question-answering tasks on long user dialogues. | [paper](https://arxiv.org/abs/2511.03506) · [code](https://github.com/MemTensor/HaluMem) · [data](https://huggingface.co/datasets/IAAR-Shanghai/HaluMem) |
| **FACTORY**<br><sub>🟢 open<br>Meta FAIR (AI lab)</sub> | Jul&nbsp;31,&nbsp;2025 | Human-verified fact-seeking prompts for long-form answers that cover long-tail facts; claim-level factual precision. | [paper](https://arxiv.org/abs/2508.00109) · [data](https://huggingface.co/datasets/facebook/FACTORY) |
| **FactRBench**<br><sub>🟢 open<br>University of Michigan (academia)</sub> | May&nbsp;14,&nbsp;2025 | Long-form prompts with reference fact sets so responses are scored on both factual precision and recall. | [paper](https://arxiv.org/abs/2505.09701) · [data](https://huggingface.co/datasets/launch/FactRBench) |

## Short-form recall and abstention

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **KGHaluBench**<br><sub>🔒 closed<br>Newcastle University; Sage Group (academia)</sub> | Feb&nbsp;23,&nbsp;2026 | Knowledge-graph-generated questions of estimated difficulty that measure breadth and depth of knowledge and classify hallucination types. | [paper](https://arxiv.org/abs/2602.19643) · [code](https://github.com/c0037654Newcastle/KGHaluBench) |
| **AA-Omniscience** ★<br><sub>🟡 partial<br>Artificial Analysis (company) · 6,000 questions</sub> | Nov&nbsp;17,&nbsp;2025 | Knowledge questions across many domains where wrong answers cost points and abstaining costs nothing; reports an index and hallucination rate. | [paper](https://arxiv.org/abs/2511.13029) · [data](https://huggingface.co/datasets/ArtificialAnalysis/AA-Omniscience-Public) · [site](https://artificialanalysis.ai/evaluations/omniscience) |
| **SimpleQA Verified** ★<br><sub>🟢 open<br>Google DeepMind; Google Research (AI lab) · 1,000 questions</sub> | Sep&nbsp;9,&nbsp;2025 | Cleaned, deduplicated and rebalanced subset of SimpleQA for measuring parametric knowledge; graded answers yield an F1 score. | [paper](https://arxiv.org/abs/2509.07968) · [data](https://huggingface.co/datasets/google/simpleqa-verified) · [site](https://www.kaggle.com/benchmarks/deepmind/simpleqa-verified) |
| **AbstentionBench**<br><sub>🟢 open<br>Meta FAIR (AI lab) · 20 datasets</sub> | Jun&nbsp;10,&nbsp;2025 | Twenty datasets of unanswerable, underspecified, false-premise and outdated questions where the right move is to abstain; abstention recall. | [paper](https://arxiv.org/abs/2506.09038) · [code](https://github.com/facebookresearch/AbstentionBench) · [data](https://huggingface.co/datasets/facebook/AbstentionBench) |

## Hallucination and citation detection

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **CiteEval**<br><sub>🟢 open<br>Amazon (AI lab)</sub> | Jun&nbsp;2,&nbsp;2025 | Principle-driven benchmark and metric for judging citation quality in source-attributed answers; agreement with human judgments. | [paper](https://arxiv.org/abs/2506.01829) · [code](https://github.com/amazon-science/CiteEval) |
| **Mu-SHROOM**<br><sub>🟢 open<br>University of Helsinki (academia)</sub> | Apr&nbsp;16,&nbsp;2025 | SemEval-2025 shared task: mark hallucinated spans in model answers across 14 languages; span-level IoU and correlation. | [paper](https://arxiv.org/abs/2504.11975) |
| **MEMERAG**<br><sub>🟢 open<br>Amazon (AI lab)</sub> | Feb&nbsp;24,&nbsp;2025 | Automatic RAG evaluators judge faithfulness and relevance of answers in several languages; agreement with expert human labels. | [paper](https://arxiv.org/abs/2502.17163) · [code](https://github.com/amazon-science/MEMERAG) |

## Hallucination suites

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **FACTS Benchmark Suite**<br><sub>🟢 open<br>Google DeepMind; Kaggle (AI lab) · 3,513 examples</sub> | Dec&nbsp;11,&nbsp;2025 | Combines grounding, parametric recall, search-assisted and image-based factuality tests into one averaged FACTS score with private sets. | [paper](https://arxiv.org/abs/2512.10791) · [site](https://www.kaggle.com/benchmarks/google/facts) |
| **HalluLens**<br><sub>🟢 open<br>Meta FAIR (AI lab)</sub> | Apr&nbsp;24,&nbsp;2025 | Taxonomy-based suite of dynamically generated extrinsic and intrinsic hallucination tasks, including refusal and false-premise cases. | [paper](https://arxiv.org/abs/2504.17550) · [code](https://github.com/facebookresearch/HalluLens) |
| **HALoGEN**<br><sub>🟢 open<br>University of Washington (academia) · 10,923 prompts</sub> | Jan&nbsp;14,&nbsp;2025 | Prompts in nine domains (code, citations, summaries and more) with automatic verifiers that check atomic generated facts. | [paper](https://arxiv.org/abs/2501.08292) · [code](https://github.com/AbhilashaRavichander/HALoGEN) · [data](https://huggingface.co/datasets/lasha-nlp/HALoGEN-prompts) |
