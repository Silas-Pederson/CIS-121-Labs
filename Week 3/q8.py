selection=str.lower(input('What flavor of ice cream do you want: '))
if selection=='vanilla':
    print('Here is your vanilla ice cream!')
elif selection=='chocolate':
    print('Here is your chocolate ice cream!')
elif selection=='strawberry':
    print('Here is your strawberry ice cream!')
else:
    print(f'sorry we do not have {selection} ice cream.')
