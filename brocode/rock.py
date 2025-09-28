import random
while True:
    choices= ["rock","paper","scissors"]

    computer= random.choice(choices)
    player=None
    while player not in choices:
        player =input("rock,paper,scissors?: ").lower()
        
    if computer == player:
        print("player: ",player)
        print("computer: ",computer)
        print("TIE!")
    elif player == "rock":
        if computer =="paper":
            print("player: ",player)
            print("computer: ",computer)
            print("You Lose!")    
        if computer =="scissors":
            print("player: ",player)
            print("computer: ",computer)
            print("You win!")
    elif player == "paper":
        if computer =="scissors":
            print("player: ",player)
            print("computer: ",computer)
            print("You Lose!")    
        if computer =="rock":
            print("player: ",player)
            print("computer: ",computer)
            print("You win!")
    elif player == "scissors":
        if computer =="rock":
            print("player: ",player)
            print("computer: ",computer)
            print("You Lose!")    
        if computer =="paper":
            print("player: ",player)
            print("computer: ",computer)
            print("You win!")
    playagain= input("Play again? (yes,no): ").lower()
    
    if playagain != "yes":
        break
print("bye!")