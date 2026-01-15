import random

try:
    import logo_art
except ImportError:
    logo_art = None

def vault_crack_game():
    if logo_art:
        print(logo_art.logo)

    best_score = None  # Scoreboard: lowest attempts

    while True:  # Main menu loop
        print("\nWelcome to the Vault Crack Game!")
        print("1. Play")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            while True:  # Game round loop
                print("\nEvery challenge has rules. These are yours.")
                print("The vault is locked by a single number between 1-100. Crack it!")
                print("Rules:")
                print("1. Guess a number between 1 and 100.")
                print("2. Type 0 anytime to exit the round.")
                print("3. After each guess, you'll be told if your guess is too high, too low, or correct.\n")

                secret_number = random.randint(1, 100)
                attempts = 0

                while True:  # Guessing loop
                    guess = input("Enter your guess (or 0 to exit): ")

                    try:
                        guess = int(guess)
                    except ValueError:
                        print("Please enter a valid number.")
                        continue

                    if guess == 0:
                        print("Exiting current round...")
                        break

                    if guess < 1 or guess > 100:
                        print("Your guess is out of bounds. Please guess a number between 1 and 100.")
                        continue

                    attempts += 1

                    if guess < secret_number:
                        print("Too low! Try again.")
                    elif guess > secret_number:
                        print("Too high! Try again.")
                    else:
                        print(" You got it!")
                        print(f"Congratulations! You've cracked the vault in {attempts} attempts!")

                        # Update scoreboard
                        if best_score is None or attempts < best_score:
                            best_score = attempts
                            print(" New Best Score!")

                        print(f"Best Score So Far: {best_score} attempts")
                        break

                # Ask to play another round or quit
                while True:
                    replay = input("\nDo you want to play another round? (yes/no): ").strip().lower()
                    if replay in ['yes', 'y']:
                        break
                    elif replay in ['no', 'n']:
                        print("Thanks for playing! Goodbye ")
                        return
                    else:
                        print("Invalid input. Please enter 'yes' or 'no'.")

        elif choice == "0":
            print("Thanks for playing! Goodbye ")
            return

        else:
            print("Invalid choice. Please enter 1 or 0.")

vault_crack_game()





