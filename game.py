import random

# ------------------ GAME STATE ------------------
game_state = {
    "round": 1,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False,
    "game_over": False
}

# ------------------ TOOL 1: VALIDATE MOVE ------------------
def validate_move(move, bomb_used):
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        return False, "Invalid move. Round wasted."

    if move == "bomb" and bomb_used:
        return False, "Bomb already used. Round wasted."

    return True, "Valid move"

# ------------------ TOOL 2: RESOLVE ROUND ------------------

def resolve_round(user_move, state):
    possible_moves = ["rock", "paper", "scissors"]

    # Bot uses bomb randomly (only once)
    if not state["bot_bomb_used"] and random.random() < 0.2:
        bot_move = "bomb"
    else:
        bot_move = random.choice(possible_moves)

    if user_move == bot_move:
        return "draw", bot_move

    if user_move == "bomb":
        return "user", bot_move

    if bot_move == "bomb":
        return "bot", bot_move

    win_map = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if win_map[user_move] == bot_move:
        return "user", bot_move
    else:
        return "bot", bot_move

# ------------------ TOOL 3: UPDATE GAME STATE ------------------

def update_game_state(state, winner, user_move, bot_move):
    if winner == "user":
        state["user_score"] += 1
    elif winner == "bot":
        state["bot_score"] += 1

    if user_move == "bomb":
        state["user_bomb_used"] = True
    if bot_move == "bomb":
        state["bot_bomb_used"] = True

    state["round"] += 1
    if state["round"] > 3:
        state["game_over"] = True

# ------------------ GAME START ------------------

print("Welcome to Rock-Paper-Scissors-Plus!")
print("Rules:")
print("- Best of 3 rounds")
print("- Moves: rock, paper, scissors, bomb")
print("- Bomb can be used only once")
print("- Invalid input wastes the round")
print("------------------------------------")

# ------------------ MAIN GAME LOOP ------------------

while not game_state["game_over"]:
    user_input = input("Enter your move: ").lower()

    valid, message = validate_move(user_input, game_state["user_bomb_used"])
    if not valid:
        print(message)
        game_state["round"] += 1
        continue

    winner, bot_move = resolve_round(user_input, game_state)
    update_game_state(game_state, winner, user_input, bot_move)

    print(f"\nRound {game_state['round'] - 1}")
    print(f"You played: {user_input}")
    print(f"Bot played: {bot_move}")

    if winner == "draw":
        print("Result: Draw")
    elif winner == "user":
        print("Result: You win this round")
    else:
        print("Result: Bot wins this round")

    print(f"Score → You {game_state['user_score']} : Bot {game_state['bot_score']}")
    print("------------------------------------")

# ------------------ GAME END ------------------

print("\nGame Over!")

if game_state["user_score"] > game_state["bot_score"]:
    print(" Final Result: You Win!")
elif game_state["user_score"] < game_state["bot_score"]:
    print(" Final Result: Bot Wins!")
else:
    print(" Final Result: It's a Draw!")
