import random

print("""
 _   _    _    _   _   ____ __  __    _    _   _
| | | |  / \\  | \\ | | / ___|  \\/  |  / \\  | \\ | |
| |_| | / _ \\ |  \\| || |  _| |\\/| | / _ \\ |  \\| |
|  _  |/ ___ \\| |\\  || |_| | |  | |/ ___ \\| |\\  |
|_| |_/_/   \\_\\_| \\_| \\____|_|  |_/_/   \\_\\_| \\_|
""")

stages = [
'''
  +---+
  |   |
      |
      |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
'''
]
words_list = ["aardvark","apple", "banana", "orange", "grape", "mango", "camel", "tiger", "zebra", "lion", "rabbit", "pizza", "burger", "sandwich", "chocolate", "cookie", "computer", "keyboard", "monitor", "internet", "python", "school", "teacher", "student", "library", "science", "football", "cricket", "tennis", "hockey", "baseball", "mountain", "river", "ocean", "forest", "desert", "airplane", "bicycle", "train", "rocket", "submarine", "elephant", "giraffe", "kangaroo", "dolphin", "penguin", "umbrella", "adventure", "triangle", "hospital", "microscope"]
chosen_word = random.choice(words_list)
word_length = len(chosen_word)
end_of_game = False
lives = 6

print(f"Pssst, the solution is {chosen_word}.")

display = []
for _ in range(word_length):
    display += "_"

while not end_of_game:
    guess = input("Guess a letter: ").lower()

    if guess in display:
        print(f"You already guessed {guess}")

    for position in range(word_length):
        letter = chosen_word[position]
        if letter == guess:
            display[position] = letter

    if guess not in chosen_word:
     print(f"Sorry, {guess} is not in the word.You lose a life")
     lives -= 1
     if lives == 0:
        end_of_game = True
        print("You lose!")

print(" ".join(display))

if "_" not in display:
     end_of_game = True
     print("You won!")
print(stages[lives])