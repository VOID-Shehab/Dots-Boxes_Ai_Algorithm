"""Compare plain Minimax with Alpha-Beta: explored nodes and time per move."""
import random
import time

from ai import search
from game import State

DEPTH = 3       # plain Minimax gets very slow above this
METHODS = [("Minimax", False, False),
           ("Alpha-Beta", True, False),
           ("Alpha-Beta + ordering", True, True)]


def position(lines):
    """A repeatable mid-game position with this many random lines drawn."""
    rng, state = random.Random(1), State()
    for _ in range(lines):
        state = state.apply_move(rng.choice(state.legal_moves()))
    return state


print(f"Search depth: {DEPTH}")
print(f"{'Lines drawn':<13}{'Method':<24}{'Nodes':>8}{'Time (s)':>11}{'Value':>7}")
for lines in (0, 10, 20, 28):
    state = position(lines)
    for name, prune, order in METHODS:
        stats = {}
        start = time.perf_counter()
        value = search(state, DEPTH, state.player, prune=prune, order=order, stats=stats)[0]
        seconds = time.perf_counter() - start
        print(f"{lines:<13}{name:<24}{stats['nodes']:>8}{seconds:>11.3f}{value:>7}")
