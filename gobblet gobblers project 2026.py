board = [[], [], [], [], [], [], [], [], []]

# The pieces
left = {"X1": 2, "X2": 2, "X3": 2, "O1": 2, "O2": 2, "O3": 2}

# ways to win the game
lines = [[0, 1, 2], [3, 4, 5], [6, 7, 8],
         [0, 3, 6], [1, 4, 7], [2, 5, 8],
         [0, 4, 8], [2, 4, 6]]

def symbol(spot):
    if spot == []:
        return ".."
    return spot[-1]

def show_board():
    print()
    print(symbol(board[0]), "|", symbol(board[1]), "|", symbol(board[2]))
    print("------------")
    print(symbol(board[3]), "|", symbol(board[4]), "|", symbol(board[5]))
    print("------------")
    print(symbol(board[6]), "|", symbol(board[7]), "|", symbol(board[8]))
    print()
# prints 3x3 grid

def show_hands():
    print("X has: X1 =", left["X1"], "| X2 =", left["X2"], "| X3 =", left["X3"])
    print("O has: O1 =", left["O1"], "| O2 =", left["O2"], "| O3 =", left["O3"])
# prints how many pieces each player has left


show_board()
show_hands()

def can_place(piece, spot):
    if board[spot] == []:
        return True
    top = board[spot][-1]
    return int(top[1]) < int(piece[1])
# determines if a piece is supposed to be on the board

def place_piece(piece, spot):
    if left[piece] == 0:     # checks if the player still have this piece in their hand?
        print("No", piece, "left!")
        return False
    if not can_place(piece, spot):  # 
        print("You can only cover a smaller piece!")
        return False
    left[piece] = left[piece] - 1
    board[spot].append(piece)
    return True   # Tell the game the move worked

def move_piece(player, from_spot, to_spot):    # checks if theres anything on the spot you're moving from?
    if board[from_spot] == []:
        print("Nothing there to move!")
        return False
    piece = board[from_spot][-1]
    if piece[0] != player:
        print("That piece isn't yours!")
        return False
    if from_spot == to_spot:             # checks if the piece being moved to a different spot?
        print("Pick a different spot!")
        return False
    if not can_place(piece, to_spot):       # checks if the rules of the game allow it
        print("You can only cover a smaller piece!")
        return False
    board[from_spot].pop()
    board[to_spot].append(piece)
    return True

def top_owner(spot):
    if board[spot] == []:         # Empty spot
        return ""
    return board[spot][-1][0]

def check_winner():             #  Checks all 8 winning lines
    for line in lines:
        a = top_owner(line[0])
        b = top_owner(line[1])
        c = top_owner(line[2])
        if a != "" and a == b and b == c:     # Find who owns the top piece on each of the 3 spots
            return a
    return ""

def ask_spot(question):               #  Keeps asking until the player types a number from 1 to 9.
    while True:
        answer = input(question)
        if answer.isdigit() and 1 <= int(answer) <= 9:          # Shows the question
            return int(answer) - 1
        print("Type a number from 1 to 9.")


player = "X"

while True:
    show_board()
    show_hands()
    print("Player", player, "- your turn")
    choice = input("Type p to place a piece or m to move one: ")
    done = False





