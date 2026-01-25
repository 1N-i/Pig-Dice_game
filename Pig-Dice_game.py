from random import randint

def roll_dice():
    roll = randint(1, 6)
    return roll

while True:
    try:
        num_of_players = int(input("Number of players (2-4): "))
        if 2 <= num_of_players <= 4: #Change this number to switch the maximum player number
            break
        raise ValueError
    except ValueError:
        print("Invalid number")

players_scores = [0 for i in range(num_of_players)]

while max(players_scores) < 50: #Change this number to switch the objective value
    for player in range(len(players_scores)):
        print(f"\nPlayer {player + 1} turn started")
        print(f"Your score right now is {players_scores[player]}")
        current_score = 0

        while True:
            should_roll = input("\nWould you like to roll (y/n)? ").lower()
            if should_roll != "y":
                break

            roll = roll_dice()
            if roll == 1:
                print(f"You rolled a 1, so no points this turn")
                current_score = 0
                break
            else:
                current_score += roll
                print(f"You rolled a {roll}")
            print(f"Current score: {current_score}")

        players_scores[player] += current_score
        print(f"Your current score is {players_scores[player]}")

print(f"\nPlayer {players_scores.index(max(players_scores)) + 1} wins with {max(players_scores)} points")