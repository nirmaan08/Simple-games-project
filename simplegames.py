import random
def main():
    while True:
        print("--------WELCOME TO A SIMPLE GAME MENU--------")
        print("1. ROCK PAPER SCISSOR GAME")
        print("2. DICE ROLL GAME")
        print("3. EXIT")
        choice = int(input("ENTER YOUR CHOICE"))
        if choice == 1:
            play_rps()
        elif choice == 2:
            diceroll()
        elif choice == 3:
            break
        else:
            print("ENTER A VALID CHOICE")


choices = ["rock","paper","scissors"]

def winner(player,computer):
    if player == computer:
        return "DRAW"
    wins = {("rock","scissors"),("scissors","paper"),("paper","rock")}
    if player and computer in wins:
        return "player"
    else:
        return "computer"
    

def play_rps():
    score = {"player":0,"computer":0,"draws":0}
    print ("ROCK PAPER SCISSORS GAME")
    while True:
        print("1. ROCK  2. PAPER  3. SCISSOR  4. END GTAME  5. BACK TO MAIN MENU")
        choice = input("ENTER YOUR CHOICE: ")
        if choice in ("1","2","3"):
            user = choices[int(choice)-1]
            comp = random.choice(choices)
            result = winner(user,comp)
            if result == "player":
                print("YOU WON")
                score["player"] += 1
            elif result == "computer":
                print("COMPUTER WON")
                score["computer"] += 1
            else:
                print("DRAW")
                score["draws"] = 1
        elif int(choice) == 4:
            print("--------FINAL SCORE--------")
            print("YOU: ",score["player"],"COMPUTER: ",score["computer"],"DRAWS: ",score["draws"])
            break
        elif int(choice) == 5:
            break
        else:
            print("INVALID CHOICE")


def diceroll():
    score = {"USER":0,"COMPUTER":0,"DRAW":0}
    print("DICEROLL GAME")
    while True:
        print("1. DICE ROLL  2. END GAME  3. MAIN MENU")
        choice = int(input("ENTER CHOICE"))
        if choice == 1:
            user = random.randint(1,6)
            comp = random.randint(1,6)
            print("USER ROLLED: ",user)
            print("COMPUTER ROLLED: ",comp)
            if user>comp:
                print("YOU WIN")
                score["USER"] += 1
            elif comp>user:
                print("COMPUTER WINS")
                score["COMPUTER"] += 1
            else:
                print("DRAW")
                score["DRAW"] += 1
        elif choice == 2:
            print("--------FINAL SCORE--------")
            print("YOU: ",score["USER"],"COMPUTER: ",score["COMPUTER"],"DRAWS: ",score["DRAW"])
            main()
        elif choice == 3:
            main()
        else:
            print("INVALID CHOICE")
        


main()