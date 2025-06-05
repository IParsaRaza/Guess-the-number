import random
# Function to start the game
def start_game():
    streak = 0  # Keeps track of consecutive wins
    total_points = 0  # Keeps track of the total points

    print("Welcome to the Number Guessing Game!")

    while True:
        print("\nNew Round!")
        print("I am thinking of a number between 1 and 100.")

        # The computer picks a random number
        secret_number = random.randint(1, 100)

        # Keep track of the number of guesses
        attempts = 0

        # Start the game loop
        while True:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                points = max(100 - (attempts - 1) * 10, 0)  # Points decrease with each guess
                total_points += points
                streak += 1
                print(f"Congratulations! You guessed the number in {attempts} attempts!")
                print(f"You earned {points} points this round.")
                print(f"Your streak is now {streak} wins in a row!")
                print(f"Total points: {total_points}")
                break

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print(f"\nThanks for playing! Your final score is {total_points} points!")
            print(f"Your best streak was {streak} wins in a row!")
            break

# Run the game
start_game()
