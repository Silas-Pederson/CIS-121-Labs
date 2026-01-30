from random import randint
value = randint(0,1) #picks a random integer. Either 0 or 1.
guess= int(input('Pick a number between 0 and 1: '))
if guess == value:
    print('Correct!')
else:
    print('Incorrect')