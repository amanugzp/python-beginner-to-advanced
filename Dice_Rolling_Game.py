import random

while True: # Loop
    choice = input('Roll the dice? (y/n) : ').lower() # Ask: Roll the dice?
    if choice == 'y':                                 # If user enter y
        dic1 = random.randint(1,6)                    # Genrate two random numbers
        dic2 = random.randint(1,6)
        print(f'({dic1} ,{dic2})')                    # print them

    elif choice == "n":                               # If user enter n
        print('Thank for Playing!')                   # print thank you message

        break
    else:
        print('Invalid choice')    


