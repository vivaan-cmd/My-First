import random 
def play():
    var=0
    var2=0
    while var2<5 and var<5:
        user=input("enter rock, paper, scissors").lower()
        computer=random.choice(['rock','paper','scissors'])
        if user==computer:
            print("tie")
        elif winner(user,computer)==True:
            var+=1
            print(f"you win the computer chose {computer}")
        else:
            var2+=1
            print(f"you lost the computer chose {computer}")
        
        print(f"your score is {var} and the computers score is {var2}")
        
    
    if var>var2:
        return("you won")
    else:
        return("you lose")


def winner(user,computer):
    if (user=="rock" and computer=="scissors") or (user=="paper" and computer=="rock") or (user=="scissors" and computer=="paper"):
        return True
 
print(play())