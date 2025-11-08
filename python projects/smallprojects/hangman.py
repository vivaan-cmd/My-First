import random 
from hangmanwords import words 
import string
# get the computer to choose a word from the list that is valid i.e. without any spaces or dashes
# iterate through the list until def find_valid function returns false 
# make a structure with slashes in the viewatory screen 
# follow the tutorial properly 

def find_valid(words):
    word=random.choice(words)# chooses a word 
    while " " in word or '-' in word :
        word=random.choice(words)
    
    return(word.upper())

def hangman():
    
    word=find_valid(words)
    word_letters=set(word)
    alphabets=set(string.ascii_uppercase)
    used_letters=set()
    while len(word_letters)>0:
       


        user_letter=input("enter a letter").upper()
        if user_letter in alphabets and user_letter not in used_letters:
            used_letters.add(user_letter) 
            if user_letter in word_letters:
                word_letters.remove(user_letter)
        
        elif user_letter in used_letters:
            print("you have just enterd this letter please start again")
        
        else:
            print("enter a valid input, try again")
        print("you have used the letters", ' '.join(used_letters))
        word_list=[letter if letter in used_letters else '-' for letter in word]
        print("Current word:", ' '.join(word_list))
    
    if ' '.join(word_list) == word:
        print(f"you have guessed the word it was {word}")



hangman()
        




    





    

