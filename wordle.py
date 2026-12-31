from colorama import Fore, Back, Style
from random import choice

def word_list():
    with open("wordle-answers-alphabetical.txt") as answer_files:
        word_list=[]
        for lines in answer_files:
            lines=lines.strip() 
            word_list.append(lines)
    with open("wordle-allowed-guesses.txt") as guesses_file:
        guess_list=[]
        for lines in guesses_file:
            lines=lines.strip()
            guess_list.append(lines)
    return word_list, guess_list

def wordle_test(wordle_word: str, word: str):
    word_attempt=""
    wordle_word_dictionary={}
    for letter in wordle_word:
        if letter not in wordle_word_dictionary:
            wordle_word_dictionary[letter]=1
        else:
            wordle_word_dictionary[letter]+=1
    user_word_dictionary={}
    dictionary_index=0
    for letters in word:
        user_word_dictionary[dictionary_index]=""
        dictionary_index+=1
    index1=0
    for letters in word:
        if word[index1]==wordle_word[index1]:
            wordle_word_dictionary[letters]-=1
            user_word_dictionary[index1]+=Fore.WHITE+Back.GREEN+letters
        index1+=1
    index2=0
    for letters in word:
        if word[index2]!=wordle_word[index2] and letters in wordle_word and wordle_word_dictionary[letters]>0:
            wordle_word_dictionary[letters]-=1
            user_word_dictionary[index2]+=Fore.WHITE+Back.YELLOW+letters
        index2+=1
    index3=0
    for letters in word:
        if user_word_dictionary[index3]=="":
            user_word_dictionary[index3]=Fore.WHITE+Back.BLACK+letters
        index3+=1
    index4=0
    for letters in word:
        word_attempt+=user_word_dictionary[index4]
        word_attempt+=Style.RESET_ALL
        index4+=1
    return word_attempt

if __name__=="__main__":
    while True:
        user_word_list,user_guess_words=word_list()
        user_wordle_word=choice(user_word_list)
        total_word_list=user_word_list+user_guess_words
        no_of_tries=0
        tries_list=[]
        success=False
        while no_of_tries<6:
            print(f"{6-no_of_tries} tries remaining!")
            user_word=input("Enter a 5 letter word: ")
            if len(user_word)>5 or user_word not in total_word_list:
                print("Invalid word! Please try again!")
                continue
            word_status=wordle_test(user_wordle_word,user_word)
            tries_list.append(word_status)
            for items in tries_list:
                print(items)
            print()
            no_of_tries+=1
            if user_word==user_wordle_word:
                success=True
                break
        if success==True:
            print(f"Congrats! the word was {user_wordle_word}. You got it in {no_of_tries} tries!")
        else:
            print(f"The word was {user_wordle_word}. Better luck next time!")
        continue_status=input("Try again? enter y/n: ") 
        if continue_status=="n":
            print("Thank you!")
            break

            
