import constants

def draw_board(board, state):
    board_layout = [
        ["|", "\\", "|", "/", "|", "\\", "|", "/", "|"],
        ["|", "/", "|", "\\", "|", "/", "|", "\\", "|"],
        ["|", "\\", "|", "/", "|", "\\", "|", "/", "|"],
        ["|", "/", "|", "\\", "|", "/", "|", "\\", "|"]
    ]
    alpha_pos = ["a", "b", "c", "d", "e"]
    for i in range(len(board)):
        for j in range(len(board[alpha_pos[i]])):
            print(board[alpha_pos[i]][j], end="")
            if j < len(board[alpha_pos[i]]) - 1:
                print(" " * 1, end="")
                print("---", end="")
                print(" " * 1, end="")
        if i < len(board) - 1:
            print()
            for k in range(len(board_layout[i])):
                print(board_layout[i][k], end="")
                if k < len(board_layout[i]) - 1 and board_layout[i][k + 1] == "/":
                    if board_layout[i][k] == "|":
                        if k < len(board_layout[i]) - 1:
                            print(" " * 1, end="")
                    else:
                        print(" " * 3, end="")
                elif k < len(board_layout[i]) - 1 and board_layout[i][k + 1] == "\\":
                    if board_layout[i][k] == "|": 
                            if k < len(board_layout[i]) - 1:
                                print(" " * 3, end="")
                            else:
                                print(" " * 1, end="")
            print()
            for k in range(len(board_layout[i])):
                print(board_layout[i][k], end="")
                if k < len(board_layout[i]) - 1:
                    print(" " * 2, end="")
            print()
            for k in range(len(board_layout[i])):
                print(board_layout[i][k], end="")
                if board_layout[i][k] == "|": 
                    if k < len(board_layout[i]) - 1:
                        print(" " * 3, end="")
                else:
                    print(" " * 1, end="")
            print()
    print()


def board_to_text(board):
    pass

def setup_board():
    default_board = {
        "a": ["T", ".", ".", ".", "T"],
        "b": [".", ".", ".", ".", "."],
        "c": [".", ".", ".", ".", "."],
        "d": [".", ".", ".", ".", "."],
        "e": ["T", ".", ".", ".", "T"]
    }
    default_state = {"goats_left": 20, "goats_captured": 0, "tigers_trapped": 0, "turn": "G"}
    draw_board(default_board, default_state)

def on_board(position):
    pass

def piece_at(board, position):
    pass

def build_neighbours():
    pass

setup_board()