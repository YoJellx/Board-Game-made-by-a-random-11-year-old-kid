import time, random

health = 100
money = 25
position = 0
win_tile = 40   

if health <= 0:
    print("YOU DIED")
    
print("You wake up and find yourself in an ancient temple. (YOUR POSITION IS 0)") 

while position < win_tile:
    dice_roll = random.randint(1, 6)
    print("YOU ROLLED", dice_roll)

    position += dice_roll
    print("YOUR POSITION IS", position)

    if position == 1:
        print("You hop on a weird looking tile. Suddenly, you drop down into a chamber. You try to find a way out, and you see a window. You climb out and find yourself on (TILE 6)")
        position = 6
        health = health - 25
        print("Your health is", health)

    elif position == 6:
        print("You hop on a weird looking tile. Suddenly, you drop down into a chamber. You try to find a way out, and you see a window. You climb out and find yourself on (Tile 1)")
        position = 1
        health = health - 25
        print("Your health is", health)
    
    elif position >= 7 and position <= 11:
        print("You find a door. You see daylight. You happily run up the stairs and find yourself in... The desert?")
        print("Your health is", health)
    
    elif position == 10:
        print("A snake suddenly slithers up the rock and bites you.")
        health = health - 50
        print("Your health is", health)

    elif position == 13:
        print("A scorpion suddenly crawls out of the rock and stings you.")
        health = health - 75
        print("Your health is", health)

    elif position == 15:
        print("You suddenly fall through the cloud and land on Tile 12.")
        health = health - 75
        print("Your health is", health)
        position = 12

    elif position >= 17 and position <= 19:
        print("Hii!! Im Cutie Cloud. It's my birthday today! Can i have a gift?")
        print("1. Sure!")
        print("2. Bye!")

        userInput = input()

        if(userInput == "1"):
            print("You hand Cutie Cloud your spare Action Figure.")
            print("Thanks mister! Have a nice day!")
            print("You feel proud that you gave her a gift. You heal 25 hp.")
            health = health + 25
            print("Your health is", health)

        if(userInput == "2"):
            print("...")

    elif position == 20:
        print("Hey dude. Wanna buy my new item, the nice cream? It's only 5 coins!")
        print("1. Sure!")
        print("2. Bye!")

        userInput = input()
        
        if(userInput == "1"):
            if (money-5>=0):
                print("(You bought his nice cream. It tastes weird. You healed 5 hp)")
                money = money - 5
                health = health + 5
                print("Your health is", health)
                print("You have ", money,"left.")
            else:
                print("Dude, you aint got enough money.")

    elif position >= 21 and position <= 23:
        print("Grrr... IM SO ANGRY!!!!!!!!!! WHY DOES EVERYONE THINK IM SELFISH????????TO PROVE IM NOT SELFISH, HERE IS 10 COINS!!!!")
        print("Angry cloud hands you 10 coins.")
        print("ENJOY MISTER!! HMPH GRAHHHHH!!!!!!!")
        money = money + 10
        print("You have ", money,"coins.")


    elif position == 23:
        print("Go to post office?")
        print("1. Yes")
        print("2. No")

        userInput = input()

        if(userInput == "1"):
            print("You head over to the post office. There is a sign that says: CLOSED")

        if(userInput == "2"):
            print("You continue on your journey.")

    elif position >= 24 and position <= 26:
        print("Welcome to the cloud island shops! We sell the best items for a cheap price.")
        print("What would you like to buy?")
        print("1. Nice Cream")
        print("2. Cloud skaters")

        userInput = input()

        if(userInput == "1"):
            if (money-5>=0):
                print("(You bought the nice cream. You healed 50 hp)")
                money = money - 5
                health = health + 50
                print("Your health is", health)
                print("You have ", money,"left.")
            else:
                print("Unaffordable")

        if(userInput == "2"):
            if (money-15>=0):
                print("(You bought the cloud skaters. You can choose to move 1 - 5 spaces ahead.)")
                print("Please select how many spaces you want to skip (1 - 5)")

                userInput = input()

                if(userInput == "1"):
                    print("You skipped 1 space.")
                    position = position + 1
                    print("Your position is", position)
                    
                if(userInput == "2"):
                    print("You skipped 2 spaces.")
                    position = position + 2
                    print("Your position is", position)

                if(userInput == "3"):
                    print("You skipped 3 spaces.")
                    position = position + 3
                    print("Your position is", position)

                if(userInput == "4"):
                    print("You skipped 4 spaces.")
                    position = position + 4
                    print("Your position is", position)

                if(userInput == "5"):
                    print("You skipped 5 spaces.")
                    position = position + 5
                    print("Your position is", position)

                money = money - 15
                health = health + 25
                print("Your health is", health)
                print("You have ", money,"left.")
            else:
                print("Unaffordable")

    elif position == 26:
        print("Hey dude. Did that guy that was selling nice cream give you one that tasted weird?")
        print("1. Yes")
        print("2. No")
    
        userInput = input()

        if(userInput == "1"):
            print("Alright. Here is your money back. He's my little brother, and he's always trying to scam people.")
            money = money + 5
            print("You have ", money,"coins.")

        if(userInput == "2"):
            print("Oh alright. Have a nice day.")







    gearShop = input("Press Enter to Continue and Press F/f to enter Gear Shop")

    if gearShop.lower() == 'f':
        print("Welcome to the Gear Shop!")
        print("What would you like to buy?")
        print("1. Fried Chicken $5")
        print("2. Bloxy Cola $10")
        print("You have ", money,"left.")

        userInput = input()

        if(userInput == "1"):
            if (money-5>=0):
                print("(You bought a fried chicken and healed 25 hp.)")
                health = health + 25
                money = money - 5
            else:
                print("Unaffordable")

        if(userInput == "2"):
            if (money-10>=0):
                position = position + 5
                print("(You bought a Bloxy Cola and moved to tile", position)
                money = money - 10
            else:
                print("Unaffordable")

        print("You have ", money,"left.")

    elif position >= 30 and position <= 36:
        print("You see the Lower Cloud Islands. You don't know how to get over there because there is no cloud you can step on.")
        print("You try to jump for the nearest cloud.")
        print("Everything goes dark.")
        print("wake.. wake.. wake.. ")
        
        print("WAKE UP!!!")
        print("You suddenly jolt out of bed. You see your mother looming over you.")
        
        print("YOU OVERSLEPT!! YOUR ARE GOING TO BE LATE FOR CODING CLASS!!!")
        print("what you experieced wasnt a dream. It felt...")
        print("REAL")
        

     

print("ADVENTURE")
print("Credits:")
print(" ")

print("Undertale")

print(" ")


print("Game dev YoJellx")

print(" ")


print("Game dev Mom")

print(" ")


print("It was real...")








