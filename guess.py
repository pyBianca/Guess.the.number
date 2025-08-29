import random

print("Welcome to the game find the number'!")
print("Find the number I have in my mind from 1 - 50")

secret = random.randint(1, 50)   # ο μυστικός αριθμός

# Επανάληψη μέχρι να βρεθεί ο σωστός αριθμός
while True:
    guess_text = input("Give your number: ")
    
    # Μετατροπή  σε ακέραιο
    guess = int(guess_text)

    # Έλεγχος
    if guess == secret:
        print("🎉 BRAVO! You found it")
        break   # σταματάει το loop
    elif guess < secret:
        print("🔼 The secret mumber is bigger.")
    else:
        print("🔽 The secret mumber is smaller.")

