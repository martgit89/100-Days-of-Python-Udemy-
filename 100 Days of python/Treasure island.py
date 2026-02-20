
print("Welcome to Treasure Island")
print("Your task is to hunt down the treasure")
choice1 = input('You are at a crossroad, where do you want to go? '
                'Type "left" or "right".\n').lower()

if choice1 == "left":
    choice2 = input('You have made it to a lake. ' 
                    'There is an island in the middle of the lake. '
                    'Type "wait" for a boat. '
                    'Or type "swim" to swim across.\n').lower()
    if choice2 == "wait":
        choice3 = input("You arrive at the island unharmed. "
                        "There is a house with 3 doors. One red, "
                        "one yellow and one blue. "
                        "Which colour do you choose\n?").lower()
        if choice3 =="red":
            print("You have walked into a black hole. Game over!!")
        elif choice3 =="yellow":
            print("You have found the treasure!")
        elif choice3 == "blue":
            print("You have been attacked by a swarm of bees, Game over!")
        else:
            print("You have chosen a door that does not exist. Game over")
    else:
        print("You have been eaten by a crocodile. Game over!")          
else:
    print("You have fallen into a firey pit... Game over!!!!")