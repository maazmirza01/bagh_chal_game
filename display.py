from screen import BOLD, CYAN, YELLOW, RESET, GREY, paint
CONNECTOR_PATTERNS = [
        ["|", "\\", "|", "/", "|", "\\", "|", "/", "|"],
        ["|", "/", "|", "\\", "|", "/", "|", "\\", "|"],
        ["|", "\\", "|", "/", "|", "\\", "|", "/", "|"],
        ["|", "/", "|", "\\", "|", "/", "|", "\\", "|"]
    ]

PIECE_STYLES =  PIECE_STYLES = {"TIGER": (BOLD, YELLOW), "GOAT": (BOLD, CYAN), "EMPTY": (BOLD, GREY)}

def piece_text(symbol):
    if symbol == "T":
        return paint(symbol, BOLD, YELLOW)
    elif symbol == "G":
        return paint(symbol, BOLD, CYAN)
    elif symbol == ".":
        return paint(symbol, BOLD, GREY)

def status_text(state, trapped):
    print(f"Goats in hand: {state["goats_left"]}/20", end=" " * 5) 
    print(f"Captured Goats: {state["goats_captured"]}/5", end=" " * 5) 
    print(f"Tigers Trapped: {trapped}/4", end=" " * 5)
    print(f"Turn : {state["turn"]}", end="\n\n")
    print((piece_text("G")+" ") * state["goats_left"])
    print()

def labels_text():
    print("\n\n" + " " * 5, end="")
    for i in ["A", "B", "C", "D", "E"]:
        print(i," " * 6, end="")        
    print("\n")

def connector_lines(gap):
    board_layout = CONNECTOR_PATTERNS
    gap_string = " " * 5
    #code below prints allowed movements and directions for ease of use 

    for k in range(0, len(board_layout[gap]), 2): # loop that prints the first row

        gap_string += board_layout[gap][k] #prints only "|"

        if k < len(board_layout[gap]) - 1 and board_layout[gap][k + 1] == "/": # prints spaces and "/" for the first row.
            gap_string += " " * 5 + board_layout[gap][k+1] + " " * 1

        elif k < len(board_layout[gap]) - 1 and board_layout[gap][k + 1] == "\\": # prints spaces according to "\" position
            gap_string += " " * 1 + board_layout[gap][k+1] + " " * 5


    gap_string += "\n" + " " * 5

    for k in range(len(board_layout[gap])): #loop prints the second row

        gap_string += board_layout[gap][k]
        if k < len(board_layout[gap]) - 1:
            gap_string += " " * 3

    gap_string += "\n" + " " * 5

    for k in range(0, len(board_layout[gap]), 2): # loop that prints the third row

        gap_string += board_layout[gap][k] #prints only "|"

        if k < len(board_layout[gap]) - 1 and board_layout[gap][k + 1] == "/": # prints spaces and "/" for the first row.
            gap_string += " " * 1 + board_layout[gap][k+1] + " " * 5
            
        elif k < len(board_layout[gap]) - 1 and board_layout[gap][k + 1] == "\\": # prints spaces according to "\" position
            gap_string += " " * 5 + board_layout[gap][k+1] + " " * 1
    
    return paint(gap_string, GREY)
def row_text(board_row, row_number):
    line = f"{row_number + 1}" + " " * 4
    for j in range(len(board_row)):

        line += piece_text(board_row[j]) #prints goats and tigers positions

        if j < len(board_row) - 1:  #prints seperator --- to seperate positions
            line += (" " * 2) + paint("---", GREY) + (" " * 2)
    return line

def draw_board(board, state, trapped):
    board_layout = CONNECTOR_PATTERNS

    print()
    for i in range(len(board)):  
        print(row_text(board[i], i))

        if i < len(board) - 1: #so it doesnt print after the last row 
            #code below prints allowed movements and directions for ease of use
            print(connector_lines(gap=i))
    #printing the bottom column letters
    labels_text()
    # printing the state of the game
    status_text(state, trapped)


from board import setup_board
from state import new_state

draw_board(setup_board(), new_state(), 0)