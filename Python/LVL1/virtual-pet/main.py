from ast import While
import threading


#Variables
Action = ["Feed", "Play", "Sleep", "Clean", "Cuddle", "Give Medicine","Exit","See stats"]
Mood = ["Happy", "Sad", "Hungry", "Sleepy", "Playful", "Sick", "Bored", "Angry", "Dirty"]
Moodstats = 100
Love = 0 
Hunger = 50
Sleepiness = 50
Dirtiness = 0

def hungry():
    print (f"{Pet_Name} is hungry")
    
timer = threading.Timer (3.0, hungry)


Player_Name = input(" ✎ Before we start, please, what's your name: ")

print()
print("╔════════════════════════════════════•●•══════════════════════════════════╗")
print(f"     Welcome {Player_Name}! Let's start your virtual pet adventure!")
input("                     Press Enter to continue...")
print("╚════════════════════════════════════•●•══════════════════════════════════╝")
print()

Pet_Race = ["Dog", "Cat"]
Pet_Race = input(" ✎ What race of pet would you like to have? (Dog or Cat): ")

if Pet_Race not in ["Dog", "Cat"]:
    print()
    print("╔════════════════════════════════════•●•══════════════════════════════════╗")
    print( "                            ✖ Invalid choice ✖ " )
    print("                         Please choose a valid pet race...")
    print("╚════════════════════════════════════•●•══════════════════════════════════╝")
    Pet_Race = input(" ✎ What race of pet would you like to have? (Dog or Cat): ")
    print()

print()
print("╔════════════════════════════════════•●•══════════════════════════════════╗")
print(f"           Great! You've chosen a {Pet_Race}. Let's get started!")
print("╚════════════════════════════════════•●•══════════════════════════════════╝")
print()

if Pet_Race == "Cat":
    print ("╭═══════════════════════• ೋ•✧๑♡๑✧•ೋ •═════════════════════════╮")
    print()
    print (f"                   ♡✧ Welcome Home little {Pet_Race}! ✧♡ ⠀⠀⠀")
    print()
    print("                     ⠀⠀⠀⠀⢠⡶⠚⢷⣤⡀⠀⠀⠀⠀⠀⣲⡶⠛⠻⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀")
    print("⠀⠀⠀                      ⢠⡿⠁⠀⠀⠙⣷⣄⠀⢀⣴⡟⠁⠀⠀⢷⢹⡆⠀⠀⠀")
    print("⠀⠀                       ⠀⣾⠃⠀⠠⠶⠚⠛⠛⠛⠛⠋⠀⠀⣀⡀⢸⠈⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀")
    print("                         ⠀⢸⣏⡔⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠚⠉⠉⣿⠀⢹⠀⠀⠀⠀⠀⠀⠀⠀⠀")
    print("                        ⠀⠀⢾⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀")
    print("                        ⠀⢠⣿⢠⣶⡆⠀⠀⠀⠀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀")
    print("                        ⢒⡾⠁⠘⠟⠁⠀⠀⠀⠀⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀")
    print("                        ⠉⣧⠀⠀⠀⠀⠃⠀⠀⠀⠈⠉⠠⣍⠀⠀⠀⠀⠀⠀⣸⡇⢀⣤⠶⠛⠛⠻⢦⣄")
    print("⠀                        ⠸⣧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⡟⣴⠟⠁⠀⠀⠀⠀⠀⢻")
    print("⠀⠀                       ⠀⠛⣷⡦⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣤⡴⠞⠋⢠⡟⠀⠀⠀⠀⠀⠀⢀⡾")
    print("⠀⠀⠀                        ⢰⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠳⣤⡀⢸⠃⠀⠀⠀⠀⢠⡶⠟⠁")
    print("⠀⠀                       ⠀⣸⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢷⣹⡄⠀⠀⠀⠀⣼⠀⠀⠀")
    print("⠀⠀                       ⠀⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢿⣇⠀⠀⠀⠀⢹⡄⠀⠀")
    print("⠀⠀⠀                      ⢸⡀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⡄⠀⠀⠀⠈⣧⠀⠀")
    print("⠀⠀                      ⠀⢸⡇⠘⡇⠀⠀⠀⠀⠀⠀⠀⣀⠀⠀⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⢹⡇⠀")
    print("⠀⠀⠀                      ⢸⡇⠀⠙⠀⠀⠀⠀⠀⢠⠞⠁⠀⠀⠀⠀⠀⠀⠀⣿⠇⠀⠀⠀⢸⡇⠀")
    print("⠀⠀⠀                      ⢸⡇⠀⢸⡆⠀⠀⠀⠀⣟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠛⠀⠀⠀⠀⣸⠇⠀")
    print("⠀                      ⠀⠀⢸⣿⠀⠀⡇⠀⠀⠀⠀⣿⡀⠀⠀⠀⠀⠀⠀⠀⢀⡇⠀⠀⢀⣴⡟⠁⠀")
    print("⠀                    ⠀⠀⠘⠿⠶⢶⢧⣦⣦⡴⢾⣥⣽⣤⣤⣤⣤⣤⣤⡴⣯⡤⠴⠶⠛⠋⠀⠀")
    print()
    print ("╰═══════════════════════• ೋ•✧๑♡๑✧•ೋ •══════════════════════════╯")

