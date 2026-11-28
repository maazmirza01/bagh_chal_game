from constants import TOTAL_GOATS, GOATS_TO_WIN, TIGER, GOAT, EMPTY
from rules import get_legal_moves
def new_state():
    """Return the starting state: 20 goats left, 0 captured, goats' turn."""
    return{"goats_left": TOTAL_GOATS,"goats_captured":0,"turn":GOAT}

def copy_board(board):
    """Take a board and return a new copy that shares no rows with it."""
    new_board=[]
    for row in board:
        new_board.append(row[:])
    return new_board

def is_jump(move):
    """Take a move and return True if a tiger jumps, False otherwise."""
    from_pos, to_pos=move
    if from_pos is None:
        return False
    row_change= abs(to_pos[0] - from_pos[0])
    col_change= abs(to_pos[1] - from_pos[1])
    return row_change == 2 or col_change == 2 

def jumped_position(move):
    """Take a jump move and return the position of the goat jumped."""
    from_pos, to_pos =move
    row=(from_pos[0]+to_pos[0])//2
    col=(from_pos[1]+to_pos[1])//2
    return (row,col)

def apply_move(board, state, move):

    """Carry out a move without changing the originals.

    Takes a board, a state and a legal move.
    Returns a tuple (new_board, new_state) with the turn switched.
    """
    
    new_board=copy_board(board)
    next_state=dict(state)
    from_pos,to_pos = move
    to_row, to_col = to_pos

    if from_pos is None:                    #placing a goat
        new_board[to_row][to_col]= GOAT
        next_state["goats_left"]-=1
    else:                                   # step or jump
        from_row, from_col =from_pos
        piece = new_board[from_row][from_col]
        new_board[from_row][from_col]=EMPTY
        new_board[to_row][to_col]=piece
        if is_jump(move):
            goat_row, goat_col = jumped_position(move)
            new_board[goat_row][goat_col]=EMPTY
            next_state["goats_captured"] +=1

    if state["turn"] ==GOAT:
        next_state["turn"] =TIGER
    else:
        next_state["turn"]= GOAT
    return new_board,next_state

def check_winner(board,neighbours,state):

    """Decide whether the game is over.

    Takes a board, neighbours and the state after a move.
    Returns "T", "G", or None if the game continues.
    """

    if state["goats_captured"]>=GOATS_TO_WIN:
        return TIGER
    moves = get_legal_moves(board,neighbours,state)
    if len(moves)==0:
        if state["turn"] == TIGER:
            return GOAT
        return TIGER
    return None
