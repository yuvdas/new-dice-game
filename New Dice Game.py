#The "_1" or "_2" after the variables highlight if it is player 1 or 2.
import random

def authenticator():#Allows two players to enter their details, which are then authenticated to ensure that they area uthorised players.
    name_1 = input("Username\n>")
    password_1 = input("Password\n>")
    name_2 = input("Username\n>")
    password_2 = input("Password\n>")
    if password_1 == "password" and password_2 == "password":
        result = True
        print("Authenticated")
    else:
        result = False
        print("Not authenticated")
    return result, name_1, name_2

def dice_roller(name_1, name_2):#Allows each player to roll two 6-sided dice.

    total_1 = 0#total of player1 dice rolls
    loop = True#loop for player1
    while loop == True:
        input("{0} roll dice".format(name_1))
        first_dice_1 = random.randint(1, 6)#player1 first dice rolled
        print(first_dice_1)
        total_1 = total_1 + first_dice_1#first dice number added
        second_dice_1 = random.randint(1, 6)#player1 second dice rolled
        print(first_dice_1)
        total_1 = total_1 + second_dice_1#second dice number added
        if first_dice_1 == second_dice_1:#if rolled a double
            continue#repeats loop
        else:
            loop = False#ends player1 loop

    total_2 = 0#total of player 2 dice rolls
    loop = True#loop for player 2
    while loop == True: 
        input("{0} roll dice".format(name_2))
        first_dice_2 = random.randint(1, 6)#player2 first dice rolled
        print(first_dice_2)
        total_2 = total_2 + first_dice_2#first dice number added        
        second_dice_2 = random.randint(1, 6)#player2 second dice rolled
        print(first_dice_2)
        total_2 = total_2 + second_dice_1#second dice number added
        if first_dice_2 == second_dice_1:#if rolled a double
            continue#repeats loop
        else:
            loop = False#ends player2 loop

    return total_1, total_2

def calculator(total_1, total_2):#Calculates and outputs the points for each round and each player’s total score.

    score_1 = total_1#player1
    if total_1 % 2 == 0:#if total is even
        score_1 = score_1 + 10#adds points
    if total_1 % 2 == 1:#if player1 total is odd
        score_1 = score_1 - 5#takes points away
        if score_1 < 0:
            score_1 = 0#points cannot go below 0
    
    score_2 = total_2#player2
    if total_2 % 2 == 0:#if total is even
        score_2 = score_2 + 10#adds points
    if total_2 % 2 == 1:#if player2 total is odd
        score_2 = score_2 - 5#takes points away
        if score_2 < 0:
            score_2 = 0#points cannot go below 0

    return score_1, score_2

def bonus_dice_roller(name_1, name_2):#dice roller if 5 rounds end in tie
    print("Both players have the same score, a bonus round will be played to determine the winner\nGood Luck!")
    
    total_1 = 0#total of player1 dice rolls
    loop = True#loop for player1
    while loop == True:
        input("{0} roll dice".format(name_1))
        first_dice_1 = random.randint(1, 6)#player1 first dice rolled
        print(first_dice_2)
        total_1 = total_1 + first_dice_1#first dice number added

    total_2 = 0#total of player 2 dice rolls
    loop = True#loop for player 2
    while loop == True: 
        input("{0} roll dice".format(name_2))
        first_dice_2 = random.randint(1, 6)#player2 first dice rolled
        print(first_dice_2)
        total_2 = total_2 + first_dice_2#first dice number added        

    return total_1, total_2

def save(score, name):
    file = open('Dice Game Scores.txt', 'a')#opens file
    file.write(str(score))# writes winner's score
    file.write(" ")#writes space between score and name
    file.write(name)# writes name of winner
    file.write("\n")#new line (for next winner)
    file.close()#closes file

def top_5_players():
    file = open('Dice Game Scores.txt', 'r')#opens file
    data = file.readlines()#turns file data into variable
    file.close()
    x = 0#the amount of times the text is found
    for line in data:
        if "..... 0" in line:
            x = x + 1
    if x != 5:
        file = open('Dice Game Scores.txt', 'a')#opens file
        for count in range(5):#prints 5 timee
            file.write("..... 0\n")#adds empty text incase there are not scores
            file.close
    file = open('Dice Game Scores.txt', 'r')#opens file
    data = file.readlines()
    file.close()
    sorted(data)
    print("High Scores\n{0}{1}{2}{3}{4}".format(data[0], data[1], data[2], data[3], data[4]))
    
    
print("Dice Game")
print("The Rules\n``````````\nThe players roll two 6-sided dice each and get points depending on what they roll.\nThere are 5 rounds in a game. In each round, each player rolls the two dice.\n\
The points rolled on each player’s dice are added to their score.\n\
If the total is an even number, an additional 10 points are added to their score.\nIf the total is an odd number, 5 points are subtracted from their score.\n\
If they roll a double, they get to roll one extra die and get the number of points rolled added to their score.\n\
The person with the highest score at the end of the 5 rounds wins.\n\
If both players have the same score at the end of the 5 rounds, they each roll 1 die and whoever gets the highest score wins.")
active = True
while active == True:#while game is running
    authentication = authenticator()#authenticates players
    authenticated = authentication[0]
    while authenticated == True:
        rounds = 1
        score_1 = 0
        score_2 = 0
        for count in range(5):#5 rounds
            print("Round {0}".format(rounds))#outputs round
            dice_roll = dice_roller(authentication[1], authentication[2])#players dice roll
            calculate = calculator(dice_roll[0], dice_roll[1])#players scores
            score_1 = score_1 + calculate[0]#scores added
            score_2 = score_2 + calculate[1]#scores added
            rounds = rounds + 1
        while score_1 == score_2:#bonus round will continue until someone wins
            bonus_dice_roll = bonus_dice_roller(authentication[1], authentication[2])
            calculate = calculator(bonus_dice_roll[0], bonus_dice_roll[1])#players scores
            score_1 = calculate[0]#scored added
            score_2 = calculate[1]#scores added
        if score_1 > score_2:#if player1 won
            print("{0} won at {1} points!".format(authentication[1], score_1))
            save(score_1, authentication[1])
            authenticated = False
        if score_2 > score_1:#if player2 won
            print("{0} won at {1} points!".format(authentication[2], score_2))
            save(score_2, authentication[2])
            authenticated = False
        top_5_players()
        























































