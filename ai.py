import random
from constants import TIGER, GOAT
from rules import get_legal_moves, step_moves, jump_moves, count_trapped_tigers
from state import apply_move, check_winner

WIN_SCORE = 10000
WEIGHTS = {"captured": 100, "trapped": 50, "mobility": 3, "threats": 20}


def evaluate(board, neighbours, state):
    """Score a position: higher is better for the tigers, lower for goats.

    Takes the board, the neighbours dictionary and the state.
    Returns a whole number. It never prints and never changes its inputs.
    """
    captured = state["goats_captured"]
    trapped = count_trapped_tigers(board, neighbours)
    mobility = len(step_moves(board, neighbours, TIGER))
    threats = len(jump_moves(board, neighbours))

    score = captured * WEIGHTS["captured"]
    score += mobility * WEIGHTS["mobility"]
    score += threats * WEIGHTS["threats"]
    score -= trapped * WEIGHTS["trapped"]
    return score


def minimax(board, neighbours, state, depth):
    """Score a position by imagining the game `depth` moves ahead.

    Takes a position (board, neighbours, state) and how many more moves
    to look ahead. Returns a score: tigers want it high, goats want it low.
    """
    winner = check_winner(board, neighbours, state)
    if winner == TIGER:
        return WIN_SCORE + depth
    if winner == GOAT:
        return -WIN_SCORE - depth

    if depth == 0:
        return evaluate(board, neighbours, state)

    moves = get_legal_moves(board, neighbours, state)

    if state["turn"] == TIGER:
        best = float("-inf")
        for move in moves:
            new_board, new_state = apply_move(board, state, move)
            score = minimax(new_board, neighbours, new_state, depth - 1)
            best = max(best, score)
    else:
        best = float("inf")
        for move in moves:
            new_board, new_state = apply_move(board, state, move)
            score = minimax(new_board, neighbours, new_state, depth - 1)
            best = min(best, score)
    return best


def choose_best_move(board, neighbours, state, depth):
    """Pick the best move for the side to move, looking depth moves ahead.

    Takes a position and depth (1 or more). Returns a legal move, or None
    if there is no legal move. Equally good moves are chosen at random.
    """
    moves = get_legal_moves(board, neighbours, state)
    if not moves:
        return None

    tigers_turn = state["turn"] == TIGER
    best_score = None
    best_moves = []

    for move in moves:
        new_board, new_state = apply_move(board, state, move)
        score = minimax(new_board, neighbours, new_state, depth - 1)

        if best_score is None:
            better = True
        elif tigers_turn:
            better = score > best_score
        else:
            better = score < best_score

        if better:
            best_score = score
            best_moves = [move]
        elif score == best_score:
            best_moves.append(move)

    return random.choice(best_moves)