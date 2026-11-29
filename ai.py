from rules import get_legal_moves

def choose_best_move(board, neighbours, state, depth):
    moves = get_legal_moves(board, neighbours, state)
    if not moves:
        return None
    return moves[0]
