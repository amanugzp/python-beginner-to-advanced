import random 

number_to_guess = random.randint(1,100)

while True:
    try:
        guess = int(input("Guess the number between 1 to 100: "))

        # Even/Odd check
        if guess % 2 == 0:
            print("Your guess is Even")
        else:
            print("Your guess is Odd")

        if guess < number_to_guess:
            if abs(guess - number_to_guess) <= 10:
                print("Too Low! But you are very close.")
            else:
                print("Too Low!")
                
        elif guess > number_to_guess:
            if abs(guess - number_to_guess) <= 10:
                print("Too High! But you are very close.")
            else:
                print("Too High!")

        else:
            print("Congratulations! You guessed the number.")
            break

    except ValueError:
        print("Please enter a valid number")