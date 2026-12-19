<h1 align="center">Dots and Boxes AI</h1>

<p align="center">
  A two-player strategy game with an AI opponent powered by <b>Minimax</b> and <b>Alpha-Beta pruning</b>.<br>
  Artificial Intelligence course project, 2026/2027.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/GUI-Tkinter-informational" alt="Tkinter">
  <img src="https://img.shields.io/badge/AI-Minimax%20%2B%20Alpha--Beta-success" alt="Minimax and Alpha-Beta">
  <img src="https://img.shields.io/badge/Board-5x5%20dots-orange" alt="5x5 dots">
  <img src="https://img.shields.io/badge/Dependencies-none-brightgreen" alt="No dependencies">
</p>

<p align="center">
  <img src="docs/gui-final.png" alt="A finished game: player B wins 9 to 7" width="380">
</p>

## Contents

- [Features](#features)
- [Screenshots](#screenshots)
- [Quick start](#quick-start)
- [How to play](#how-to-play)
- [How the AI works](#how-the-ai-works)
- [Results](#results)
- [Project structure](#project-structure)
- [Team](#team)

## Features

- Full **Dots and Boxes** rules on a 5×5 dot board (16 boxes, 40 lines), including the extra turn for completing a box.
- **Graphical interface** built with Tkinter, with live score, status messages and colored boxes.
- **Console version** for playing from the terminal.
- **Four game modes:** Human vs AI, AI vs Human, Human vs Human, and AI vs AI.
- **AI opponent** using Minimax with a depth limit, Alpha-Beta pruning, a heuristic evaluation and move ordering.
- Invalid input is rejected with a clear message.
- Automated tests and a benchmark that measures the effect of each AI improvement.
- Plain Python, **no external packages**.

## Screenshots

<table>
  <tr>
    <td align="center"><img src="docs/gui.png" alt="Start of a game" width="300"><br><sub>Start of a game (Human vs AI)</sub></td>
    <td align="center"><img src="docs/gui-midgame.png" alt="Game in progress" width="300"><br><sub>Human vs AI in progress</sub></td>
    <td align="center"><img src="docs/gui-final.png" alt="Final result" width="300"><br><sub>Final result</sub></td>
  </tr>
</table>

## Quick start

Requires **Python 3.10 or newer**. Tkinter comes with the standard Python installer on Windows and macOS.

```bash
git clone <repository-url>
cd <repository-folder>
python gui.py
```

| Command | What it does |
|---|---|
| `python gui.py` | Play with the graphical interface |
| `python main.py` | Play in the console |
| `python test_game.py` | Run the tests |
| `python compare.py` | Print the Minimax vs Alpha-Beta comparison |

## How to play

Players take turns drawing one line between two neighbouring dots. Whoever draws the fourth side of a box takes it, scores a point and **plays again**. When all 40 lines are drawn, the player with more boxes wins. 8–8 is a draw.

**GUI:** choose a mode from the drop-down menu and click a line to draw it. **New game** restarts.

**Console:** type moves as `H row col` for a horizontal line or `V row col` for a vertical one, for example `H 0 1` or `V 2 3`. Type `q` to quit.

- Horizontal lines: rows 0–4, columns 0–3
- Vertical lines: rows 0–3, columns 0–4

| Mode | Description |
|---|---|
| Human vs AI | You play first |
| AI vs Human | The AI plays first |
| Human vs Human | Two players on the same machine |
| AI vs AI | Watch the AI play itself |

### Game definition

| Element | Definition |
|---|---|
| State | Drawn lines, both scores, and whose turn it is |
| Initial state | No lines drawn, score 0–0 |
| Actions | Draw any line that is not drawn yet |
| Transition | The line is drawn. If it closes one or two boxes, the player scores and moves again. Otherwise the turn passes |
| Terminal state | All 40 lines are drawn |
| Result | The higher score wins |

The state stores the drawn lines as bits of a single integer, and each box knows the four lines around it.

## How the AI works

The AI lives in `ai.py` and is a single `search` function.

```mermaid
flowchart LR
    A[Current state] --> B[Order moves<br/>best first]
    B --> C[Try each move]
    C --> D{Depth 0<br/>or game over?}
    D -- yes --> E[Heuristic score]
    D -- no --> F[Search deeper]
    F --> G{alpha >= beta?}
    G -- yes --> H[Prune the rest]
    G -- no --> C
    E --> I[Pick the best move]
    H --> I
```

| Technique | Why it is needed |
|---|---|
| **Minimax** | The AI picks the move with the highest value on its turns and assumes the opponent picks the lowest on theirs |
| **Depth limit** (`DEPTH = 5`) | The first move has 40 options, so searching to the end of the game is impossible |
| **Heuristic** | At the depth limit a position is scored as `my score - opponent score`, plus the boxes with three sides drawn (counted for whoever is to move) |
| **Alpha-Beta pruning** | Skips branches that cannot change the decision, giving the same result with far fewer states |
| **Move ordering** | Tries box-completing lines first, then safe lines, then lines that hand the opponent a box. Good moves first means more pruning |

Turns do not strictly alternate, because completing a box gives an extra move. So the search reads whether to maximize or minimize from the state (`state.player`) instead of flipping every level.

## Results

Search depth 3, measured with `compare.py` (states visited, with time in seconds):

| Lines drawn | Minimax | Alpha-Beta | Alpha-Beta + ordering |
|---|---|---|---|
| 0 | 60,881 (1.72 s) | 1,677 (0.044 s) | 1,677 (0.055 s) |
| 10 | 25,261 (0.73 s) | 3,513 (0.11 s) | 714 (0.025 s) |
| 20 | 7,241 (0.21 s) | 1,008 (0.027 s) | 615 (0.022 s) |
| 28 | 1,465 (0.040 s) | 711 (0.021 s) | 573 (0.018 s) |

All three methods return the same value in every position, so pruning changes the speed and not the decision. From an empty board, Alpha-Beta visits about 36 times fewer states than plain Minimax. Times depend on the machine.

The tests also check that the AI takes a box when one is available, and that Alpha-Beta with and without ordering matches plain Minimax.

## Project structure

```
├── game.py        # Board, state and rules
├── ai.py          # Minimax, Alpha-Beta, heuristic, move ordering
├── main.py        # Console game
├── gui.py         # Tkinter interface
├── test_game.py   # Tests for the rules and the AI
├── compare.py     # Minimax vs Alpha-Beta benchmark
├── PLAN.md        # Work plan and progress
├── EXPLAIN.md     # Walkthrough of each file (Arabic)
└── docs/          # Screenshots
```

The AI is kept separate from the game rules, so either can change without touching the other.

## Limitations

The heuristic is simple and does not reason about long chains of boxes, so a strong human player can beat the AI. A deeper search or a chain-aware heuristic would make it stronger. The window also freezes briefly while the AI thinks at `DEPTH = 5`.

## Team

| # | Name |
|---|---|
| 1 | Alfarouk Ahmed |
| 2 | Mohamed Shehab |
| 3 | Abanob Mamdouh |
| 4 | Eslam Mohammed |
| 5 | Amin Elhussieny |
