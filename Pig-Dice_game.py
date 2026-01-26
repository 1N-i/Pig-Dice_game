from random import randint
from time import sleep

def roll_dice():
    roll = randint(1, 6)
    return roll

def player_turn():
    current_score = 0
    while True:
        should_roll = input("\nWould you like to roll (y/n)? ").lower()
        if should_roll != "y":
            return current_score

        roll = roll_dice()
        if roll == 1:
            print(f"You rolled a 1, so no points this turn")
            return 0 #Current score of 0
        else:
            current_score += roll
            print(f"You rolled a {roll}")
        print(f"Current score: {current_score}")

def bot_turn(position):
    current_score = 0
    own_objective = objective/5
    if position == "first":
        own_objective = objective/6.25
    elif position == "last":
        own_objective = objective/2.95

    while True:
        print("\nWould you like to roll (y/n)? ") #should_roll
        sleep(1.25) #To create the idea of someone choosing
        should_roll = "n"
        if current_score <= own_objective:
            should_roll = "y"

        if should_roll != "y":
            return current_score

        roll = roll_dice()
        if roll == 1:
            print(f"You rolled a 1, so no points this turn")
            return 0 #Current score of 0
        else:
            current_score += roll
            print(f"You rolled a {roll}")
        print(f"Current score: {current_score}")

while True:
    try:
        num_of_players = int(input("Number of bots (1-3): "))
        if 1 <= num_of_players <= 3: #Change this number to switch the maximum bots number
            break
        raise ValueError
    except ValueError:
        print("Invalid number")

players_scores = [0 for i in range(num_of_players + 1)]
objective = 50 #Change this number to switch the objective value

while max(players_scores) < objective:
    for player in range(len(players_scores)):
        sorted_scores = sorted(players_scores)
        if players_scores[player] == sorted_scores[0]:
            position = "last"
        elif players_scores[player] == sorted_scores[-1]:
            position = "first"

        print(f"\nPlayer {player + 1} turn started")
        print(f"Your score right now is {players_scores[player]}")

        if player == 0:
            current_score = player_turn()
        else:
            current_score = bot_turn(position)
        players_scores[player] += current_score
        print(f"Your current score is {players_scores[player]}")

print(f"\nPlayer {players_scores.index(max(players_scores)) + 1} wins with {max(players_scores)} points")