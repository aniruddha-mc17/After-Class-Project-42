import random
number = random.randint(1,1000)
while True:
    n = int(input("Guess a number from 1 to 1000: "))
    if n < number:
        print("The number is less than the actual number.")
    elif n>number:
        print("The number is greater than the actual number.")
    else:   
        print("The guessed number is correct!")
        break