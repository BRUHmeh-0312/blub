import random

num = random.randint(1,50) # random number to guess
max_health = 10 # max number of trys
health = 0 # health or trys

# --------------------

print()
print('='*20)
print('\n', 'Guess the number'.center(17), '\n')
print('='*20)
print()

gamemodes = [
    '1. Trys',
    '2. Endless'
]

print('Chose a gamemode:\n', gamemodes, end='\n\n')
selected_gamemode = input('Enter gamemode: ')

if selected_gamemode == '1':
    input("Press 'enter' to start... ")
    print('\n'*30)
    #   Trys gamemode
    while health < max_health:
        option = int(input(f'Enter the number (1/{max_health}): '))

        if option > num:
            health = health + 1
            print('Too high!')

        elif option < num:
            health = health + 1
            print('Too low!')

        else:
            health = health + 1
            print("\033[0;32m" + "\033[1m" + f'You won in {health} tries!')
            break

    else:
        if health == 1:
            print("\033[0;31m" + "\033[1m" + 'You lost, no try left!')
        else:
            print("\033[0;31m" + "\033[1m" + 'You lost, no tries left!')

else:
    input("Press 'enter' to start... ")
    print('\n'*30)
    #   Endless gamemode
    while True:
        option = int(input(f'Enter the number: '))

        if option > num:
            health = health + 1
            print('Too high!')

        elif option < num:
            health = health + 1
            print('Too low!')

        else:
            health = health + 1
            print("\033[0;32m" + "\033[1m" + f'You won in {health} tries!')
            break
