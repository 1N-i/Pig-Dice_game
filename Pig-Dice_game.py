from random import randint

def roll_dice():
    roll = randint(1, 6)
    return roll

while True:
    try:
        num_of_players = int(input("Number of bots (1-3): "))
        if 1 <= num_of_players <= 3: #Change this number to switch the maximum bots number
            break
        raise ValueError
    except ValueError:
        print("Invalid number")

players_scores = [0 for i in range(num_of_players + 1)]

def player_turn():
    current_score = 0
    while True:
        should_roll = input("\nWould you like to roll (y/n)? ").lower()
        if should_roll != "y":
            return current_score

        roll = roll_dice()
        if roll == 1:
            print(f"You rolled a 1, so no points this turn")
            return 0 #
        else:
            current_score += roll
            print(f"You rolled a {roll}")
        print(f"Current score: {current_score}")

def bot_turn():
    return 0

while max(players_scores) < 50: #Change this number to switch the objective value
    for player in range(len(players_scores)):
        print(f"\nPlayer {player + 1} turn started")
        print(f"Your score right now is {players_scores[player]}")

        if player == 0:
            current_score = player_turn()

        else:
            current_score = bot_turn()

        players_scores[player] += current_score
        print(f"Your current score is {players_scores[player]}")

print(f"\nPlayer {players_scores.index(max(players_scores)) + 1} wins with {max(players_scores)} points")