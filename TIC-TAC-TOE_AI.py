import math


board = [' ' for _ in range(9)]

def print_board():
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print('| ' + ' | '.join(row) + ' |')

def available_moves():
    return [i for i, spot in enumerate(board) if spot == ' ']

def empty_squares():
    return ' ' in board

def check_win(player):
    
    for i in range(3):
        if all([board[i*3 + j] == player for j in range(3)]):
            return True
    
    for i in range(3):
        if all([board[i + j*3] == player for j in range(3)]):
            return True
    
    if all([board[i] == player for i in [0, 4, 8]]): return True
    if all([board[i] == player for i in [2, 4, 6]]): return True
    return False

def minimax(state, depth, is_maximizing):
    
    if check_win('O'): # AI wins
        return 10 - depth
    if check_win('X'): # Human wins
        return -10 + depth
    if not empty_squares(): # Draw
        return 0

    if is_maximizing:
        best_score = -math.inf
        for move in available_moves():
            board[move] = 'O'
            score = minimax(board, depth + 1, False)
            board[move] = ' '
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in available_moves():
            board[move] = 'X'
            score = minimax(board, depth + 1, True)
            board[move] = ' '
            best_score = min(score, best_score)
        return best_score

def get_ai_move():
    best_score = -math.inf
    best_move = None
    for move in available_moves():
        board[move] = 'O'
        score = minimax(board, 0, False)
        board[move] = ' '
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

# Main Game Loop
print("--- Unbeatable Tic-Tac-Toe AI ---")
print("Positions are numbered from 0 to 8 like this:")
print("| 0 | 1 | 2 |\n| 3 | 4 | 5 |\n| 6 | 7 | 8 |")
print("---------------------------------")

while empty_squares() and not check_win('X') and not check_win('O'):
    print_board()
    
    # Human Turn
    human_move = -1
    while human_move not in available_moves():
        try:
            human_move = int(input("Enter your move (0-8): "))
        except ValueError:
            print("Invalid input! Enter a number between 0-8.")
            
    board[human_move] = 'X'
    
    if check_win('X') or not empty_squares():
        break
        
    # AI Turn
    print("\nAI is thinking...")
    ai_move = get_ai_move()
    if ai_move is not None:
        board[ai_move] = 'O'

print_board()
if check_win('O'):
    print("AI Wins! Better luck next time.")
elif check_win('X'):
    print("You Win! (Impossible with perfect Minimax)")
else:
    print("It's a Tie!")