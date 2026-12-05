from email import message

from constants import GOAT, GOATS_TO_WIN, SIDE_NAMES, DIFFICULTY_DEPTHS
from board import setup_board, build_neighbours
from display import draw_board
from rules import get_legal_moves,count_trapped_tigers
from state import new_state, apply_move, check_winner
from player_input import ask_for_move, choose_difficulty, choose_side, wait_for_enter
from screen import clear_screen, enable_ansi
from ai import choose_best_move

def last_move_message(who, move):
    return f"Last Move {who}: {move[0]} -> {move[1]}"

def show_position(board, state, neighbours, message=""):
    clear_screen()
    count_trapped = count_trapped_tigers(board, neighbours)
    draw_board(board, state, count_trapped)
    print(message)
    print()

def print_rules():
    """Print the rules of Bagh-Chal in plain words."""
    print()
    print("HOW TO PLAY BAGH-CHAL")
    print(f"Tigers win by capturing {GOATS_TO_WIN} goats.")
    print("Goats win by trapping all tigers so none of them can move.")
    print("Goats move first. At the start, goats are placed one by one")
    print("on any empty point. After all 20 are placed, goats move one")
    print("step along a line to an empty point next to them.")
    print("Tigers move one step, or jump over a goat onto the empty point")
    print("right behind it. The jumped goat is captured.")
    print("Pieces move along the lines. Diagonal lines exist only on")
    print("some points (A1, C1, E1, B2, D2, A3, C3, E3, B4, D4, A5, C5, E5).")
    print("To place a goat, type one point, like C3.")
    print("To move a piece, type two points, like B2 C3.")
    print("When playing against computer, there are three difficulty levels, and you can choose either side")
    print("Type quit to end the game.")
    print()


def show_winner(winner, state):
    """Print who won and why."""
    if winner == GOAT:
        print("Goats win! All tigers are trapped.")
    elif state["goats_captured"] >= GOATS_TO_WIN:
        print(f"Tigers win! They captured {GOATS_TO_WIN} goats.")
    else:
        print("Tigers win! The goats have no legal move.")


def play_two_player(board=None, state=None):
    """Play one game for two people on the same keyboard.

    The optional board and state let us start from a position that is
    close to the end, to test the win messages quickly.
    """
    if board is None:
        board = setup_board()
    if state is None:
        state = new_state()
    neighbours = build_neighbours()
    message = ""

    while True:
        show_position(board, state, neighbours, message)
        winner = check_winner(board, neighbours, state)
        if winner is not None:
            show_winner(winner, state)
            wait_for_enter()
            return
        legal_moves = get_legal_moves(board, neighbours, state)
        move = ask_for_move(legal_moves, state)
        if move is None:
            print("Game ended.")
            wait_for_enter()
            return
        message = last_move_message(SIDE_NAMES[state["turn"]], move)
        board, state = apply_move(board, state, move)

def play_vs_computer(human_side, difficulty, board=None, state=None):
    if board is None:
            board = setup_board()
    if state is None:
        state = new_state()
    neighbours = build_neighbours() 
    depth = DIFFICULTY_DEPTHS[difficulty]
    message= ""

    while True:
        show_position(board, state, neighbours, message)
        winner = check_winner(board, neighbours, state)
        if winner is not None:
            show_winner(winner, state)
            wait_for_enter()
            return
        if state["turn"] == human_side:
            move = ask_for_move(get_legal_moves(board, neighbours, state), state)
            if move is None:
                print("Game ended.")
                wait_for_enter()
                return
            message = last_move_message("You", move)
        else:
            print("Computer is thinking...")
            move = choose_best_move(board, neighbours, state, depth)
            message = last_move_message("Computer", move)
        board, state = apply_move(board, state, move)
                    

    


def main():
    enable_ansi()
    """Show the menu again and again until the player chooses Quit."""
    try:
        while True:
            clear_screen()
            print()

            print("=== Bagh-Chal ===")
            print("1. Play vs Computer")
            print("2. Play (two players)")
            print("3. How to play")
            print("4. Quit")
            choice = input("Choose 1-4: ").strip()
            if choice == "1":
                while True:
                    side = choose_side()
                    if side is not None:
                        break
                while True:
                    difficulty = choose_difficulty()
                    if difficulty is not None:
                        break
                play_vs_computer(side, difficulty)
            elif choice == "2":
                play_two_player()
            elif choice == "3":
                print_rules()
            elif choice == "4":
                print("Goodbye!")
                return
            else:
                print("Please type 1, 2, 3 or 4.")
    except KeyboardInterrupt:
        print("\nGoodbye!")


if __name__ == "__main__":
    main()