if Pet_Race == "Dog":
    print ("╭═══════════════════════• ೋ•✧๑♡๑✧•ೋ •═════════════════════════╮")
    print()
    print (f"             ♡✧ Welcome Home little {Pet_Race}! ✧♡ ⠀⠀⠀")
    print()
    print("⠀⠀                 ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣄⢀⡀⠀⠀⠀⠀")
    print("                 ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⣿⣿⡿⠀⠀⠀⠀")
    print("⠀⠀               ⠀⠀⣀⣀⣤⠖⠛⠉⠉⠉⠉⠉⠙⠒⠦⣿⣏⣀⠀⠀⠀⠀")
    print("⠀⠀               ⣠⠞⠁⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢵⡄⠀⠀")
    print("⠀                ⢰⣯⠀⠀⢀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠀⠀⣿⠀⠀")
    print("               ⠀⠈⣇⢀⢠⠇⠀⣶⡶⠄⠀⠀⠀⢠⣶⡶⠀⠀⣸⣀⣼⠟⠀⠀")
    print("⠀⠀               ⠙⠛⠾⡆⠀⠙⠛⠃⠀⠀⠀⠀⠙⠋⠀⠀⣹⠟⠁⠀⠀⠀")
    print("               ⢀⡴⠚⠉⠛⢿⠀⠀⠀⠀⢿⣿⠆⠀⠀⠀⠀⢀⣿⠋⠉⠉⢳⡄")
    print("             ⢾⡀⡄⠀⣄⡼⠻⢧⠤⣤⠤⠤⣤⣠⣦⣾⠶⠞⢿⣤⡄⣠⣀⡷")
    print("               ⠈⠙⠛⠋⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠀")
    print()
    print ("╰═══════════════════════• ೋ•✧๑♡๑✧•ೋ •══════════════════════════╯")


print()
print("╔═══════════════════════════════════•●• ══════════════════════════════════╗")
print("               Wait... You didn't choose a Name ! Let's fix that.")
Pet_Name = input("         ✎ What would you like to name your pet? ")
print("╚════════════════════════════════════•●•══════════════════════════════════╝")
print()
print()
print("╔════════════════════════════════════•●•══════════════════════════════════╗")
print(f"           That's a nice Name, welcome {Pet_Name} ! ")
print("╚════════════════════════════════════•●•══════════════════════════════════╝")
print()   

