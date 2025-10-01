import random

def main():
    while True:
        toPlay = input('Do you want to play? (y/n): ').lower()
        if toPlay == 'n':
            print('Thankyou.Exiting the game...')
            break
        elif toPlay =='y':
            while True:
                try:
                    playerGuess = int(input('Enter 1 for Dragon and 0 for Tiger, 2 if TIE: '))
                    Dragon = random.randint(1,13)
                    Tiger = random.randint(1,13)
                    if playerGuess == 1 or playerGuess == 2 or playerGuess == 0:
                        print(f'Dragon: {Dragon} vs Tiger: {Tiger}')
                        if playerGuess == 0 and Tiger > Dragon:
                            print('Congratulations You Win!')
                            break
                        elif playerGuess == 1 and Dragon > Tiger:
                            print('Congratulations You Win!')
                            break
                        elif playerGuess == 0 and Tiger < Dragon:
                            print('YOU LOSE!')
                            break
                        elif playerGuess == 1 and Dragon < Tiger:
                            print('YOU LOSE')
                            break
                        elif playerGuess == 2 and Dragon == Tiger:
                            print('ITS A TIE')
                            break
                        else:
                            print('You Lose')
                            break
                    else:
                        print('Enter 1, 0, or 2 ONLY!')
                except ValueError:
                    print('Invalid Input')
        else:
            print('Invalid Input!')



if __name__ == "__main__":
    main()