# World Models & Physical Video

Whether generated worlds and videos follow physics, and world models used to train or test agents.

22 benchmarks (22 open, 0 partial, 0 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=world-models)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Robot and driving world models](#robot-and-driving-world-models) (7) · [Physics in video generation](#physics-in-video-generation) (5) · [Physical reasoning in video](#physical-reasoning-in-video) (4) · [Interactive and 3D generation](#interactive-and-3d-generation) (3) · [Simulating agent actions](#simulating-agent-actions) (3)

## Robot and driving world models

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **WorldArena**<br><sub>🟢 open<br>Tsinghua University (academia)</sub> | Feb&nbsp;9,&nbsp;2026 | Evaluates embodied world models on video perception quality and functional utility as data engines, policy evaluators and planners; version 2.0 in May 2026. | [paper](https://arxiv.org/abs/2602.08971) · [site](https://world-arena.ai/) |
| **RBench (robot video generation)**<br><sub>🟢 open<br>Peking University; ByteDance Seed (academia)</sub> | Jan&nbsp;21,&nbsp;2026 | Video generators produce robot interaction videos across five task domains and four embodiments; scored on task completion and physical plausibility. | [paper](https://arxiv.org/abs/2601.15282) · [code](https://github.com/DAGroup-PKU/ReVidgen) · [site](https://dagroup-pku.github.io/ReVidgen.github.io/) |
| **DrivingGen**<br><sub>🟢 open<br>University of Toronto; CUHK MMLab (academia)</sub> | Jan&nbsp;4,&nbsp;2026 | Generative driving video models are scored on visual realism, trajectory plausibility, temporal consistency and controllability across diverse driving conditions. | [paper](https://arxiv.org/abs/2601.01528) · [site](https://drivinggen-bench.github.io/) |
| **World-in-World**<br><sub>🟢 open · 🤖 agent<br>Johns Hopkins University (academia)</sub> | Oct&nbsp;20,&nbsp;2025 | Generative world models plug into agents doing navigation, question answering and manipulation in closed loop; scored by downstream task success. | [paper](https://arxiv.org/abs/2510.18135) · [code](https://github.com/World-In-World/world-in-world) · [site](https://world-in-world.github.io/) |
| **WorldEval**<br><sub>🟢 open · 🤖 agent<br>Midea Group; East China Normal University (company)</sub> | May&nbsp;25,&nbsp;2025 | Uses action-conditioned world models to roll out real-robot policies, checking that predicted success rankings match real-world evaluation. | [paper](https://arxiv.org/abs/2505.19017) · [code](https://github.com/liyaxuanliyaxuan/Worldeval) · [site](https://worldeval.github.io/) |
| **DreamGen Bench**<br><sub>🟢 open<br>NVIDIA (AI lab)</sub> | May&nbsp;19,&nbsp;2025 | Video world models generate robot task videos scored on instruction following and physics following; scores track downstream robot-policy success. | [paper](https://arxiv.org/abs/2505.12705) · [code](https://github.com/NVIDIA/GR00T-Dreams) · [site](https://research.nvidia.com/labs/gear/dreamgen) |
| **EWMBench**<br><sub>🟢 open<br>AgiBot (company)</sub> | May&nbsp;14,&nbsp;2025 | Action- or language-conditioned robot manipulation videos from world models are scored on scene consistency, motion correctness and semantic alignment. | [paper](https://arxiv.org/abs/2505.09694) · [code](https://github.com/AgibotTech/EWMBench) |

## Physics in video generation

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **PAI-Bench**<br><sub>🟢 open<br>Georgia Tech; Carnegie Mellon University (academia) · 2808</sub> | Dec&nbsp;1,&nbsp;2025 | 2,808 real-world cases test video generators and video-understanding models on physical plausibility in robotics, driving and physics; VQA-based and quality scores. | [paper](https://arxiv.org/abs/2512.01989) · [code](https://github.com/SHI-Labs/physical-ai-bench) · [site](https://research.nvidia.com/labs/cosmos-lab/pbench/) |
| **VBench-2.0**<br><sub>🟢 open<br>Shanghai AI Laboratory; Nanyang Technological University (nonprofit)</sub> | Mar&nbsp;27,&nbsp;2025 | Extends VBench to physics, commonsense, human fidelity, controllability and creativity, scoring generated videos with VLM- and LLM-based evaluators. | [paper](https://arxiv.org/abs/2503.21755) · [code](https://github.com/Vchitect/VBench) · [site](https://vchitect.github.io/VBench-2.0-project/) |
| **VideoPhy-2**<br><sub>🟢 open<br>UCLA; Google Research (academia)</sub> | Mar&nbsp;9,&nbsp;2025 | Text-to-video models render action-centric prompts; human and automatic raters score semantic adherence and physical commonsense, including rule violations. | [paper](https://arxiv.org/abs/2503.06800) · [code](https://github.com/Hritikbansal/videophy) · [data](https://huggingface.co/datasets/videophysics/videophy2_test) · [site](https://videophy2.github.io/) |
| **WorldModelBench**<br><sub>🟢 open<br>UC Berkeley; NVIDIA; MIT (academia)</sub> | Feb&nbsp;28,&nbsp;2025 | Video generators produce clips for robotics, driving and other domains; a fine-tuned judge scores instruction following, physics adherence and commonsense. | [paper](https://arxiv.org/abs/2502.20694) · [code](https://github.com/WorldModelBench-Team/WorldModelBench) · [data](https://huggingface.co/datasets/Efficient-Large-Model/worldmodelbench) · [site](https://worldmodelbench-team.github.io/) |
| **Physics-IQ** ★<br><sub>🟢 open<br>Google DeepMind (AI lab)</sub> | Jan&nbsp;14,&nbsp;2025 | Video models continue real recorded physics experiments (fluids, optics, mechanics); predictions scored against ground-truth footage with motion-based physics metrics. | [paper](https://arxiv.org/abs/2501.09038) · [code](https://github.com/google-deepmind/physics-IQ-benchmark) · [site](https://physics-iq.github.io/) |

## Physical reasoning in video

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **CausalVQA**<br><sub>🟢 open<br>Meta FAIR (AI lab)</sub> | Jun&nbsp;11,&nbsp;2025 | Real-world videos with counterfactual, hypothetical, anticipation, planning and descriptive questions test causal physical reasoning; scored by paired accuracy. | [paper](https://arxiv.org/abs/2506.09943) · [code](https://github.com/facebookresearch/CausalVQA) |
| **IntPhys 2**<br><sub>🟢 open<br>Meta FAIR (AI lab)</sub> | Jun&nbsp;11,&nbsp;2025 | Videos of physically possible and impossible events testing intuitive physics such as permanence and solidity; detection accuracy. | [paper](https://arxiv.org/abs/2506.09849) · [code](https://github.com/facebookresearch/IntPhys2) · [data](https://huggingface.co/datasets/facebook/IntPhys2) |
| **Minimal Video Pairs (MVPBench)** ★<br><sub>🟢 open<br>Meta FAIR (AI lab)</sub> | Jun&nbsp;11,&nbsp;2025 | Pairs of near-identical videos with opposite answers test video-language models on physical understanding without shortcuts; scored by paired accuracy. | [paper](https://arxiv.org/abs/2506.09987) · [code](https://github.com/facebookresearch/minimal_video_pairs) · [data](https://huggingface.co/datasets/facebook/minimal_video_pairs) |
| **WorldPrediction**<br><sub>🟢 open<br>Meta FAIR; HKUST (AI lab)</sub> | Jun&nbsp;4,&nbsp;2025 | Given start and end states in video, models pick the correct action or action sequence among distractors; scored by accuracy. | [paper](https://arxiv.org/abs/2506.04363) · [site](https://worldprediction.github.io/) |

## Interactive and 3D generation

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **WorldMark**<br><sub>🟢 open<br>Alaya Lab; The University of Tokyo; Shanghai Innovation Institute (company)</sub> | Apr&nbsp;23,&nbsp;2026 | Common action protocol for interactive image-to-video world models, scoring action following, memory and visual quality, plus an online pairwise arena. | [paper](https://arxiv.org/abs/2604.21686) · [code](https://github.com/AlayaLab/WorldMark) · [site](https://alayalab.github.io/WorldMark/) |
| **Omni-WorldBench**<br><sub>🟢 open<br>Alibaba (AMAP); Chinese Academy of Sciences; Beihang University (AI lab)</sub> | Mar&nbsp;23,&nbsp;2026 | Tests whether video and 3D world models respond faithfully to interaction actions over time; scored on interactive response, consistency and quality. | [paper](https://arxiv.org/abs/2603.22212) · [code](https://github.com/AMAP-ML/Omni-WorldBench) |
| **WorldScore**<br><sub>🟢 open<br>Stanford University (academia) · 3000</sub> | Apr&nbsp;1,&nbsp;2025 | 3,000 next-scene generation tasks with camera-trajectory layouts evaluate 3D, 4D and video world generators on controllability, quality and dynamics. | [paper](https://arxiv.org/abs/2504.00983) · [code](https://github.com/haoyi-duan/WorldScore) · [site](https://haoyi-duan.github.io/WorldScore/) |

## Simulating agent actions

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **GlobeBench**<br><sub>🟢 open<br>Patronus AI (company) · 1632</sub> | Oct&nbsp;15,&nbsp;2026 | Given an agent trajectory and next action, the model predicts the resulting environment state; deterministic checks plus LLM judge score it. | [paper](https://arxiv.org/abs/2610.22708) · [data](https://huggingface.co/datasets/PatronusAI/globebench) · [site](https://www.patronus.ai/benchmarks) |
| **AgentWorldBench**<br><sub>🟢 open<br>Alibaba Qwen (AI lab)</sub> | Jun&nbsp;23,&nbsp;2026 | Models predict environment observations for real agent trajectories from Toolathlon, Terminal-Bench and OSWorld; scored on five quality dimensions against ground truth. | [paper](https://arxiv.org/abs/2606.24597) · [code](https://github.com/QwenLM/Qwen-AgentWorld) · [data](https://huggingface.co/datasets/Qwen/AgentWorldBench) |
| **World Reasoning Arena (WR-Arena)**<br><sub>🟢 open<br>MBZUAI (Institute of Foundation Models) (academia)</sub> | Mar&nbsp;26,&nbsp;2026 | Evaluates world models on multi-step action simulation fidelity, long-horizon forecasting and simulative reasoning for planning, beyond visual fidelity. | [paper](https://arxiv.org/abs/2603.25887) · [code](https://github.com/MBZUAI-IFM/WR-Arena) |
