# Games & Simulations

Games, business simulations and text worlds.

30 benchmarks (22 open, 2 partial, 6 closed). [All domains](../README.md#domains) · [Search and filter them on the site](https://frontiermining.ai/bench/?domain=games)

🟢 **open**: anyone can get the tasks · 🟡 **partial**: a public sample or split, the scored set held back · 🔒 **closed**: tasks private, only results published · 📣 **announced**: not out yet · 🤖 **agent**: the model acts over several steps · ★ **featured**: widely cited (major indexes, frontier model cards)

Sub-categories: [Video games](#video-games) (12) · [Board and card games](#board-and-card-games) (5) · [Building and management simulations](#building-and-management-simulations) (4) · [Minecraft](#minecraft) (3) · [Puzzles](#puzzles) (3) · [Text games](#text-games) (3)

## Video games

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **SpeedrunBench**<br><sub>🟢 open · 🤖 agent<br>Patronus AI; University of Washington; Institute of Science Tokyo (company) · 9 games</sub> | Oct&nbsp;6,&nbsp;2026 | Agents try to finish games as fast as possible; completion times are compared with best-known human speedrun records. | [paper](https://arxiv.org/abs/2610.08076) · [code](https://github.com/patronus-ai/speedrun_bench) · [data](https://huggingface.co/datasets/PatronusAI/speedrunbench) |
| **SpireClimb** ★<br><sub>🔒 closed · 🤖 agent<br>Epoch AI (nonprofit) · 135</sub> | Oct&nbsp;2026 | Models play Slay the Spire 1 and 2 at maximum difficulty through a computer-use harness, scored by averaged win rates. | [site](https://epoch.ai/benchmarks/spireclimb) |
| **CUA-bench** ★<br><sub>🟡 partial · 🤖 agent<br>Vals AI (company) · 6 games</sub> | Sep&nbsp;18,&nbsp;2026 | Agent plays commercial video games in real time using only screen, keyboard and mouse; scored on ordered milestone ladders per game. | [site](https://www.vals.ai/benchmarks/cua_bench) |
| **CUA-bench Game** ★<br><sub>🟡 partial · 🤖 agent<br>Vals AI (company) · 6</sub> | Sep&nbsp;18,&nbsp;2026 | Agents play six commercial video games using only screen pixels, keyboard and mouse, scored on ordered milestone ladders; three games held out. | [site](https://www.vals.ai/benchmarks/cua_bench) |
| **OmniGameArena**<br><sub>🟢 open · 🤖 agent<br>University of Hong Kong; Chinese University of Hong Kong; Tsinghua University (academia) · 12 games</sub> | Jun&nbsp;8,&nbsp;2026 | Real-time Unreal Engine 5 games in solo, versus and co-op modes for VLM agents; tracks scores and improvement across reflection rounds. | [paper](https://arxiv.org/abs/2606.09826) · [code](https://github.com/mxlin043/OmniGameArena) |
| **GVGAI-LLM**<br><sub>🟢 open · 🤖 agent<br>New York University (academia) · 118 games</sub> | Aug&nbsp;11,&nbsp;2025 | Arcade games from the General Video Game AI framework rendered as ASCII for LLMs, with new games and levels easy to generate. | [paper](https://arxiv.org/abs/2508.08501) · [code](https://github.com/doveliyuchen/GVGAI_GYM) |
| **PokéAgent Challenge**<br><sub>🟢 open · 🤖 agent<br>Princeton University; UT Austin; Google DeepMind (academia)</sub> | Jul&nbsp;2025 | NeurIPS 2025 competition with competitive Pokémon battling under partial observability and long-horizon RPG speedrunning. | [code](https://github.com/sethkarten/pokeagent-speedrun) · [site](https://pokeagent.github.io/) |
| **Orak**<br><sub>🟢 open · 🤖 agent<br>KRAFTON; NVIDIA; Seoul National University (company) · 12 games</sub> | Jun&nbsp;4,&nbsp;2025 | Popular video games spanning major genres exposed to LLM agents through MCP interfaces; per-game scores aggregated into rankings. | [paper](https://arxiv.org/abs/2506.03610) · [code](https://github.com/krafton-ai/Orak) · [data](https://huggingface.co/datasets/KRAFTON/Orak) |
| **VideoGameBench**<br><sub>🟢 open · 🤖 agent<br>Princeton University (academia) · 10 games</sub> | May&nbsp;23,&nbsp;2025 | Vision-language models play 1990s Game Boy and MS-DOS games in real time from screen pixels; scored by checkpoints reached. | [paper](https://arxiv.org/abs/2505.18134) · [code](https://github.com/alexzhang13/videogamebench) · [site](https://www.vgbench.com/) |
| **lmgame-Bench**<br><sub>🟢 open · 🤖 agent<br>UC San Diego; MBZUAI (academia)</sub> | May&nbsp;21,&nbsp;2025 | Platformer, puzzle and narrative games behind a Gym-style API with optional perception and memory scaffolds; per-game progress scores. | [paper](https://arxiv.org/abs/2505.15146) · [code](https://github.com/lmgame-org/GamingAgent) · [site](https://lmgame.org/) |
| **V-MAGE**<br><sub>🟢 open · 🤖 agent<br>Central South University; Nanjing University; Microsoft Research (academia) · 30+ scenarios</sub> | Apr&nbsp;8,&nbsp;2025 | Vision-only game scenarios in five continuous-space video games testing MLLM visual reasoning and control; Elo-style ratings. | [paper](https://arxiv.org/abs/2504.06148) · [code](https://github.com/CSU-JPG/V-MAGE) |
| **SnakeBench**<br><sub>🟢 open · 🤖 agent<br>Greg Kamradt; ARC Prize Foundation (community)</sub> | Feb&nbsp;14,&nbsp;2025 | LLMs control snakes in head-to-head Snake matches; models ranked by TrueSkill-style ratings from win and loss records. | [code](https://github.com/gkamradt/SnakeBench) · [site](https://snakebench.com/) |

## Board and card games

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **Earthborne Rangers (EBR-bench)** ★<br><sub>🔒 closed · 🤖 agent<br>Epoch AI (nonprofit)</sub> | Jul&nbsp;2026 | Models play an unfamiliar cooperative board game over repeated playthroughs, scored by the share of 21 campaign objectives completed. | [site](https://epoch.ai/benchmarks/ebr-bench) |
| **Poker Agent** ★<br><sub>🔒 closed · 🤖 agent<br>Vals AI (company) · 20,000 hands</sub> | Dec&nbsp;2025 | Models play poker against each other and are ranked by the money they win. | [site](https://www.vals.ai/benchmarks/poker_agent) |
| **Kaggle Game Arena** ★<br><sub>🔒 closed · 🤖 agent<br>Google DeepMind; Kaggle (AI lab)</sub> | Aug&nbsp;4,&nbsp;2025 | Frontier models play head-to-head games, starting with chess, through open-source harnesses; ranked from many all-play-all matches. | [code](https://github.com/Kaggle/kaggle-environments) · [site](https://www.kaggle.com/game-arena) |
| **SPIN-Bench**<br><sub>🟢 open · 🤖 agent<br>UT Austin; Princeton University (academia)</sub> | Mar&nbsp;16,&nbsp;2025 | Combines PDDL planning, competitive board games, cooperative card games and Diplomacy negotiation to test strategic planning and social reasoning. | [paper](https://arxiv.org/abs/2503.12349) · [code](https://github.com/spinbench/spinbench) · [site](https://spinbench.github.io/) |
| **PokerBench**<br><sub>🟢 open<br>UC Berkeley; Georgia Institute of Technology (academia) · 11,000 scenarios</sub> | Jan&nbsp;14,&nbsp;2025 | Pre-flop and post-flop no-limit hold'em decision scenarios; models scored by agreement with game-theory-optimal actions. | [paper](https://arxiv.org/abs/2501.08328) · [code](https://github.com/pokerllm/pokerbench) · [data](https://huggingface.co/datasets/RZ412/PokerBench) |

## Building and management simulations

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **RollerCoasterTycoonBench** ★<br><sub>🔒 closed · 🤖 agent<br>Vals AI (company)</sub> | Nov&nbsp;19,&nbsp;2026 | Decision models run a RollerCoaster Tycoon 2 park for three in-game years, one multiple-choice decision a week, scored on guests, rating and value. | [site](https://www.vals.ai/benchmarks/rctbench) |
| **Time Horizon Index: KSP** ★<br><sub>🔒 closed · 🤖 agent<br>Vals AI (company) · 30</sub> | Jul&nbsp;2026 | An agent builds and flies rockets in Kerbal Space Program across 30 missions, scored by refereed telemetry of completed missions. | [site](https://www.vals.ai/benchmarks/time_horizon_index) |
| **StarDojo**<br><sub>🟢 open · 🤖 agent<br>Nanyang Technological University; Harbin Institute of Technology, Shenzhen (academia)</sub> | Jul&nbsp;10,&nbsp;2025 | Stardew Valley tasks in farming, crafting, exploration, combat and social life for agentic multimodal LLMs; success rate. | [paper](https://arxiv.org/abs/2507.07445) · [code](https://github.com/WeihaoTan/StarDojo) |
| **Factorio Learning Environment**<br><sub>🟢 open · 🤖 agent<br>Independent researchers (community)</sub> | Mar&nbsp;6,&nbsp;2025 | Agents write Python to build automated factories in Factorio; structured lab-play tasks and open-ended play scored by production throughput. | [paper](https://arxiv.org/abs/2503.09617) · [code](https://github.com/JackHopkins/factorio-learning-environment) · [site](https://jackhopkins.github.io/factorio-learning-environment/) |

## Minecraft

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **MineExplorer**<br><sub>🟢 open · 🤖 agent<br>Shanghai Jiao Tong University (academia)</sub> | May&nbsp;29,&nbsp;2026 | Open-world exploration tasks for multimodal agents in Minecraft, composed into implicit multi-hop goals that need little game-specific knowledge. | [paper](https://arxiv.org/abs/2605.30931) · [data](https://huggingface.co/datasets/meituan-longcat/MineExplorer) |
| **MineAnyBuild**<br><sub>🟢 open · 🤖 agent<br>Sun Yat-sen University; Shanghai Jiao Tong University (academia)</sub> | May&nbsp;26,&nbsp;2025 | Agents generate executable building plans for Minecraft structures from multimodal instructions; evaluates spatial understanding, reasoning and creativity. | [paper](https://arxiv.org/abs/2505.20148) · [code](https://github.com/MineAnyBuild/MineAnyBuild) |
| **MineCollab (MINDcraft)**<br><sub>🟢 open · 🤖 agent<br>UC San Diego (academia)</sub> | Apr&nbsp;24,&nbsp;2025 | Multi-agent Minecraft cooking, crafting and construction tasks requiring LLM agents to communicate and coordinate; success rate. | [paper](https://arxiv.org/abs/2504.17950) · [code](https://github.com/mindcraft-bots/mindcraft) · [site](https://mindcraft-minecollab.github.io/) |

## Puzzles

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **WitnessBench**<br><sub>🟢 open · 🤖 agent<br>Fleet (company)</sub> | Sep&nbsp;26,&nbsp;2026 | Agents play unseen Witness-style line puzzles and must discover hidden rules by experiment; beaten levels scored against shortest solutions. | [paper](https://arxiv.org/abs/2609.32208) · [code](https://github.com/fleet-ai/witnessbench) · [site](https://witnessbench.ai) |
| **BabaIsBench**<br><sub>🟢 open · 🤖 agent<br>Quesma (company) · 23</sub> | Jul&nbsp;16,&nbsp;2026 | Agents play Baba Is You levels through a text interface, rewriting rules to win; compared on levels solved, pass@k, time and cost. | [code](https://github.com/stared/baba-is-harbor) · [site](https://quesma.com/benchmarks/babaisbench/) |
| **Chess Puzzles** ★<br><sub>🟢 open<br>Epoch AI (nonprofit) · 100</sub> | Dec&nbsp;10,&nbsp;2025 | Models receive a chess position in FEN and must give the single best move, scored by exact match with a Stockfish-derived key. | [code](https://github.com/epoch-research/chess-puzzles-mirror) · [site](https://epoch.ai/benchmarks/chess-puzzles) |

## Text games

| Benchmark | Released | What it tests | Links |
|---|---|---|---|
| **TextQuests**<br><sub>🟢 open · 🤖 agent<br>Center for AI Safety; Carnegie Mellon University; Gray Swan AI (nonprofit) · 25 games</sub> | Jul&nbsp;31,&nbsp;2025 | Classic Infocom interactive fiction games played without external tools; scored by game progress and harmful actions over long contexts. | [paper](https://arxiv.org/abs/2507.23701) · [code](https://github.com/centerforaisafety/textquests) · [site](https://www.textquests.ai/) |
| **TALES**<br><sub>🟢 open · 🤖 agent<br>Microsoft Research Montréal; UC San Diego; Johns Hopkins University (AI lab)</sub> | Apr&nbsp;19,&nbsp;2025 | Suite of synthetic and human-written text adventures run without privileged hints or scaffolds; agents scored by normalized game points. | [paper](https://arxiv.org/abs/2504.14128) · [code](https://github.com/microsoft/tale-suite) · [data](https://huggingface.co/datasets/PEARLS-Lab/TALES-Trajectories) |
| **TextArena**<br><sub>🟢 open · 🤖 agent<br>A*STAR; National University of Singapore; Northeastern University (nonprofit) · 57+ games</sub> | Apr&nbsp;15,&nbsp;2025 | Collection of competitive text games played against other models and humans online; models ranked by TrueSkill ratings. | [paper](https://arxiv.org/abs/2504.11442) · [code](https://github.com/TextArena/TextArena) · [site](https://www.textarena.ai/) |