print("╔══════════════════════════════════════════════════════•●•════════════════════════════════════════════════════╗")
print(f"You need to take care of {Pet_Name}! His love for you and his mood will change depending on how you treat him.")
print ("                       Let's Try. Give him a treat and see how he reacts!")
print("╚══════════════════════════════════════════════════════•●•════════════════════════════════════════════════════╝")


while Action != "Exit" :
    Action = input(" What do you want to do? : ")

    if Action not in [Action]:
        print()
        print("╔════════════════════════════════════•●•══════════════════════════════════╗")
        print( "                            ✖ Invalid choice ✖ " )
        print("                         Please choose a valid action...")
        print("╚════════════════════════════════════•●•══════════════════════════════════╝")

    if Action == "Feed" or Action=="feed" or Action=="treat" or Action=="Treat":
        print()
        print("╔════════════════════════════════════•●•══════════════════════════════════╗")
        print(f"                    {Pet_Name} is so happy! He loves you!")
        Love += 10
        Hunger -= 5
        Mood = "Happy"
        print(f"                    Love: {Love} | Hunger: {Hunger} | Mood: {Mood}")
        print("╚════════════════════════════════════•●•══════════════════════════════════╝")
        print()

    if Action == "Play" or Action == "play":
        print()
        print("╔════════════════════════════════════•●•══════════════════════════════════╗")
        print(f"                    {Pet_Name} is so happy! He loves you!")
        Love += 8
        Hunger -= 5
        Dirtiness -= 3
        Mood = "Happy"
        print(f"                    Love: {Love} | Hunger: {Hunger} | Mood: {Mood}")
        print("╚════════════════════════════════════•●•══════════════════════════════════╝")
        print()

    if Action == "Sleep" or Action == "sleep":
        print()
        print("╔════════════════════════════════════•●•══════════════════════════════════╗")
        print(f"                    {Pet_Name} is so happy! He loves you!")
        Love += 10
        Hunger -= 5
        Mood = "Happy"
        print(f"                    Love: {Love} | Hunger: {Hunger} | Mood: {Mood}")
        print("╚════════════════════════════════════•●•══════════════════════════════════╝")
        print()
    if Action == "Clean" or Action == "clean":
        print()
        print("╔════════════════════════════════════•●•══════════════════════════════════╗")
        print(f"                    {Pet_Name} is so happy! He loves you!")
        Love += 10
        Hunger -= 5
        Mood = "Happy"
        print(f"                    Love: {Love} | Hunger: {Hunger} | Mood: {Mood}")
        print("╚════════════════════════════════════•●•══════════════════════════════════╝")
        print()

    if Action == "Cuddle" or Action == "cuddle":
        print()
        print("╔════════════════════════════════════•●•══════════════════════════════════╗")
        print(f"                    {Pet_Name} is so happy! He loves you!")
        Love += 10
        Hunger -= 5
        Mood = "Happy"
        print(f"                    Love: {Love} | Hunger: {Hunger} | Mood: {Mood}")
        print("╚════════════════════════════════════•●•══════════════════════════════════╝")
        print()

    if Action == "Give Medicine" or Action == "give medicine":
        print()
        print("╔════════════════════════════════════•●•══════════════════════════════════╗")
        print(f"                    {Pet_Name} is so happy! He loves you!")
        Love += 10
        Hunger -= 5
        Mood = "Happy"
        print(f"                    Love: {Love} | Hunger: {Hunger} | Mood: {Mood}")
        print("╚════════════════════════════════════•●•══════════════════════════════════╝")
        print()

    if Action == "See stats" or "see stats":
        print (f" Mood: {Mood}  |  Love: {Love} | Hunger: {Hunger} | Dirtyness: {Dirtiness} | Sleepiness: {Sleepiness}  ")


else:
    print()
    print("╔════════════════════════════════════•●•══════════════════════════════════╗")
    print(f"           Thanks for playing! Goodbye {Player_Name} and {Pet_Name}!")
    print("╚════════════════════════════════════•●•══════════════════════════════════╝")
    print()
