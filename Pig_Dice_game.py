from random import randint, choice
from time import sleep

total_points_player = total_points_bot = 0
playing_now = choice(["Player", "Bot"])

def switch_player(playing_now):
    if playing_now == "Player":
        return "Bot"
    elif playing_now == "Bot":
        return "Player"

for i in range(5): #while True:

    print(playing_now)
    if playing_now == "Player":
        pass



    playing_now = switch_player(playing_now)