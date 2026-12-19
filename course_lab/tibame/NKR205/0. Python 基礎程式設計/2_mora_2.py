import random

mora = ['rock', 'paper', 'scissors', 'rock', 'paper', 'scissors']

user = int(input('Enter 0 (rock), 1 (paper), 2 (scissors), 3 (rock), 4 (paper), 5 (scissors): '))
comp = random.randint(0, 5)

if user not in (0, 1, 2, 3, 4, 5):
    print('Invalid input!')
else:
    print(f'You: {mora[user]} [{user // 3}], Computer: {mora[comp]} [{comp // 3}]')
    
    if user // 3 != comp // 3 or user == comp:
            print('even!')
    elif (user - comp) % 3 == 1:
        print('win!')
    else:
        print('lose!')
