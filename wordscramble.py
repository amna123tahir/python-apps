import random
word_bank = [
    ("standup", "Every morning, our fifteen-minute ____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a ____ error."),
    ("compile", "The program won't run until you ____ the code successfully."),
    ("deploy", "It's Friday at 5pm, definitely the best time to ____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I just don't have the ____."),
    ("meeting", "That ninety-minute ____ could have been an email."),
    ("deadline", "Of course we'll hit the ____, no problem! Well, within a couple of days."),
    ("backup", "We finally made a ____ of everything, the day after the laptop died."),
    ("server", "I'm getting a 500 error, which means the ____ is down again."),
    ("prototype", "It's just an early ____, so please ignore that clicking anywhere crashes it."),
]

print(" --- Welcome to Jargon Jumble! ---- ")
print(" ---- A Tech Themed Word Scramble Game ----")


ROUNDS = 5
round_num = 1
score = 0
used = []


while round_num <= ROUNDS:
    word, hint = random.choice(word_bank)
    while (word, hint) in used:
        word, hint = random.choice(word_bank)
    used.append((word, hint))
    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters).upper()

    print()
    print("---------------")
    print(f"Round {round_num} of {ROUNDS}")
    print("---------------")
    print()
    print(f"Scrambled word: {scrambled_word}")
    print()

    guess = input("Guess the word (or type 'hint', 'skip', or 'quit'): ").strip().lower()

    if guess == "hint":
        print(f"Hint: {hint}")

        guess = input( "Your guess (or type 'skip' or 'quit'): ").strip().lower()

    if guess == "quit":
        print("--thanks for playing!")
        break
    elif guess == "skip":
        print()
        print(f"--skipped! The word was '{word}'.")

    elif guess == word:
        score += 1
        print("correct!")

    else:
        print(f"sorry, the word was '{word}'.")
    round_num += 1


print()
print(f"Final score: {score}/{ROUNDS}")

if score == ROUNDS:
    print("-- perfect score -- ")
elif score >= 3:
    print(" -- Good job -- ")
elif score >= 1:
    print(" -- Not bad --")
else:
    print(" -- Need more tech jargon knowledge -- ")
