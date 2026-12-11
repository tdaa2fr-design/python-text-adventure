import random
import time

# Player character
player = {
    "name": "",
    "health": 100,
    "max_health": 100,
    "attack": 20,
    "gold": 0,
    "potions": 3,
    "level": 1,
    "xp": 0
}

# Game introduction
def slow_print(text):
    print(text)
    time.sleep(0.7)

def introduction():
    print("=" * 40)
    print("       THE LOST KINGDOM")
    print("=" * 40)

    player["name"] = input("Enter your hero's name: ")

    slow_print(f"\nWelcome, {player['name']}!")
    slow_print("Your kingdom has fallen under a dark curse.")
    slow_print("Monsters roam the lands, and a powerful dragon")
    slow_print("rules from the shadows of the Dark Castle.")
    slow_print("Your mission is to defeat the dragon!")
    print()

# Display player stats
def show_stats():
    print("\n--- CHARACTER STATS ---")
    print("Name:", player["name"])
    print("Level:", player["level"])
    print("Health:", player["health"], "/", player["max_health"])
    print("Attack:", player["attack"])
    print("Gold:", player["gold"])
    print("Potions:", player["potions"])
    print("XP:", player["xp"])
    print("-----------------------")

# Leveling system
def level_up():
    if player["xp"] >= player["level"] * 50:
        player["xp"] = 0
        player["level"] += 1
        player["max_health"] += 20
        player["health"] = player["max_health"]
        player["attack"] += 5

        slow_print("\n*** LEVEL UP! ***")
        slow_print(f"You are now level {player['level']}!")
        slow_print("Your health and attack have increased!")

# Combat system
def battle(monster_name, monster_health, monster_attack):

    slow_print(f"\nA wild {monster_name} appears!")

    while monster_health > 0 and player["health"] > 0:

        print(f"\nYour Health: {player['health']}")
        print(f"{monster_name} Health: {monster_health}")

        print("\n1. Attack")
        print("2. Use Health Potion")
        print("3. Run Away")

        choice = input("Choose your action: ")

        if choice == "1":

            damage = random.randint(
                player["attack"] - 5,
                player["attack"] + 5
            )

            monster_health -= damage
            print(f"\nYou deal {damage} damage!")

            if monster_health <= 0:
                break

        elif choice == "2":

            if player["potions"] > 0:
                healing = 30
                player["health"] = min(
                    player["health"] + healing,
                    player["max_health"]
                )

                player["potions"] -= 1
                print("You restored 30 health!")
            else:
                print("You have no potions left!")
                continue

        elif choice == "3":

            if monster_name == "Dragon":
                print("You cannot escape the final boss!")
                continue

            print("You escaped from battle!")
            return False

        else:
            print("Invalid choice!")
            continue

        # Monster attacks
        if monster_health > 0:
            damage = random.randint(
                monster_attack - 3,
                monster_attack + 3
            )

            player["health"] -= damage
            print(f"The {monster_name} attacks for {damage} damage!")

    if player["health"] <= 0:
        slow_print("\nYou have been defeated...")
        return False

    slow_print(f"\nYou defeated the {monster_name}!")
    reward = random.randint(10, 30)
    player["gold"] += reward
    player["xp"] += 25

    print(f"You earned {reward} gold and 25 XP!")

    level_up()
    return True

# Random exploration
def explore():

    print("\nWhere would you like to go?")
    print("1. Dark Forest")
    print("2. Forgotten Cave")
    print("3. Abandoned Village")
    print("4. Dark Castle")
    print("5. View Character Stats")
    print("6. Quit Game")

    choice = input("\nChoose your destination: ")

    if choice == "1":

        slow_print("\nYou enter the Dark Forest...")

        encounter = random.choice(["Goblin", "Wolf", "Nothing"])

        if encounter == "Goblin":
            battle("Goblin", 40, 10)

        elif encounter == "Wolf":
            battle("Wolf", 30, 12)

        else:
            slow_print("The forest is quiet. You find 10 gold!")
            player["gold"] += 10

    elif choice == "2":

        slow_print("\nYou enter the Forgotten Cave...")

        encounter = random.choice(["Skeleton", "Troll"])

        if encounter == "Skeleton":
            battle("Skeleton", 50, 15)

        else:
            battle("Troll", 80, 20)

    elif choice == "3":

        slow_print("\nYou discover an abandoned village.")
        print("1. Search for treasure")
        print("2. Rest")
        village_choice = input("Choose: ")

        if village_choice == "1":
            reward = random.randint(10, 50)
            player["gold"] += reward
            print(f"You found {reward} gold!")

        elif village_choice == "2":
            player["health"] = player["max_health"]
            print("You rested and restored your health!")

    elif choice == "4":

        slow_print("\nYou approach the Dark Castle...")
        slow_print("The final dragon awaits!")

        if player["level"] < 2:
            print("You should reach level 2 before entering!")
        else:
            if battle("Dragon", 150, 25):
                return "WIN"

    elif choice == "5":
        show_stats()

    elif choice == "6":
        return "QUIT"

    else:
        print("Invalid choice!")

    return None

# Main game loop
def main():

    introduction()

    while player["health"] > 0:

        result = explore()

        if result == "WIN":
            print("\n" + "=" * 40)
            print("       CONGRATULATIONS!")
            print("       YOU SAVED THE KINGDOM!")
            print("=" * 40)
            break

        elif result == "QUIT":
            print("\nThanks for playing!")
            break

    if player["health"] <= 0:
        print("\nGAME OVER!")
        print("Your adventure has ended.")

# Start the game
if __name__ == "__main__":
    main()
