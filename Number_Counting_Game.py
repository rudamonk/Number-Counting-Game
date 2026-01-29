import random
import time
import os
startTimer = ['3', '2', '1']
timer = 5
low = 3
high = 7

print('Made by Rudy Gerweck')
time.sleep(1)
os.system('clear')

def game():
    while True:
        randomNumber = random.randint(low, high)
        randomNumberList = [random.randint(1, 3) for _ in range(randomNumber)]
        for num in startTimer:
            os.system('clear')
            print(num)
            time.sleep(1)
        os.system('clear')
        for item in randomNumberList:
            print(item)
        time.sleep(timer)
        os.system('clear')
        howManyGuess = input('How many numbers were there?\n= ')
        try:
            howMany = int(howManyGuess)
            if howMany == len(randomNumberList):
                print('That is correct!!')
                time.sleep(2)
                break
            else:
                print('That is not correct')
                for index, item in enumerate(randomNumberList):
                    index += 1
                    print(f"{index}. {item}")
                continueKey = input('input any key to continue\n= ')
                break
        except:
            print('Input Error')
            time.sleep(2)
            break

while True:
    playOrSettings = input('''
    Welcome to the Number Counting Game! 
    'p' to play
    's' for settings
    'q' quit
    = ''')
    match playOrSettings:
        case 's':
            while True:
                os.system('clear')
                print(f"Low Value = {low}\nHigh Value = {high}\nTime = {timer}")
                settings = input(f"Enter a number to assign it to an option, or input 'q' to exit settings\n= ")
                os.system('clear')
                try:
                    settingsNumber = int(settings)
                except:
                    match settings:
                        case 'q':
                            break
                        case _:
                            print('Input Error')
                            time.sleep(2)
                            os.system('clear')
                            break
                print(f"Low Value = {low}\nHigh Value = {high}\nTime = {timer}")
                chooseSetting = input("Input 'high', 'low', or 'time' to change the respective value\n= ")
                match chooseSetting:
                    case 'high':
                        high = settingsNumber
                    case 'low':
                        low = settingsNumber
                    case 'time':
                        timer = settingsNumber
                    case _:
                        print('Input Error')
                        time.sleep(2)
                        os.system('clear')
        case 'p':
            game()
            randomNumber = random.randint(low, high)
            randomNumberList = [random.randint(1, 3) for _ in range(randomNumber)]
            os.system('clear')
        case 'q':
            print('Have a great day!')
            time.sleep(2)
            os.system('clear')
            break
        case _:
            print('Input Error')
            time.sleep(2)
            os.system('clear')