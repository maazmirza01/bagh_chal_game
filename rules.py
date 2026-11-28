from board import piece_at, on_board
from constants import EMPTY, GOAT, TIGER




def step_moves(board, neighbours, side): 
    #store all the possible step moves for the given side

    step_moves_list = [] #list to store all the possible step moves for the given side on the board with their current positions
    for row in range(len(board)):
        
        for col in range(len(board[row])):
            if board[row][col] == side:
                
                for neighbour in neighbours[(row, col)]:
                    if piece_at(board, neighbour) == EMPTY:
                        step_moves_list.append(((row, col), neighbour))
                
    return step_moves_list

def placement_moves(board): 
    #gives a list of all the possible placement moves for the goats on the board
    placement_moves_list = []
    for row in range(len(board)):
        for col in range(len(board[row])):
            
            if board[row][col] == EMPTY:
                placement_moves_list.append((None, (row, col)))

    return placement_moves_list

def is_pos_empty(board, position):
    return piece_at(board, position) == EMPTY

def jumps_for_tiger(board, neighbours, position):
    "calculates jump moves for a tiger at a given position, separated from the main jump_moves function to avoid code repetition"
    row, col = position
    legal_tiger_jumps = []

    for neighbour in neighbours[(row, col)]:
        if piece_at(board, neighbour) == GOAT:
            #calculate the landing position after the jump
            jump_row = 2 * neighbour[0] - row
            jump_col = 2 * neighbour[1] - col
            landing = (jump_row, jump_col)

            if on_board(landing) and is_pos_empty(board, landing):
                legal_tiger_jumps.append(((row, col), landing))
    return legal_tiger_jumps


def jump_moves(board, neighbours):
    "gives a list of all jump moves for the tigers on the board"
    all_jumps = []

    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == TIGER:
                all_jumps = all_jumps + jumps_for_tiger(board, neighbours, (row, col))
    return all_jumps


def get_legal_moves(board, neighbours, state):
    if state["turn"] == GOAT:
        if state["goats_left"] > 0:
            return placement_moves(board)
        else:
            return step_moves(board, neighbours, GOAT)
    else:
        return step_moves(board, neighbours, TIGER) + jump_moves(board, neighbours) 

                           
def tiger_can_move(board, neighbours, position):
    "takes a position and tells whether the tiger at that position can move or not"

    row, col = position
    all_moves_list = []
    all_moves_list = all_moves_list + jumps_for_tiger(board, neighbours, position)
    empty_neighbours = []

    for neighbour in neighbours[(row, col)]:
        if piece_at(board, neighbour) == EMPTY:
            empty_neighbours.append(neighbour)

    all_moves_list = all_moves_list + empty_neighbours

    return len(all_moves_list) > 0

def count_trapped_tigers(board, neighbours):
    "counts the number of trapped tigers on the board"

    trapped_tigers = 0

    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == TIGER:
                if not tiger_can_move(board, neighbours, (row, col)):
                    trapped_tigers += 1

    return trapped_tigers