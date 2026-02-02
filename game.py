import random
number=[1,2,3,4,5,6,7,8,9,10]
secret_number=random.choice(number)
print("Welcome to the game")
print("Enter a random number between 1 to 10")
print("you have 3 chances")
for chance in range(1,4):
    guess=int(input("Enter your guess:"))
    if guess==secret_number:
        print("GOOD JOB! You have won the game")
        break
    elif guess > secret_number:
        print("Too high :( try again")
        continue
    else:
        print("Too low:( try again")
        continue
else:
    print("SORRY! You have lost the game")
    print("The secret number is:",secret_number)
    