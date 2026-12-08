
import random

restart = "yes"

while restart == "yes":

    num = random.randint(1, 100)
    print("hint:", num)
    count = 0
    print("\nGuess a number between 1 and 100")

    while True:

        num2 = int(input("Guess a number: "))
        count += 1

        if num2 > num:
            print("Guessed number is too high!")

        elif num2 < num:
            print("Guessed number is too low!")

        else:
            print("Congratulations! You guessed the number!")
            print("Total Attempts:", count)
            break

    restart = input("\nDo you want to play again? (yes/no): ").lower()

print("Thank you for playing!")



