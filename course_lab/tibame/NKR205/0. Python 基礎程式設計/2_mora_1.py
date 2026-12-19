import random

mora = ['rock', 'paper', 'scissors']

user = int(input('Enter 0 (rock), 1 (paper), 2 (scissors): '))
comp = random.randint(0, 2)

if user not in (0, 1, 2):
    print('Invalid input!')
else:
    print(f'You: {mora[user]}, Computer: {mora[comp]}')
    
    if user == comp:
        print('even!')
    elif (user - comp) % 3 == 1:
        print('win!')
    else:
        print('lose!')
