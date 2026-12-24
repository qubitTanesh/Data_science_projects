import random 

easy_level = ["Cat","Dog","Sun","Book","Car","Tree","Ball","Fish","Milk","Chair"]
medium_level = ["Planet","Castle","Bridge","Laptop","Rocket","Garden","Pirate","Camera","Dragon","Market"]
hard_level = ["Pharaoh","Cryptic","Zephyr","Oblivion","Quasar","Labyrinth","Alchemy","Nebula","Eclipse","Mythical"]

print('Welcome to the word guessing game!')
print('guess the word')

level = input('Choose a level (easy, medium, hard): ').lower()

if level == 'easy':
    word = random.choice(easy_level)
elif level == 'medium':
    word = random.choice(medium_level)
elif level == 'hard':
    word = random.choice(hard_level)   
else:
    print('Invalid level. defaulting to easy level.')
    word = random.choice(easy_level)
    
attempts = 0
print('guess the word')
while True:
    guess = input('Enter your guess: ').title()
    attempts += 1
    
    if guess == word:
        print(f'Congratulations! You guessed the word "{word}" in {attempts} attempts.')
        break
    hint = ''
    for i in range(len(word)):
        if i < len(guess) and guess[i] == word[i]:
            hint += guess[i]
        else:
            hint += '_'
    print(f'Hint: {hint}')
print('Thanks for playing!')