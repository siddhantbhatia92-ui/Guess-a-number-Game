#It is a fun game to guess the number after getting a few hints from the computer. 
# So, the system will generate a number from 0 to 200 and ask the user to guess it after a clue. 
# Every time a user gives a wrong answer, another hint pops up to make it easier.
import random
check = True
random_num = random.randint(0, 200)
print(random_num)
while check:
    num_guess = int(input("Please guess the number between 0 to 200: "))
    if num_guess == random_num:
        print("You guess is correct!")
        check = False
    if random_num > 50:
        print("The random number is greather than 50")
    elif random_num < 50:
        print("The random number is less than 50")
    elif random_num > 100:
        print("The random number is greater than 100")
    elif random_num > 150:
        print("The random number is greater than 150")
    

