# Robot Manipulation & Control

Vision-language-action models and robot policies, in simulation and on real robots.

35 benchmarks (22 open, 8 partial, 5 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=robotics)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [LLM agents controlling robots](#llm-agents-controlling-robots) (7) · [Tabletop and dexterous manipulation](#tabletop-and-dexterous-manipulation) (7) · [Real-robot evaluation](#real-robot-evaluation) (6) · [Household and mobile manipulation](#household-and-mobile-manipulation) (5) · [Simulation platforms and suites](#simulation-platforms-and-suites) (4) · [Real-to-sim evaluation](#real-to-sim-evaluation) (3) · [Robustness and generalization](#robustness-and-generalization) (3)

## LLM agents controlling robots

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **AgentDexBench**<br><sub>🔒 closed · 🤖 agent<br>Collinear AI (company) · 25 tasks</sub> | Dec&nbsp;3,&nbsp;2026 | LLM agents set every joint target of a simulated five-fingered robot hand from camera images to do kitchen tasks; scored by pass rate. | [site](https://blog.collinear.ai/p/agentdexbench) |
| **AA-Robotics-Sim** ★<br><sub>🔒 closed · 🤖 agent<br>Artificial Analysis (company)</sub> | Nov&nbsp;25,&nbsp;2026 | Tests whether language models can drive a simulated humanoid robot to complete tasks. | [site](https://artificialanalysis.ai/articles) |
| **Dual-Arm Sim**<br><sub>🟡 partial · 🤖 agent<br>micro1 (company)</sub> | Oct&nbsp;30,&nbsp;2026 | Models control simulated robot arms in an operating room from images and sensors; steps scored against simulator ground truth, including safety. | [data](https://huggingface.co/datasets/micro1-inc/Dual-ArmSim) · [site](https://www.micro1.ai/benchmarks/dual-arm-sim) |
| **Robo-bench** ★<br><sub>🟡 partial · 🤖 agent<br>Vals AI (company) · 24</sub> | Oct&nbsp;13,&nbsp;2026 | Agents control a simulated robot arm or humanoid from motor commands and camera images in real time, scored by milestones per task. | [code](https://github.com/vals-ai/robo-bench-public) · [site](https://www.vals.ai/benchmarks/robo_bench) |
| **Drone-Bench**<br><sub>🔒 closed · 🤖 agent<br>Andon Labs (company) · 5</sub> | Jul&nbsp;2026 | Models write code so a low-cost drone reconstructs, localizes, navigates an office, detects and follows a person; scored against a human baseline. | [paper](https://andonlabs.com/docs/Drone_Bench.pdf) · [site](https://andonlabs.com/evals/drone-bench) |
| **CaP-X**<br><sub>🟢 open · 🤖 agent<br>UC Berkeley; NVIDIA; Stanford University (academia)</sub> | Mar&nbsp;23,&nbsp;2026 | Frontier LLMs and VLMs control robots by writing and running programs over perception and control primitives (CaP-Bench); scored by task success. | [paper](https://arxiv.org/abs/2603.22435) · [site](https://capgym.github.io/) |
| **Butter-Bench**<br><sub>🔒 closed · 🤖 agent<br>Andon Labs (company)</sub> | Oct&nbsp;23,&nbsp;2025 | An LLM directs a real household robot through practical errands such as finding and delivering butter; success compared with human operators. | [paper](https://arxiv.org/abs/2510.21860) · [site](https://andonlabs.com/evals/butter-bench) |

## Tabletop and dexterous manipulation

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **BiDex-100**<br><sub>🟢 open · 🤖 agent<br>Robbyant (Ant Group); Zhejiang University (AI lab) · 100+</sub> | Oct&nbsp;18,&nbsp;2026 | Over 100 simulated tasks for two dexterous robot hands test bimanual action models; scored by task success rate. | [paper](https://arxiv.org/abs/2610.25459) · [code](https://github.com/robbyant-research/BiDex-100) · [data](https://huggingface.co/datasets/Robbyant-Research/BiDex-100) · [site](https://robbyant-research.github.io/BiDex-100/) |
| **Assemble Bench**<br><sub>🟢 open · 🤖 agent<br>HUD (company) · 14 tasks</sub> | Jul&nbsp;31,&nbsp;2026 | Robot policies perform peg insertion, gear meshing and nut threading on a simulated NIST taskboard; scored on task success. | [code](https://github.com/hud-evals/assemble-bench) · [data](https://huggingface.co/datasets/hud-evals/AssembleBench) · [site](https://www.hud.ai/blog/assemble-benchmark) |
| **RoboMME**<br><sub>🟢 open · 🤖 agent<br>University of Michigan; Stanford University (academia) · 16</sub> | Mar&nbsp;4,&nbsp;2026 | Sixteen history-dependent manipulation tasks (counting, occlusion, sequencing) test memory in VLA policies; scored by success rate. | [paper](https://arxiv.org/abs/2603.04639) · [code](https://github.com/RoboMME/robomme_benchmark) · [site](https://robomme.github.io/) |
| **RoboTwin 2.0** ★<br><sub>🟢 open · 🤖 agent<br>The University of Hong Kong; Shanghai AI Laboratory (academia) · 50</sub> | Jun&nbsp;22,&nbsp;2025 | Dual-arm policies perform 50 bimanual tasks across five embodiments under strong domain randomization; scored by success rate in clean and randomized settings. | [paper](https://arxiv.org/abs/2506.18088) · [code](https://github.com/RoboTwin-Platform/RoboTwin) · [site](https://robotwin-platform.github.io/) |
| **RoboCerebra**<br><sub>🟢 open · 🤖 agent<br>Beihang University; National University of Singapore (academia)</sub> | Jun&nbsp;7,&nbsp;2025 | Long-horizon household manipulation episodes chain several subgoals to test planning-plus-control systems; scored by subgoal and task success. | [paper](https://arxiv.org/abs/2506.06677) · [code](https://github.com/buaa-colalab/RoboCerebra) · [data](https://huggingface.co/datasets/qiukingballball/RoboCerebraBench) · [site](https://robocerebra.github.io/) |
| **LIBERO** ★<br><sub>🟢 open · 🤖 agent<br>UT Austin; Tsinghua University (academia) · 130</sub> | Jun&nbsp;5,&nbsp;2023 | Robot policies solve 130 language-conditioned tabletop and kitchen manipulation tasks in four suites; scored by task success rate. | [paper](https://arxiv.org/abs/2306.03310) · [code](https://github.com/Lifelong-Robot-Learning/LIBERO) · [site](https://libero-project.github.io/) |
| **CALVIN** ★<br><sub>🟢 open · 🤖 agent<br>University of Freiburg (academia) · 34</sub> | Dec&nbsp;6,&nbsp;2021 | Policies chain up to five language-instructed manipulation subtasks in a row; scored by average number of consecutive subtasks completed. | [paper](https://arxiv.org/abs/2112.03227) · [code](https://github.com/mees/calvin) · [site](http://calvin.cs.uni-freiburg.de/) |

## Real-robot evaluation

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **RoboDojo** ★<br><sub>🟢 open · 🤖 agent<br>The University of Hong Kong; UC Berkeley; Tsinghua University (academia) · 60</sub> | Jul&nbsp;5,&nbsp;2026 | Generalist manipulation policies or LLM agents perform 42 Isaac Sim tasks and 18 real bimanual tasks, scored by success rate and progress. | [paper](https://arxiv.org/abs/2607.04434) · [code](https://github.com/RoboDojo-Benchmark/RoboDojo) · [site](https://robodojo-benchmark.com/) |
| **PhAIL (Physical AI Leaderboard)**<br><sub>🟡 partial · 🤖 agent<br>Positronic Robotics (company)</sub> | Mar&nbsp;31,&nbsp;2026 | Submitted robot policies and models run real Franka tasks and partner simulations; ranked by reliability and throughput against a human operator. | [paper](https://arxiv.org/abs/2605.29710) · [site](https://phail.ai/) |
| **RoboChallenge**<br><sub>🟡 partial · 🤖 agent<br>Dexmal; Hugging Face (company) · 30</sub> | Oct&nbsp;20,&nbsp;2025 | Online service runs submitted policies on real robots (Table30, then Table30 V2) across several arm types; scored by success rate and staged progress. | [paper](https://arxiv.org/abs/2510.17950) · [data](https://huggingface.co/RoboChallenge) · [site](https://robochallenge.ai/) |
| **RoboArena** ★<br><sub>🟡 partial · 🤖 agent<br>UC Berkeley; Stanford University; University of Washington (academia)</sub> | Jun&nbsp;22,&nbsp;2025 | Distributed volunteers run pairwise A/B comparisons of generalist DROID-platform policies on real robots in varied scenes; policies ranked by Elo-style scores. | [paper](https://arxiv.org/abs/2506.18123) · [site](https://robo-arena.github.io/) |
| **AgiBot World Challenge**<br><sub>🟡 partial · 🤖 agent<br>AgiBot; OpenDriveLab (company)</sub> | May&nbsp;2025 | Annual competition (IROS 2025, ICRA 2026) with manipulation or reasoning-to-action tracks on AgiBot robots and a world-model prediction track; real-robot finals. | [data](https://huggingface.co/agibot-world) · [site](https://agibot.com/article/231/detail/42.html) |
| **AutoEval**<br><sub>🟡 partial · 🤖 agent<br>UC Berkeley (academia)</sub> | Mar&nbsp;31,&nbsp;2025 | Always-on real robot cells with learned success detectors and automatic resets evaluate submitted manipulation policies; scored by success rate. | [paper](https://arxiv.org/abs/2503.24278) · [code](https://github.com/zhouzypaul/auto_eval) · [site](https://auto-eval.github.io/) |

## Household and mobile manipulation

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **HUMANO**<br><sub>🟢 open · 🤖 agent<br>Symbiosis Robotics (company) · 100</sub> | Nov&nbsp;30,&nbsp;2026 | Generalist humanoid policies attempt 100 whole-body loco-manipulation tasks in eight capability suites with out-of-distribution factors; scored by success. | [paper](https://arxiv.org/abs/2611.41337) · [site](https://symbiosis-robotics.github.io/HUMANO/) |
| **RoboCasa365**<br><sub>🟢 open · 🤖 agent<br>UT Austin; NVIDIA (academia) · 365</sub> | Mar&nbsp;4,&nbsp;2026 | Generalist robot policies attempt 365 everyday tasks across 2,500 procedurally generated kitchens; scored by task success rate. | [paper](https://arxiv.org/abs/2603.04356) · [code](https://github.com/robocasa/robocasa) · [site](https://robocasa.ai/) |
| **BEHAVIOR Challenge**<br><sub>🟡 partial · 🤖 agent<br>Stanford University (academia) · 100</sub> | Sep&nbsp;2,&nbsp;2025 | Whole-body robots complete full-length household tasks in BEHAVIOR-1K (50 in 2025, 100 in 2026); ranked by task success with partial goal credit. | [code](https://github.com/StanfordVL/BEHAVIOR-1K) · [site](https://behavior.stanford.edu/challenge/) |
| **RoboCasa** ★<br><sub>🟢 open · 🤖 agent<br>UT Austin; NVIDIA (academia) · 100</sub> | Jun&nbsp;4,&nbsp;2024 | Mobile manipulators perform atomic and composite kitchen tasks across procedurally generated kitchens; scored by task success rate. | [paper](https://arxiv.org/abs/2406.02523) · [code](https://github.com/robocasa/robocasa) · [site](https://robocasa.ai/) |
| **BEHAVIOR-1K** ★<br><sub>🟢 open · 🤖 agent<br>Stanford University (academia) · 1000</sub> | Dec&nbsp;2022 | Embodied agents perform 1,000 everyday household activities in realistic OmniGibson scenes; scored by satisfied BDDL goal conditions. | [paper](https://arxiv.org/abs/2403.09227) · [code](https://github.com/StanfordVL/BEHAVIOR-1K) · [site](https://behavior.stanford.edu/) |

## Simulation platforms and suites

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **RoboLab**<br><sub>🟢 open · 🤖 agent<br>NVIDIA (AI lab) · 120</sub> | Apr&nbsp;10,&nbsp;2026 | High-fidelity Isaac Sim benchmark of 120 tabletop tasks built to avoid train-test overlap; policies scored by success and subtask progress on a leaderboard. | [paper](https://arxiv.org/abs/2604.09860) · [code](https://github.com/NVLabs/RoboLab) · [site](https://research.nvidia.com/labs/srl/projects/robolab/) |
| **MolmoSpaces**<br><sub>🟢 open · 🤖 agent<br>Allen Institute for AI (nonprofit)</sub> | Feb&nbsp;11,&nbsp;2026 | Open ecosystem of 230k+ indoor environments for benchmarking robot navigation and manipulation policies; public leaderboard scored by task success. | [paper](https://arxiv.org/abs/2602.11337) · [code](https://github.com/allenai/molmospaces) · [site](https://molmospaces.allen.ai/leaderboard) |
| **Isaac Lab-Arena**<br><sub>🟢 open · 🤖 agent<br>NVIDIA; Lightwheel (AI lab)</sub> | Jan&nbsp;5,&nbsp;2026 | Open-source framework for large-scale simulated evaluation of generalist robot policies, with 250+ partner tasks and LeRobot integration; scored by task success. | [code](https://github.com/isaac-sim/IsaacLab-Arena) · [site](https://developer.nvidia.com/blog/simplify-generalist-robot-policy-evaluation-in-simulation-with-nvidia-isaac-lab-arena/) |
| **RoboFinals**<br><sub>🔒 closed · 📣 announced · 🤖 agent<br>Lightwheel (company) · 100</sub> | Dec&nbsp;4,&nbsp;2025 | Simulation evaluation platform with a 100-task suite (RoboFinals-100) across arms, mobile manipulators and humanoids, offered to frontier robotics labs. | [site](https://lightwheel.ai/robofinals) |

## Real-to-sim evaluation

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Genie Sim Benchmark**<br><sub>🟢 open · 🤖 agent<br>AgiBot (company)</sub> | Nov&nbsp;11,&nbsp;2026 | Paired real and simulated tasks in AgiBot Genie Sim test whether simulated scores of fine-tuned policies match real-robot scores. | [paper](https://arxiv.org/abs/2611.15020) · [code](https://github.com/AgibotTech/genie_sim) |
| **PolaRiS**<br><sub>🟢 open · 🤖 agent<br>University of Washington; UC Berkeley; Physical Intelligence (academia)</sub> | Dec&nbsp;18,&nbsp;2025 | Reconstructs real scenes as simulation environments to evaluate generalist DROID-style policies, validated by correlation with real-world success rates. | [paper](https://arxiv.org/abs/2512.16881) · [code](https://github.com/arhanjain/polaris) · [site](https://polaris-evals.github.io/) |
| **SimplerEnv** ★<br><sub>🟢 open · 🤖 agent<br>UC San Diego; Stanford University; Google DeepMind (academia)</sub> | May&nbsp;9,&nbsp;2024 | Simulated replicas of Google Robot and WidowX setups evaluate real-world manipulation policies; success rates are checked to correlate with real-robot results. | [paper](https://arxiv.org/abs/2405.05941) · [code](https://github.com/simpler-env/SimplerEnv) · [site](https://simpler-env.github.io/) |

## Robustness and generalization

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **VLA-Arena**<br><sub>🟢 open · 🤖 agent<br>Peking University; Beijing Academy of Artificial Intelligence (academia)</sub> | Dec&nbsp;27,&nbsp;2025 | Manipulation tasks graded on task-structure, language and visual difficulty axes map where VLA policies break; scored by success per difficulty level. | [paper](https://arxiv.org/abs/2512.22539) · [code](https://github.com/PKU-Alignment/VLA-Arena) · [site](https://vla-arena.github.io/) |
| **LIBERO-Plus**<br><sub>🟢 open · 🤖 agent<br>Fudan University; National University of Singapore; Tongji University (academia) · ~10,000</sub> | Oct&nbsp;15,&nbsp;2025 | About 10,000 perturbed LIBERO variants along seven axes (camera, lighting, layout, language, noise) test whether VLA success survives; scored by success rate. | [paper](https://arxiv.org/abs/2510.13626) · [code](https://github.com/sylvestf/LIBERO-plus) |
| **LIBERO-PRO**<br><sub>🟢 open · 🤖 agent<br>Huazhong University of Science and Technology (academia)</sub> | Oct&nbsp;4,&nbsp;2025 | Perturbs LIBERO objects, initial states, instructions and environments to separate memorization from generalization in VLA policies; scored by success rate. | [paper](https://arxiv.org/abs/2510.03827) · [code](https://github.com/Zxy-MLlab/LIBERO-PRO) |
