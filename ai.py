"""Minimax AI with depth limit, Alpha-Beta pruning, heuristic and move ordering."""
from math import inf

from game import BOX_EDGES, TOTAL_EDGES

DEPTH = 5

# the boxes touching each line (1 on the border, 2 inside)
EDGE_BOXES = [[box for box, lines in enumerate(BOX_EDGES) if edge in lines]
              for edge in range(TOTAL_EDGES)]


def evaluate(state, me):
    """Score difference, plus the boxes that the player to move can take now."""
    ready = sum(state.sides(box) == 3 for box in range(len(BOX_EDGES)))
    difference = state.scores[me] - state.scores[1 - me]
    return difference + (ready if state.player == me else -ready)


def order_moves(state):
    """Box-completing lines first, safe lines next, lines that give a box away last."""
    def priority(edge):
        sides = [state.sides(box) for box in EDGE_BOXES[edge]]
        if 3 in sides:
            return 0
        return 2 if 2 in sides else 1
    return sorted(state.legal_moves(), key=priority)


def search(state, depth, me, alpha=-inf, beta=inf, prune=True, order=True, stats=None):
    """Return (value, best_move) for player `me`. stats["nodes"] counts visited states."""
    if stats is not None:
        stats["nodes"] = stats.get("nodes", 0) + 1
    if depth == 0 or state.is_over():
        return evaluate(state, me), None

    # not simple alternation: a player who completes a box moves again
    maximizing = state.player == me
    best_value, best_move = (-inf if maximizing else inf), None
    for move in order_moves(state) if order else state.legal_moves():
        value, _ = search(state.apply_move(move), depth - 1, me,
                          alpha, beta, prune, order, stats)
        if (value > best_value) if maximizing else (value < best_value):
            best_value, best_move = value, move
        if prune:
            if maximizing:
                alpha = max(alpha, best_value)
            else:
                beta = min(beta, best_value)
            if alpha >= beta:
                break
    return best_value, best_move


def best_move(state):
    return search(state, DEPTH, state.player)[1]
