import constants

def draw_board(board, state):
    board_layout = [
        ["|", "\\", "|", "/", "|", "\\", "|", "/", "|"],
        ["|", "/", "|", "\\", "|", "/", "|", "\\", "|"],
        ["|", "\\", "|", "/", "|", "\\", "|", "/", "|"],
        ["|", "/", "|", "\\", "|", "/", "|", "\\", "|"]
    ]

    print()

    for i in range(len(board)):  
        print(f"{i + 1}" + " " * 4, end="")
        for j in range(len(board[i])):

            print(board[i][j], end="") #prints goats and tigers positions

            if j < len(board[i]) - 1:  #prints seperator --- to seperate positions
                print(" " * 2, end="")
                print("---", end="")
                print(" " * 2, end="")

        if i < len(board) - 1: #so it doesnt print after the last row 
            #code below prints allowed movements and directions for ease of use 
            print("\n" + " " * 5, end="")
            for k in range(0, len(board_layout[i]), 2): # loop that prints the first row

                print(board_layout[i][k], end="") #prints only "|"

                if k < len(board_layout[i]) - 1 and board_layout[i][k + 1] == "/": # prints spaces and "/" for the first row.
                    print(" " * 5 + board_layout[i][k+1] + " " * 1, end="")
                    
                elif k < len(board_layout[i]) - 1 and board_layout[i][k + 1] == "\\": # prints spaces according to "\" position
                    print(" " * 1 + board_layout[i][k+1] + " " * 5, end="")


            print("\n" + " " * 5, end="")

            for k in range(len(board_layout[i])): #loop prints the second row

                print(board_layout[i][k], end="")
                if k < len(board_layout[i]) - 1:
                    print(" " * 3, end="")

            print("\n" + " " * 5, end="")

            for k in range(0, len(board_layout[i]), 2): # loop that prints the third row

                print(board_layout[i][k], end="") #prints only "|"

                if k < len(board_layout[i]) - 1 and board_layout[i][k + 1] == "/": # prints spaces and "/" for the first row.
                    print(" " * 1 + board_layout[i][k+1] + " " * 5, end="")
                    
                elif k < len(board_layout[i]) - 1 and board_layout[i][k + 1] == "\\": # prints spaces according to "\" position
                    print(" " * 5 + board_layout[i][k+1] + " " * 1, end="")
            print()
    print("\n\n" + " " * 5, end="")
    for i in ["A", "B", "C", "D", "E"]:
        print(i," " * 6, end="")        
    print("\n")
    # printing the state of the game
    print(f"Goats in hand: {state["goats_left"]}/20" + " " * 5 + f"Captured Goats: {state["goats_captured"]}/5" + " " * 5 + f"Tigers Trapped: {state["tigers_trapped"]}/4" + " " * 5 + f"Turn : {state["turn"]}", end="\n\n")
    print("G " * state["goats_left"])
    print()



def board_to_text(board):
    pass

def setup_board():
    default_board = [
        ["T", ".", ".", ".", "T"],
        [".", ".", ".", ".", "."],
        [".", ".", ".", ".", "."],
        [".", ".", ".", ".", "."],
        ["T", ".", ".", ".", "T"]
    ]
    default_state = {"goats_left": 20, "goats_captured": 0, "tigers_trapped": 0, "turn": "G"}
    draw_board(default_board, default_state)

def on_board(position): #verifies the validity of a position on the board
    row, col = position
    return 0 <= row < constants.SIZE and 0 <= col < constants.SIZE
    

def piece_at(board, position): #returns the piece at a given position on the board

    row, col = position #unpacks the position tuple into row and column
    row_pos = ["a", "b", "c", "d", "e"] 
    row_str = row_pos[row] #converting the row number into a string for the board dictionary
    return board[row_str][col]

    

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
