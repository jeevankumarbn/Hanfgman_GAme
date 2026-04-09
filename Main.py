import random
words = ["python", "hangman", "programming", "developer", "computer"]
word = random.choice(words)
guessed_letters = []
lives = 6
print("🎯 Welcome to Hangman Game!")
print("You have", lives, "lives")
while lives > 0:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word.strip())
    if "_" not in display_word:
        print("🏆 Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Enter a single valid letter")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!")
    else:
        lives -= 1
        print("❌ Wrong guess!")
        print("Lives left:", lives)
if lives == 0:
    print("\n💀 Game Over!")
    print("The word was:", word)
