
def throw():
    import random
    return random.randint(1, 12)

question = input("Would you like to play a game of dice y/n? ")
print(question.lower())
if question == "n":
    print("Maybe some other time!")
    
else:
    print("Roll..... ")
    roll = throw()
    print(f"You rolled: ",{roll})
    if roll == 2 or roll == 3 or roll == 12:
        print("Sorry you loose")
    if roll == 7 or roll == 11:
        print("You win!!")
    else:
        print("Roll again!")

#copy of program
# def throw():
#     import random
#     return random.randint(1, 12)

# question = input("Would you like to play a game of dice y/n? ")
# print(question.lower())
# if question == "y":
#     print("Roll..... ")
# roll = throw()
# if roll == 2 or roll == 3 or roll == 12:
#     print("Sorry you loose")
# if roll == 7 or roll == 11:
#     print("You win!!")
# else:
    # print("Roll again!")