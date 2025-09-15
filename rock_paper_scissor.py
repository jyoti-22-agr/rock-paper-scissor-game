import random

def R_S():
    a = 0 , 1 , 2
    return random.choice(a)


print('''RULE OF THE GAME:
    PRESS
    0 FOR ROCK
    1 FOR PAPER
    2 FOR SCISSORS
    ''')
playing = True

while playing ==True:
    u = int(input("Enter your choice (0/1/2): "))
    if u not in (0 , 1 , 2):
        print("invalid input!")
        
    else:
        c = R_S()
        print("Computer chose :", c)

        if u == c:print("It's a tie")

        elif u > c or (u==0 and c==2) :
            print("Congrats!! You win..\n")

        elif c > u or (c==0 and u==2):
            print("OOPS!! You lose..\n")

        else:
            print("Invalid input")


        while True:
            choice = input("Do you want to play again? (y/n): ").lower()
            if choice == "y":
                break  # Play again
            elif choice == "n":
                print("THANKS FOR PLAYING!")
                playing = False
                break
            else:
                print("Invalid input! Please enter 'y' or 'n'.")



