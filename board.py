import constants

def setup_board():
    
    default_board = [
        ["T", ".", ".", ".", "T"],
        [".", ".", ".", ".", "."],
        [".", ".", ".", ".", "."],
        [".", ".", ".", ".", "."],
        ["T", ".", ".", ".", "T"]
    ]
    return default_board

def on_board(position): #verifies the validity of a position on the board
    row, col = position
    return 0 <= row < constants.SIZE and 0 <= col < constants.SIZE
    

def piece_at(board, position): #returns the piece at a given position on the board

    row, col = position #unpacks the position tuple into row and column
    return board[row][col]

    

def build_neighbours():
    STRAIGHT_STEPS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    DIAGONAL_STEPS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    neighbours = {}
    for row in range(constants.SIZE):

        for col in range(constants.SIZE):

            # straight step plus diagonal ones if (row + col) is even
            if (row + col) % 2 == 0:
                steps = STRAIGHT_STEPS + DIAGONAL_STEPS
            else:
                steps = STRAIGHT_STEPS 

            linked_steps = []
            for d_row, d_col in steps:

                candidate = (row + d_row, col + d_col)

                if on_board(candidate):                # checking whether the candidate position is on the board
                    linked_steps.append(candidate)

            neighbours[(row, col)] = linked_steps
    return neighbours
