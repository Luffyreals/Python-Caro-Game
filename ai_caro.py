import random

SCORE_WIN = 100000000
SCORE_OPEN_4 = 1000000
SCORE_BLOCK_4 = 50000 
SCORE_OPEN_3 = 5000
SCORE_BLOCK_3 = 100
SCORE_OPEN_2 = 10

def get_score_consecutive(count, open_ends, current_turn):
    if count >= 5: return SCORE_WIN

    if count == 4:
        if open_ends == 2: return SCORE_OPEN_4 # .XXXX. -> Chắc thắng
        if open_ends == 1: return SCORE_BLOCK_4 # OXXXX.
        
    if count == 3:
        if open_ends == 2: return SCORE_OPEN_3 # .XXX.
        if open_ends == 1: return SCORE_BLOCK_3
        
    if count == 2:
        if open_ends == 2: return SCORE_OPEN_2
        
    return 0

def evaluate_position(board, r, c, player):
    SIZE = len(board)
    opponent = 'O' if player == 'X' else 'X'
    
    total_score = 0
    
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    
    for dr, dc in directions:
        my_count = 1
        open_ends = 0
        
        for k in range(1, 6):
            nr, nc = r + k*dr, c + k*dc
            if 0 <= nr < SIZE and 0 <= nc < SIZE:
                if board[nr][nc] == player: my_count += 1
                elif board[nr][nc] == '.': 
                    open_ends += 1
                    break 
                else: break 
            else: break 

        for k in range(1, 6):
            nr, nc = r - k*dr, c - k*dc
            if 0 <= nr < SIZE and 0 <= nc < SIZE:
                if board[nr][nc] == player: my_count += 1
                elif board[nr][nc] == '.': 
                    open_ends += 1
                    break
                else: break
            else: break
            
        total_score += get_score_consecutive(my_count, open_ends, True)
        
        enemy_count = 1 
        open_ends_e = 0
        
        for k in range(1, 6):
            nr, nc = r + k*dr, c + k*dc
            if 0 <= nr < SIZE and 0 <= nc < SIZE:
                if board[nr][nc] == opponent: enemy_count += 1
                elif board[nr][nc] == '.': 
                    open_ends_e += 1
                    break
                else: break
            else: break
            
        for k in range(1, 6):
            nr, nc = r - k*dr, c - k*dc
            if 0 <= nr < SIZE and 0 <= nc < SIZE:
                if board[nr][nc] == opponent: enemy_count += 1
                elif board[nr][nc] == '.': 
                    open_ends_e += 1
                    break
                else: break
            else: break
        
        total_score += get_score_consecutive(enemy_count, open_ends_e, False)
        
    return total_score

def find_best_move(board, current_player):
    SIZE = len(board)
    best_score = -1
    best_moves = []
      
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == '.': 
                score = evaluate_position(board, r, c, current_player)
                
                if score > best_score:
                    best_score = score
                    best_moves = [(r, c)]
                elif score == best_score:
                    best_moves.append((r, c))
    
    if best_moves:
        return random.choice(best_moves) 
    return None