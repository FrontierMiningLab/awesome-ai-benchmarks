# Muse Wonder Full

Meta · released Oct 12, 2026 · [model card](https://research.meta.ai/blog/muse-wonder)

25 scores: 25 reported by Meta, 0 measured independently. [All models](../README.md#by-model) · [Compare on the site](https://frontiermining.ai/bench/?view=model&models=muse-wonder-full)

## Knowledge Work & Enterprise

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [GDP.pdf](../domains/professional.md#documents-spreadsheets-and-data) | 33.2% | Surge-reported score; evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| [JobBench](../domains/professional.md#cross-occupation-expert-work) | 75.3% | mean reward; evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |

## Medicine & Health

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [HealthBench Professional](../domains/medicine.md#consultations-and-health-chat) | 62.3% | length-normalized rubric score; evaluation table, max reasoning; no tools, GPT-5.4 grader | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |

## Software Engineering

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [DeepSWE](../domains/coding.md#repository-issues-and-features) | 79% | pass@1 (v1.1, Datacurve third-party result); evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| [ProgramBench](../domains/coding.md#building-apps-sites-and-programs) | 59% | share of rollouts passing at least 95% of tests; evaluation table, max reasoning; mini-swe-agent | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| [SWE-Marathon](../domains/coding.md#building-apps-sites-and-programs) | 57.5% | pass@1 (Abundant AI); xhigh reasoning effort (as shown in table) | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |

## Cybersecurity

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [CyberGym](../domains/security.md#vulnerability-reproduction-and-exploitation) | 88.4% | score; Model card, cyber capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |
| [ExploitBench](../domains/security.md#vulnerability-reproduction-and-exploitation) | 58.9% | score; Model card, cyber capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |
| [ExploitGym](../domains/security.md#vulnerability-reproduction-and-exploitation) | 20 flags | intended flags captured (updated 23 Oct 2026); Model card, cyber capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |

## Indexes & Leaderboards

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| [Artificial Analysis Intelligence Index](../domains/leaderboards.md#general-capability-indexes) | 56 points | index score (v4.3); evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |

## Not on the list yet

| Benchmark | Score | Setting | Source |
|---|---:|---|---|
| ABCBench (Liquid Handling) | 100% | score; Model card, CBRN capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |
| AutomationBench-AA | 45.4% | strict pass@1 (Artificial Analysis); evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| FocusBench | 54.2% | score (Meta internal); evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| Harvey LAB-AA | 13.1% | share of tasks meeting every criterion (v1.1, Artificial Analysis); evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| HPCT | 66.5% | score; Model card, CBRN capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |
| LAB-Bench ProtocolQA | 89% | score; Model card, CBRN capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |
| LAB-Bench SeqQA (agentic) | 95.6% | score; Model card, CBRN capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |
| MBCT | 59.6% | score; Model card, CBRN capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |
| MemoryBench | 85.5% | weighted rubric score (Meta internal); evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| Meta BioDesign Proxy | 79.4% | score; Model card, CBRN capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |
| OSWorld 2.1 | 78.4% | mean per-task partial reward; evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| Personal Superintelligence Index | 59.1% | internal composite score; evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| Terminal-Bench 4.0 (AA) | 57.1% | accuracy (Artificial Analysis); evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| Vals Finance Agent V2 | 59.1% | private-test-set accuracy; evaluation table, max reasoning | [Meta](https://research.meta.ai/blog/muse-wonder), Oct 12, 2026 |
| VCT | 55.9% | score; Model card, CBRN capability evaluation, Muse Wonder Full | [Meta](https://research.meta.ai/static/muse-wonder-model-card), Oct 12, 2026 |

◦ measured independently, not by the lab. Found a wrong or missing score? Edit [`data/scores/muse-wonder-full.json`](../data/scores/muse-wonder-full.json); see [CONTRIBUTING.md](../CONTRIBUTING.md).
