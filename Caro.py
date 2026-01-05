import os
import json
import sys
import time
import ai_caro  

SIZE = 15
SAVE_FILE = "caro_save.json"
EMPTY = '.'

def save_game_data(board, turn, mode, human_side):
    data = {
        "board": board,
        "turn": turn,
        "mode": mode,
        "human_side": human_side
    }
    try:
        with open(SAVE_FILE, 'w') as f:
            json.dump(data, f)
    except Exception as e:
        print(f"Loi khi luu game: {e}")

def load_game_data():
    if not os.path.exists(SAVE_FILE):
        return None
    try:
        with open(SAVE_FILE, 'r') as f:
            data = json.load(f)
        return data
    except:
        return None

def delete_save_file():
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)

def create_board():
    return [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]

def print_board(board):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n" + "="*40)
    print("      GAME CARO - by Tung      ")
    print("="*40)
    
    header = "   " + " ".join([f"{i%10}" for i in range(SIZE)])
    print(header)
    print("  " + "-" * (SIZE * 2))
    
    for i in range(SIZE):
        row_str = " ".join(board[i])
        print(f"{i:2}|{row_str}|")
    print("  " + "-" * (SIZE * 2))
    print("Go 'menu' de luu va ve trang chu.")

def check_win(board, r, c, player):
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    for dr, dc in directions:
        count = 1
        for k in range(1, 5):
            nr, nc = r + k*dr, c + k*dc
            if 0 <= nr < SIZE and 0 <= nc < SIZE and board[nr][nc] == player:
                count += 1
            else: break
        for k in range(1, 5):
            nr, nc = r - k*dr, c - k*dc
            if 0 <= nr < SIZE and 0 <= nc < SIZE and board[nr][nc] == player:
                count += 1
            else: break     
        if count >= 5: return True
    return False

def play_game(board, current_player, mode, human_side):
    while True:
        print_board(board)
             
        is_human_turn = True
        
        if mode == 'pve':                          
            if current_player != human_side:
                is_human_turn = False
        
        if not is_human_turn:
            print(f">> AI ({current_player}) dang tinh nuoc di...", end="", flush=True)
            time.sleep(0.5)
    
            move = ai_caro.find_best_move(board, current_player)
            
            if move:
                r, c = move
            else:
                print("Hòa cờ (AI không tìm được nước đi)!")
                break
                
            board[r][c] = current_player
            if check_win(board, r, c, current_player):
                print_board(board)
                print(f"\n>>> AI ({current_player}) DA CHIEN THANG! BAN DA THUA! 🤖 <<<")
                delete_save_file()
                input("An Enter de ve menu...")
                return True
                
            current_player = 'O' if current_player == 'X' else 'X'
            save_game_data(board, current_player, mode, human_side)
            continue
            
        print(f">> Luot cua BAN ({current_player})")
        user_input = input("Nhap Hang Cot (VD: 7 7) hoac 'menu': ").lower()
        
        if user_input == 'menu':
            save_game_data(board, current_player, mode, human_side)
            return False
        
        try:
            parts = user_input.split()
            if len(parts) != 2: continue
            r, c = int(parts[0]), int(parts[1])
            
            if not (0 <= r < SIZE and 0 <= c < SIZE):
                print("Toa do ngoai ban co!")
                time.sleep(1)
                continue
            if board[r][c] != EMPTY:
                print("O nay da co nguoi danh!")
                time.sleep(1)
                continue
                
            board[r][c] = current_player
            
            if check_win(board, r, c, current_player):
                print_board(board)
                if mode == 'pve':
                    print("\n🎉 CHUC MUNG! BAN DA DANH BAI AI! 🎉")
                else:
                    print(f"\n🎉 CHUC MUNG! PHE {current_player} DA CHIEN THANG! 🎉")
                delete_save_file()
                input("An Enter de ve menu...")
                return True
            
            current_player = 'O' if current_player == 'X' else 'X'
            save_game_data(board, current_player, mode, human_side)
            
        except ValueError:
            pass

def main_menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n" + "#"*40)
        print("       HE THONG GAME CARO 2.0      ")
        print("#"*40)
        print("\n1. BAT DAU VAN MOI (New Game)")
        print("2. TIEP TUC (Load Game)")
        print("3. THOAT (Exit)")
        print("-" * 30)
        
        choice = input("Moi chon: ")
        
        if choice == '1':
            mode_choice = ''
            while mode_choice not in ['1', '2']:
                print("\nChon che do choi:")
                print("1. Nguoi dau voi Nguoi (PvP)")
                print("2. Nguoi dau voi May (PvE)")
                mode_choice = input(">> Chon (1-2): ")
            
            mode = 'pvp' if mode_choice == '1' else 'pve'
            
            human_side = ''
            while human_side not in ['X', 'O']:
                human_side = input("\nBan muon cam quan nao (X di truoc, O di sau)? ").upper()
            
            new_board = create_board()                     
            play_game(new_board, 'X', mode, human_side)
            
        elif choice == '2':
            data = load_game_data()
            if data is None:
                print("\n>> KHONG TIM THAY FILE SAVE!")
                input("Enter de quay lai...")
            else:
                print("\n>> Da tai du lieu cu...")
                play_game(data['board'], data['turn'], data.get('mode', 'pvp'), data.get('human_side', 'X'))
                
        elif choice == '3':
            sys.exit()

if __name__ == "__main__":
    main_menu()