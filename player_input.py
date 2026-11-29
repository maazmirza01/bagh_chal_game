from constants import COLUMN_LETTERS, SIDE_NAMES, GOAT, DIFFICULTY_DEPTHS


def ask_choice(prompt: str, choices : dict):    
    """Keep asking until the player types a valid choice."""
    while True:
        try:
            choice_str = input(prompt).strip().lower()
        except EOFError:                 # Ctrl-D: treat it like quit
            return None
        else:
            if choice_str in choices:
                return choices[choice_str]
            else:
                print("I did not understand that. Please try again.")
            
def choose_side():
    """Ask the player to choose a side, and return the chosen side."""
    prompt = "Choose your side (T for Tiger, G for Goat): "
    choices = {"t": "T", "g": "G"}
    return ask_choice(prompt, choices)

def choose_difficulty():
    choices = {}
    for number, name in enumerate(DIFFICULTY_DEPTHS, start=1):
        print(f"{number}. {name.capitalize()}")
        choices[str(number)] = name
        choices[name] = name
    return ask_choice("Choose difficulty level: ", choices)

def wait_for_enter():
    """Wait for the player to press Enter."""
    input("Press Enter to continue...")

def position_to_text(position):
    """Turn (row, col) like (1, 1) into text like 'B2'."""
    row, col = position
    letter = COLUMN_LETTERS[col]
    number = str(row + 1)
    return letter + number


def move_to_text(move):
    """Turn a move into text like 'place C3' or 'B2 -> C3'."""
    from_pos, to_pos = move
    if from_pos is None:
        return "place " + position_to_text(to_pos)
    return position_to_text(from_pos) + " -> " + position_to_text(to_pos)


def parse_position(text):
    """Turn text like 'c3' into (row, col), or None if not on the board."""
    text = text.strip().upper()
    if len(text) != 2:
        return None
    letter = text[0]
    digit = text[1]
    if letter not in COLUMN_LETTERS or digit not in "12345":
        return None
    row = int(digit) - 1
    col = COLUMN_LETTERS.index(letter)
    return (row, col)


def parse_move(text):
    """Turn 'C3' or 'B2 C3' into a move, or None if the format is wrong.

    This checks the format only, not whether the move is legal.
    """
    parts = text.split()

    if len(parts) == 1:                  # one point: placing a goat
        position = parse_position(parts[0])
        if position is None:
            return None
        return (None, position)

    if len(parts) == 2:                  # two points: moving a piece
        from_pos = parse_position(parts[0])
        to_pos = parse_position(parts[1])
        if from_pos is None or to_pos is None:
            return None
        return (from_pos, to_pos)

    return None                          # zero or three+ parts


def ask_for_move(legal_moves, state):
    """Keep asking until the player types a legal move.

    Takes the list of legal moves and the state (used for the prompt).
    Returns a move from legal_moves, or None if the player quits.
    """
    side = SIDE_NAMES[state["turn"]]
    if state["turn"] == GOAT and state["goats_left"] > 0:
        prompt = side + ", place a goat (for example C3), or type quit: "
    else:
        prompt = side + ", move a piece (for example B2 C3), or type quit: "

    while True:
        try:
            text = input(prompt)
        except EOFError:                 # Ctrl-D: treat it like quit
            return None

        text = text.strip().lower()
        if text == "quit" or text == "q":
            return None

        move = parse_move(text)
        if move is None:
            print("I did not understand that. Examples: C3 or B2 C3.")
        elif move not in legal_moves:
            print("That move is not allowed right now. Try again.")
        else:
            return move