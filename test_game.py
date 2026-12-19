import random
from ai import best_move, search
from game import State, edge_index


def play(moves, state=State()):
    for move in moves:
        state = state.apply_move(edge_index(*move))
    return state


# one box: the player who closes it scores and plays again
s = play([("H", 0, 0), ("H", 1, 0), ("V", 0, 0)])
t = play([("V", 0, 1)], s)
assert t.scores[s.player] == 1 and t.player == s.player

# two boxes closed with one line
s = play([("H", 0, 0), ("H", 1, 0), ("V", 0, 0), ("H", 0, 1), ("H", 1, 1), ("V", 0, 2)])
t = play([("V", 0, 1)], s)
assert t.scores[s.player] == 2 and t.player == s.player

# repeated move is rejected
try:
    play([("V", 0, 1)], t)
    raise AssertionError("repeated move accepted")
except ValueError:
    pass

# random full games: 16 boxes are always shared out
for _ in range(500):
    s = State()
    while not s.is_over():
        s = s.apply_move(random.choice(s.legal_moves()))
    assert sum(s.scores) == 16

# AI takes a free box
s = play([("H", 0, 0), ("H", 1, 0), ("V", 0, 0)])
assert best_move(s) == edge_index("V", 0, 1)

# Alpha-Beta (with or without ordering) gives the same value as plain Minimax
for _ in range(20):
    s = State()
    for _ in range(random.randint(10, 35)):
        s = s.apply_move(random.choice(s.legal_moves()))
    plain = search(s, 3, s.player, prune=False, order=False)[0]
    assert search(s, 3, s.player, order=False)[0] == plain
    assert search(s, 3, s.player)[0] == plain

print("All tests passed")
