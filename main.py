"""Play Dots and Boxes in the console."""
from ai import best_move
from game import BOXES, DOTS, H_EDGES, State, edge_index

NAMES = ("A", "B")


def render(state, owners):
    lines = ["    " + "   ".join(str(c) for c in range(DOTS))]
    for r in range(DOTS):
        row = f"{r}   "
        for c in range(BOXES):
            row += "•" + ("---" if state.is_drawn(edge_index("H", r, c)) else "   ")
        lines.append(row + "•")
        if r < BOXES:
            row = "    "
            for c in range(DOTS):
                row += "|" if state.is_drawn(edge_index("V", r, c)) else " "
                if c < BOXES:
                    row += f" {owners.get(r * BOXES + c, ' ')} "
            lines.append(row)
    return "\n".join(lines)


def human_move(state):
    while True:
        text = input("Your move (H row col / V row col, q to quit): ").strip()
        if text.lower() == "q":
            raise SystemExit("Game stopped.")
        try:
            kind, row, col = text.split()
            edge = edge_index(kind, int(row), int(col))
        except ValueError:
            print("Invalid move. Example: H 0 1  (H rows 0-4, cols 0-3 | V rows 0-3, cols 0-4)")
            continue
        if state.is_drawn(edge):
            print("That line is already drawn.")
            continue
        return edge


def ai_move(state):
    print("AI is thinking...")
    edge = best_move(state)
    kind, start, width = ("H", 0, BOXES) if edge < H_EDGES else ("V", H_EDGES, DOTS)
    row, col = divmod(edge - start, width)
    print(f"AI played: {kind} {row} {col}")
    return edge


def claim_boxes(state, owners, mover):
    """Record who closed each newly completed box."""
    for box in range(BOXES * BOXES):
        if box not in owners and state.sides(box) == 4:
            owners[box] = NAMES[mover]


def play(players):
    """players: two functions, each takes a State and returns a line number."""
    state, owners = State(), {}
    while not state.is_over():
        print(render(state, owners))
        print(f"Score  A: {state.scores[0]}  B: {state.scores[1]}  |  Turn: {NAMES[state.player]}")
        mover = state.player
        state = state.apply_move(players[mover](state))
        claim_boxes(state, owners, mover)
    print(render(state, owners))
    winner = state.winner()
    result = "Draw!" if winner is None else f"Player {NAMES[winner]} wins!"
    print(f"Final score  A: {state.scores[0]}  B: {state.scores[1]}  ->  {result}")
    return state


def main():
    modes = {"1": (human_move, ai_move),     # Human starts
             "2": (ai_move, human_move),     # AI starts
             "3": (human_move, human_move),
             "4": (ai_move, ai_move)}
    print("1) Human vs AI (you start)\n2) AI vs Human (AI starts)\n"
          "3) Human vs Human\n4) AI vs AI")
    choice = ""
    while choice not in modes:
        choice = input("Choose 1-4: ").strip()
    play(modes[choice])


if __name__ == "__main__":
    main()
