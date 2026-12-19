"""Dots and Boxes rules for a board of 5x5 dots (4x4 boxes)."""
from dataclasses import dataclass

DOTS = 5
BOXES = DOTS - 1
H_EDGES = DOTS * BOXES          # horizontal lines: 0..19
TOTAL_EDGES = 2 * H_EDGES       # vertical lines: 20..39


def edge_index(kind, row, col):
    """Convert ('H' or 'V', row, col) to a line number. Raise ValueError if invalid."""
    kind = kind.upper()
    if kind == "H" and 0 <= row < DOTS and 0 <= col < BOXES:
        return row * BOXES + col
    if kind == "V" and 0 <= row < BOXES and 0 <= col < DOTS:
        return H_EDGES + row * DOTS + col
    raise ValueError(f"No such line: {kind} {row} {col}")


# The 4 lines around each box: top, bottom, left, right
BOX_EDGES = [
    (edge_index("H", r, c), edge_index("H", r + 1, c),
     edge_index("V", r, c), edge_index("V", r, c + 1))
    for r in range(BOXES) for c in range(BOXES)
]


@dataclass(frozen=True)
class State:
    drawn: int = 0              # bit i is 1 if line i is drawn
    scores: tuple = (0, 0)
    player: int = 0             # 0 or 1

    def is_drawn(self, edge):
        return bool(self.drawn >> edge & 1)

    def sides(self, box):
        """Number of drawn lines around a box."""
        return sum(self.is_drawn(e) for e in BOX_EDGES[box])

    def legal_moves(self):
        return [e for e in range(TOTAL_EDGES) if not self.is_drawn(e)]

    def apply_move(self, edge):
        """Return the new state after drawing a line."""
        if not 0 <= edge < TOTAL_EDGES or self.is_drawn(edge):
            raise ValueError("Illegal move: line does not exist or is already drawn")
        new = State(self.drawn | 1 << edge, self.scores, self.player)
        gained = sum(edge in lines and new.sides(box) == 4
                     for box, lines in enumerate(BOX_EDGES))
        scores = list(self.scores)
        scores[self.player] += gained
        # completing a box gives the same player another turn
        next_player = self.player if gained else 1 - self.player
        return State(new.drawn, tuple(scores), next_player)

    def is_over(self):
        return self.drawn == (1 << TOTAL_EDGES) - 1

    def winner(self):
        """0 or 1, or None for a draw. Meaningful only when the game is over."""
        a, b = self.scores
        return None if a == b else int(b > a)
