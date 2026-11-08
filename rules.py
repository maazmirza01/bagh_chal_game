import constants
from board import piece_at
from constants import EMPTY


def get_legal_moves(board, neighbours, state):
    pass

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

def jump_moves(board, neighbours):
    pass
def tiger_can_move(board):
    pass
def count_trapped_tigers(board):
    pass