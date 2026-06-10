import random

print("WELCOME TO NUMBER GUESSING GAME +_+\n")
print("CHOOSE A NUMBER BETWEEN 1 AND 100 !_!")
guess = random.randint(1,100)
my_guess = ''
count = 0
while True:
    count +=1
    my_guess = int(input("TELL ME YOUR GUESS : \n"))
    if my_guess > guess:
        print("YOU GUESSED TOO HIGH +_+!")
    elif my_guess < guess :
        print("YOU GUESSED TOO LOW -_-!")
    else:
        print("YOU GUESSED IT RIGHT! ",guess)
        break

print("YOU GUESSED IT IN "+str(count)+" GUESSES, GOOD JOB *_*")
