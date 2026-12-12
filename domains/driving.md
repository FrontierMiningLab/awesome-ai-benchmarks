# Autonomous Driving

End-to-end and language-model driving, in closed loop and on real data.

11 benchmarks (8 open, 3 partial, 0 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=driving)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [End-to-end planning](#end-to-end-planning) (6) · [Vision-language reasoning](#vision-language-reasoning) (5)

## End-to-end planning

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **AlpaSim End-to-End Closed-Loop Challenge**<br><sub>🟡 partial · 🤖 agent<br>NVIDIA (AI lab)</sub> | Jun&nbsp;1,&nbsp;2026 | Driving policies run closed loop in reconstructed real-world scenes in AlpaSim; ranked by how long they drive without at-fault incidents. | [site](https://huggingface.co/spaces/nvidia/AlpasimE2EClosedLoopChallenge2026) |
| **Fail2Drive**<br><sub>🟢 open · 🤖 agent<br>University of Tübingen (academia) · 200</sub> | Apr&nbsp;9,&nbsp;2026 | 200 paired CARLA routes with 17 new shift classes test whether driving agents generalize beyond training scenarios; scored by drop versus matched routes. | [paper](https://arxiv.org/abs/2604.08535) · [code](https://github.com/autonomousvision/fail2drive) |
| **NAVSIM v2 (pseudo-simulation)**<br><sub>🟢 open<br>University of Stuttgart; University of Tübingen; OpenDriveLab (academia)</sub> | Jun&nbsp;4,&nbsp;2025 | Adds synthetic follow-up observations to real logs so planners are scored on recovering from their own deviations; used in the 2025 Autonomous Grand Challenge. | [paper](https://arxiv.org/abs/2506.04218) · [code](https://github.com/autonomousvision/navsim) |
| **WOD-E2E**<br><sub>🟡 partial<br>Waymo (company) · 4021</sub> | Mar&nbsp;2025 | Camera-only models predict 5-second waypoints in 4,021 rare long-tail segments; ranked by a human Rater Feedback Score. | [paper](https://arxiv.org/abs/2510.26125) · [site](https://waymo.com/open/challenges/2025/e2e-driving/) |
| **NAVSIM** ★<br><sub>🟢 open<br>University of Tübingen; OpenDriveLab (Shanghai AI Lab); NVIDIA (academia)</sub> | Jun&nbsp;21,&nbsp;2024 | End-to-end planners output trajectories from real sensor logs, scored by a simulation-based driving score (PDM score) for safety, progress and comfort. | [paper](https://arxiv.org/abs/2406.15349) · [code](https://github.com/autonomousvision/navsim) |
| **Bench2Drive** ★<br><sub>🟢 open · 🤖 agent<br>Shanghai Jiao Tong University (academia) · 220</sub> | Jun&nbsp;6,&nbsp;2024 | End-to-end driving agents complete 220 short CARLA routes covering 44 interactive scenarios; scored by driving score, success rate and per-ability results. | [paper](https://arxiv.org/abs/2406.03877) · [code](https://github.com/Thinklab-SJTU/Bench2Drive) · [site](https://thinklab-sjtu.github.io/Bench2Drive/) |

## Vision-language reasoning

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Physical AI AV Reasoning Challenge**<br><sub>🟡 partial<br>NVIDIA (AI lab)</sub> | Jun&nbsp;1,&nbsp;2026 | Models reason in natural language about out-of-distribution, long-tail driving scenarios; submissions scored on a leaderboard. | [site](https://huggingface.co/spaces/nvidia/PhysicalAI-AV-OOD-Reasoning-Challenge-2026) |
| **nuReasoning**<br><sub>🟢 open<br>Motional; UCLA (company)</sub> | May&nbsp;29,&nbsp;2026 | Real long-tail driving scenes with reasoning annotations test commonsense, spatial and interaction reasoning plus safe decisions; scored by QA and planning metrics. | [paper](https://arxiv.org/abs/2605.31572) · [code](https://github.com/nureasoning/nureasoning-devkit) · [data](https://huggingface.co/datasets/nureasoning/nuReasoning) · [site](https://nureasoning.github.io/) |
| **Bench2Drive-VL**<br><sub>🟢 open · 🤖 agent<br>Shanghai Jiao Tong University (academia)</sub> | Apr&nbsp;1,&nbsp;2026 | Vision-language driving models answer questions and act in closed-loop CARLA scenarios, testing reasoning under cumulative errors; scored by driving and QA metrics. | [paper](https://arxiv.org/abs/2604.01259) · [code](https://github.com/Thinklab-SJTU/Bench2Drive-VL) |
| **DriveAction**<br><sub>🟢 open<br>Li Auto (company)</sub> | Jun&nbsp;6,&nbsp;2025 | Vision-language-action models choose high-level driving actions in diverse real scenarios labeled by drivers; scored by action accuracy under several input settings. | [paper](https://arxiv.org/abs/2506.05667) · [data](https://huggingface.co/datasets/LiAuto-DriveAction/drive-action) |
| **DriveBench**<br><sub>🟢 open<br>National University of Singapore; UC Irvine; Shanghai AI Laboratory (academia)</sub> | Jan&nbsp;7,&nbsp;2025 | Vision-language models answer perception, prediction, planning and behavior questions under clean, corrupted and text-only inputs; scored with accuracy and GPT-based metrics. | [paper](https://arxiv.org/abs/2501.04003) · [data](https://huggingface.co/datasets/drive-bench/arena) · [site](https://drive-bench.github.io/) |
