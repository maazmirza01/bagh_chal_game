# Bagh-Chal: Tigers and Goats in the Terminal

A terminal version of **Bagh-Chal**, a traditional board game from Nepal, written
in Python for the Computational Thinking course (CS 101) at Habib University.

Two players take turns on one keyboard. In the second half of the project, a
computer opponent that looks ahead using the **minimax** algorithm will be added.

**Team**

| Name | Role |
|------|------|
| Maaz [last name] | Person A: board, display and movement rules |
| [Partner's name] | Person B: game state, input and game loop |

---

## Project status

The project is delivered in two parts.

| Part | What it contains | Share | Due | Status |
|------|------------------|-------|-----|--------|
| **Part 1** | Full two-player game in the terminal | 50% | 7 Nov 2026 | In progress |
| **Part 2** | Computer opponent (minimax), difficulty levels, choice of side | 50% | Final submission (date set by the instructor) | Planned |

### Part 1 checklist (two-player game)

- [ ] Module 1: Board setup and connections (Maaz)
- [ ] Module 2: Display (Maaz)
- [ ] Module 3: Move generation (Maaz)
- [ ] Module 4: Game state, applying moves, winner check ([Partner's name])
- [ ] Module 5: Player input and validation ([Partner's name])
- [ ] Module 6: Game loop and menu ([Partner's name])
- [ ] Full two-player game runs from start to finish
- [ ] Tests pass, comments and style checked

### Part 2 checklist (computer opponent)

- [ ] Position scoring function
- [ ] Minimax search (recursive)
- [ ] Difficulty levels: easy, medium, hard
- [ ] Choice to play as tigers or goats against the computer
- [ ] "Play against the computer" option in the menu

---

## How to run

You need Python 3. No extra libraries are used.

```
python main.py
```

To run the tests:

```
python tests_a.py
python tests_b.py
```

Each test file prints a message when every check passes.

---

## How to play

### The board

The board has 25 points in a 5 x 5 grid. Columns are the letters A to E and rows
are the numbers 1 to 5. Pieces sit on the points.

```
    A B C D E
 1  T . . . T
 2  . . . . .
 3  . . . . .
 4  . . . . .
 5  T . . . T
Goats left to place: 20   Goats captured: 0   Turn: Goats
```

`T` is a tiger, `G` is a goat and `.` is an empty point.

Every point is joined by a line to the points directly above, below, left and
right of it. **Diagonal lines exist only on some points**: the ones where the row
number plus the column number (counting from 0) is even. These are A1, C1, E1, B2,
D2, A3, C3, E3, B4, D4, A5, C5 and E5. So B2 to C3 is a legal diagonal step, but
D5 to C4 is not, because neither point has a diagonal line.

### The rules

- There are 4 tigers and 20 goats. The tigers start on the four corners and the
  goats start off the board. **Goats move first.**
- **Placement phase:** while the goats have not all been placed, a goat turn means
  placing one goat on any empty point. Goats already on the board cannot move yet.
- **Movement phase:** once all 20 goats are placed, a goat turn means moving one
  goat one step along a line to an adjacent empty point. Goats never jump.
- **Tigers** move on every one of their turns. A tiger either steps to an adjacent
  empty point, or **jumps** over an adjacent goat in a straight line along the
  board's lines, landing on the empty point directly behind it. The jumped goat is
  captured and removed.
- **Tigers win** when they have captured 5 goats.
- **Goats win** when it is the tigers' turn and no tiger can move.

Where the rules leave room, we decided the following: a tiger is not forced to
capture, a tiger makes only one jump per turn, and if the goats have no legal move
on their turn then the tigers win.

### Typing moves

| Situation | What to type | Example |
|-----------|--------------|---------|
| Placing a goat | the point | `C3` |
| Moving a piece | the start point, a space, the end point | `B2 C3` |
| Leaving the game | `quit` or `q` | `quit` |

Letters can be upper or lower case. If a move is mistyped or not allowed, the
program says so and asks again.

### Example turns

```
    A B C D E
 1  T . . . T
 2  . . . . .
 3  . . . . .
 4  . . . . .
 5  T . . . T
Goats left to place: 20   Goats captured: 0   Turn: Goats
Goats, place a goat (for example C3), or type quit: c3

    A B C D E
 1  T . . . T
 2  . . . . .
 3  . . G . .
 4  . . . . .
 5  T . . . T
Goats left to place: 19   Goats captured: 0   Turn: Tigers
Tigers, move a piece (for example B2 C3), or type quit: a1 b2
```

---

## Project structure

```
bagh-chal/
|-- main.py            Module 6   game loop and menu
|-- constants.py       shared     board size, piece symbols, limits
|-- board.py           Modules 1 and 2   board, connections, display
|-- rules.py           Module 3   legal move generation
|-- state.py           Module 4   game state, applying moves, winner check
|-- player_input.py    Module 5   reading and checking what the player types
|-- tests_a.py         tests for Modules 1 to 3
|-- tests_b.py         tests for Modules 4 and 5
'-- README.md
```

Part 2 will add the computer opponent in its own file, which will use the
functions from `rules.py` and `state.py`.

---

## Who does what (Part 1)

The first half is split between the two of us. Each person owns a set of modules,
writes them, and writes the tests for them. We both review each other's code and
we both have to be able to explain every module.

| Module | File | What it does | Responsible |
|--------|------|--------------|-------------|
| 1. Board setup and connections | `board.py` | Creates the starting board and the map of which points are joined by a line | Maaz |
| 2. Display | `board.py` | Draws the board and the status line in the terminal | Maaz |
| 3. Move generation | `rules.py` | Lists every legal move for the side whose turn it is | Maaz |
| 4. Game state, applying moves, winner check | `state.py` | Tracks goats left and captured, carries out a move, decides who has won | [Partner's name] |
| 5. Player input and validation | `player_input.py` | Turns typed text into moves and keeps asking until the move is legal | [Partner's name] |
| 6. Game loop and menu | `main.py` | Runs the menu and a whole game by calling everything else in order | [Partner's name] |
| Shared constants | `constants.py` | Board size, piece symbols, number of goats | Both |

### Module details

**Module 1: Board setup and connections** (`board.py`, Maaz)

- `setup_board()` creates a 5 x 5 board (a list of lists) with a tiger on each
  corner.
- `build_neighbours()` creates a dictionary that maps every point to the list of
  points it is joined to. Nested loops go through every point, and the diagonal
  neighbours are added only on points where row + column is even.
- `on_board(position)` and `piece_at(board, position)` are small helpers.

**Module 2: Display** (`board.py`, Maaz)

- `board_to_text(board)` builds the text of the board as one string.
- `draw_board(board, state)` prints it together with a status line showing goats
  left to place, goats captured and whose turn it is.

**Module 3: Move generation** (`rules.py`, Maaz)

- `get_legal_moves(board, neighbours, state)` returns every legal move for the
  side to move. It uses three helpers:
  - `placement_moves(board)` for placing a goat on any empty point,
  - `step_moves(board, neighbours, side)` for one-step moves,
  - `jump_moves(board, neighbours)` for tiger captures.
- None of these functions change the board. This matters because the computer
  opponent in Part 2 will call them many times while it thinks ahead.

**Module 4: Game state, applying moves, winner check** (`state.py`, [Partner's name])

- `new_state()` creates the state dictionary.
- `apply_move(board, state, move)` carries out a placement, a step or a jump and
  returns a **new** board and a **new** state, so the originals are never changed.
- `copy_board`, `is_jump` and `jumped_position` are helpers for that.
- `check_winner(board, neighbours, state)` returns the winning side, or `None` if
  the game goes on.

**Module 5: Player input and validation** (`player_input.py`, [Partner's name])

- `parse_position(text)` and `parse_move(text)` turn text such as `B2 C3` into
  positions, using string methods, and return `None` for anything that is not a
  valid point or move.
- `ask_for_move(legal_moves, state)` keeps asking until the player types a legal
  move, or `quit`.
- `position_to_text` and `move_to_text` turn moves back into text for messages.

**Module 6: Game loop and menu** (`main.py`, [Partner's name])

- `play_two_player()` runs one full game: draw, check for a winner, ask for a move,
  apply it, repeat.
- `main()` shows the menu (play, how to play, quit), `print_rules()` explains the
  game and `show_winner()` announces the result.

---

## How the modules connect

```
main.py: play_two_player()
  |-- setup_board(), build_neighbours(), new_state()
  |-- repeat:
  |     |-- draw_board(board, state)
  |     |-- check_winner(board, neighbours, state)
  |     |        '-- get_legal_moves(board, neighbours, state)
  |     |-- if there is a winner: show_winner(...) and stop
  |     |-- legal = get_legal_moves(board, neighbours, state)
  |     |-- move = ask_for_move(legal, state)      (None means the player quit)
  |     '-- board, state = apply_move(board, state, move)
```

### Data formats

| Name | Format | Example |
|------|--------|---------|
| board | list of 5 lists of 5 one-character strings, `board[row][col]` | `board[0][0] == "T"` |
| position | tuple `(row, col)`, both from 0 to 4 | `B2` is `(1, 1)` |
| neighbours | dictionary from a position to the list of positions it is joined to | `neighbours[(0, 0)]` has 3 entries |
| move | tuple `(from_pos, to_pos)`; `from_pos` is `None` when placing a goat | `(None, (2, 2))`, `((0, 0), (0, 2))` |
| state | dictionary with `goats_left`, `goats_captured` and `turn` | `{"goats_left": 20, "goats_captured": 0, "turn": "G"}` |

A move is a jump when the row or the column changes by 2. The captured goat is the
one in the middle.

---

## Part 2: the computer opponent (planned)

The second half adds a computer player, so one person can play against the
computer.

- **Minimax.** The computer tries each of its legal moves, then each reply the
  human could make, then its own next move, and so on down to a fixed depth. It
  scores the positions it reaches and picks the move that is best for it even if
  the human replies as well as possible. The search is a **recursive** function:
  each level calls the same function for the next level with the depth reduced by
  one, and stops at depth 0 or when the game is over.
- **Scoring a position.** A dictionary of weights decides how good a board is for
  the tigers, using things like goats captured, how many moves the tigers have,
  and how many goats can be jumped.
- **Difficulty levels.** Easy, medium and hard differ only in how many moves ahead
  the computer looks. They are stored in a dictionary, for example
  `{"easy": 2, "medium": 3, "hard": 4}`. The exact depths will be tuned once we see
  how fast the search runs.
- **Choosing a side.** The player can choose to be the tigers or the goats. The
  same search works for both: the tigers try to raise the score and the goats try
  to lower it.
- **Menu.** A new "play against the computer" option lets the player pick a side
  and a difficulty.

Part 2 reuses `get_legal_moves`, `apply_move` and `check_winner` unchanged, which
is why those functions never modify the board or state they are given. How Part 2
is split between the two of us will be decided when Part 1 is finished.

Ideas if time allows: alpha-beta pruning to speed up the search, a hint option, and
an undo option.

---

## Python concepts and where we use them

| Concept | Where it is used |
|---------|------------------|
| Recursion | The minimax search in Part 2, which looks ahead by calling itself |
| Nested iteration | Building the connection map, drawing the board, scanning for steps and jumps |
| Lists | The board (a list of lists), lists of moves, lists of neighbours |
| Dictionaries | The neighbour map, the game state, the scoring weights, the difficulty levels |
| Strings | Reading and checking typed moves, drawing the board, menus and messages |
| Functions | The whole program is built from short functions with one job each |
| Input validation | Bad or illegal input is rejected with a clear message and the player is asked again |

---

## Testing

- `tests_a.py` checks the board, the connection map, the display text and the move
  generation (steps, jumps, diagonals, jumps off the edge, trapped tigers).
- `tests_b.py` checks the state, copying, applying moves, the winner check and the
  parsing of typed moves.
- Input handling, the menu and the game loop are tested by playing, using a manual
  checklist: a full placement phase, every kind of bad input, quitting mid-game,
  and starting from hand-made positions to see each win message.

---

## Code standards

- One job per function, short functions, and a docstring on each.
- Meaningful names, 4-space indentation and lines of at most 80 characters.
- Constants instead of typing symbols or numbers directly in the logic.
- Functions do not change the arguments they are given.
- Only `draw_board` prints the board, and only the input functions call `input()`
  for moves.

---

## How we work together

Maaz keeps the repository. [Partner's name] is not on GitHub, so he sends each
finished module to Maaz, who runs the tests and then commits it with
[Partner's name] as the author of the commit, so the history shows who wrote what.
We agreed the formats and function names in a shared design document before
writing any code, so each half fits together.

---

## Credits

- **Maaz** is responsible for the board, the display and the move generation
  (Modules 1 to 3), which are the foundation the rest of the game stands on.
- **[Partner's name]** is responsible for the game state, move application and
  winner check, the input handling and the game loop (Modules 4 to 6), which make
  the game playable and robust.
- **Both of us** designed the game structure, agreed the shared formats, review
  each other's code and test the full game.

The game rules come from the traditional game Bagh-Chal; see the
[Wikipedia article on Bagh-chal](https://en.wikipedia.org/wiki/Bagh-chal).
