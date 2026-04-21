from random import randint 

moves = {
    "r": 0,
    "p": 1,
    "s":2
}

moves_names = ["rock", "paper", "scissors"]

results = {
    (0,1):"comp",
    (0,2):"user",
    (1,0):"user",
    (1,2):"comp",
    (2,0):"comp",
    (2,1):"user",
}

rounds_count = 5
round = 0

summary = list()

wins = {
    "user": 0,
    "comp": 0,
    "draw": 0
}

while round < rounds_count:
    user_move = input("Your move ([r]ock, [p]aper, [s]cissors) -> ")
    if user_move not in moves:
        continue

    round +=1

    user_idx = moves[user_move]    
    computer_idx = randint(0,2)

    if user_idx == computer_idx:
        result = "draw"
    else:
        result = results[(user_idx, computer_idx)]

    wins[result] = wins[result] + 1

    summary.append((moves_names[user_idx],moves_names[computer_idx],result))
    print(moves_names[user_idx],moves_names[computer_idx],": winner:",result)
    
print("\tSUMMARY")
print("user\tcomp\twinner")
print("------------------------")
for x in summary:
    print(x[0],x[1],x[2])
print("The user won",wins["user"],"games, the computer",wins["comp"],", and there were",wins["draw"],"draws")




