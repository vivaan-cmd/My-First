import random 

def guess(number):
    random_number=random.randint(1,number)
    while True:
        guess=int(input(f"enter a number between 1 and {number}"))
        if guess==random_number: 
            print("you guessed the number corretly")
            break 
        elif guess>random_number:
            print(f"{guess} is too high ")
        elif guess<random_number:
            print(f'{guess} is too low')

guess(int(input("enter the maximun range of the number")))


def computer_guess(number):
    high=number
    low=1
    while high<=low:
        print("enter valid range")
        high=int(input("enter a number"))
    while True:
        guess=random.randint(low,high)
        response=input(f"the computer guesses {guess} enter 'l' for too low, 'h' for too high and c if correct")
        if response=='l':
            low=guess+1
        elif response=='h':
            high=guess-1
        elif response=='c':
            print(f"your number was {guess} and the computer guessed it correctly")
            break
       

computer_guess(int(input("enter the maximin range")))





