import random

def play_game():
    print("\n" + "=" * 40)
    name = input("Enter your name: ").strip()
    print(f"Welcome, {name}! Let's play Word Quest.")

    words = ["code", "python", "computer", "ai", "algorithm", "developer", "terminal"]
    word = random.choice(words)
    
    guesses = set()
    turns = 5

    print(f"\nWord length: {len(word)} letters")
    print("Guess one letter at a time!")

    while turns > 0:
        failed = 0
        display_word = []

        for letter in word:
            if letter in guesses:
                display_word.append(letter)
            else:
                display_word.append("_")
                failed += 1

        print("\nCurrent word:", " ".join(display_word))

        if failed == 0:
            print(f"\n🎉 Congratulations {name}, You Win!")
            print(f"The secret word was indeed: '{word}'")
            break

        guess = input("\nGuess a letter: ").lower().strip()

        # Input Validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single valid letter (A-Z).")
            continue

        if guess in guesses:
            print("⚠️ You already guessed that letter!")
            continue

        guesses.add(guess)

        if guess not in word:
            turns -= 1
            print(f"❌ Wrong! '{guess}' is not in the word.")
            print(f"Remaining attempts: {turns}")

            if turns == 0:
                print(f"\n😔 Sorry {name}, you ran out of guesses.")
                print(f"The word was: '{word}'")

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nWould you like to play again? (y/n): ").lower().strip()
        if again != 'y':
            print("Thanks for playing! Have a great day!")
            break