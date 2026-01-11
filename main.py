import numpy as np

ROWS, COLS = 6, 7  # typical connect four board

# board dimensions: 6 rows (height), 7 columns (width)

def create_board():
    return np.zeros((ROWS, COLS), dtype=int)  # np.zeroes creates a matrix of 0's
    

def drop_piece(board, col, piece):
    for row in range(ROWS - 1, -1, -1):  # Start from the bottom row
        if board[row, col] == 0:  # Check if cell is empty
            board[row, col] = piece  # Place the piece in the first available row
            return True
    return False

def print_board(board):
    print(board)

def check_win(board, piece):
    # Check horizontal locations for win
    for r in range(ROWS): # iterates over rows
        for c in range(COLS - 3): # iterates over columns but only up to the 4th column from the right
            if all(board[r, c + i] == piece for i in range(4)): # checks if all 4 cells are the same piece
                return True
    # Check vertical locations for win
    for r in range(ROWS - 3):
        for c in range(COLS):
            if all(board[r + i, c] == piece for i in range(4)):
                return True
    # Check positively sloped diagonals
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r + i, c + i] == piece for i in range(4)):
                return True
    # Check negatively sloped diagonals
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r - i , c + i] == piece for i in range(4)):
                return True
    
    return False

def play_game(): # Main game loop
    board = create_board() # Create a new board
    turn = 1 # Player 1 starts

    while True: # Infinite loop
        print_board(board)
        col = int(input(f"Player {turn}, (1-{COLS}), choose column: ")) - 1 # Ask for input
        if 0 <= col < COLS and drop_piece(board, col, turn): # Check if input is valid and move is successful
            if check_win(board, turn): # Check if player has won
                print_board(board)
                print(f"Player {turn} wins!")
                break # End the game
            turn = 3 - turn # Switch players
        else:
            print("Invalid move! Try again.")

play_game()