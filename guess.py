import random
computer = random.randint(1,10)

user = 0

while user != computer:
    user = int(input("enter your guess.\n"))
    if user == computer:
        print("Correct guess!")
    else:
        print("Don't give up yet!")