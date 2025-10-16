import random


# Each room is a dictionary containing directions, items, and enemies
rooms = {
    "Beach": {"east": "Forest", "item": "Map", "enemy": None},
    "Forest": {"west": "Beach", "north": "Cave", "item": None, "enemy": "Snake"},
    "Cave": {"south": "Forest", "item": "Treasure", "enemy": "Bat"}
}

# Player state stored in a dictionary
player = {
    "location": "Beach",
    "inventory": [],
    "health": 100,
    "score": 0
}

# --- The functions ---

def show_status():
    """Display player's current status and surroundings."""
    loc = player["location"]
    print(f"\n📍 You are at the {loc}.")
    print(f"❤️ Health: {player['health']} | 💰 Score: {player['score']}")
    print("🎒 Inventory:", player["inventory"])
    if rooms[loc]["item"]:
        print(f"You see a {rooms[loc]['item']} here.")
    if rooms[loc]["enemy"]:
        print(f"A wild {rooms[loc]['enemy']} appears!")

def move(direction):
    """Handle player movement between rooms."""
    loc = player["location"]
    if direction in rooms[loc]:
        player["location"] = rooms[loc][direction]
        print(f"You move {direction} to the {player['location']}.")
    else:
        print("🚫 You can't go that way!")

def pick_item():
    """Allow player to pick up an item from the current location."""
    loc = player["location"]
    item = rooms[loc]["item"]
    if item:
        player["inventory"].append(item)
        player["score"] += 10
        print(f"🪶 You picked up the {item}!")
        rooms[loc]["item"] = None
    else:
        print("There's nothing to pick up here.")

def fight_enemy():
    """Simulate a fight with an enemy if one is present."""
    loc = player["location"]
    enemy = rooms[loc]["enemy"]
    if enemy:
        print(f"⚔️ A {enemy} attacks!")
        outcome = random.choice(["win", "lose"])
        if outcome == "win":
            print(f"You defeated the {enemy}!")
            player["score"] += 20
            rooms[loc]["enemy"] = None
        else:
            print(f"The {enemy} bit you! -30 health.")
            player["health"] -= 30
    else:
        print("There are no enemies here.")

# --- main game loop ---

print("🏝️ Welcome to the Advanced Treasure Hunt!")
print("Find the treasure, collect items, and survive enemies!\n")

while True:
    show_status()
    loc = player["location"]

    # --- End conditions ---
    if player["health"] <= 0:
        print("💀 You have no health left. Game over!")
        break
    if rooms[loc]["item"] == "Treasure":
        print(" You found the Treasure and won the game!")
        player["score"] += 50
        break

    # --- Player command ---
    command = input("\nWhat will you do? (move [dir]/pick/fight/quit): ").lower().strip()

    if command.startswith("move"):
        parts = command.split()
        if len(parts) == 2:
            move(parts[1])
        else:
            print("Specify a direction (north, south, east, west).")
    elif command == "pick":
        pick_item()
    elif command == "fight":
        fight_enemy()
    elif command == "quit":
        print("You left the adventure. Goodbye!")
        break
    else:
        print("Unknown command. Try again.")

# --- Game Summary ---
print("\n Game Summary:")
print("Final Score:", player["score"])
print("Inventory:", player["inventory"])
print("Health:", player["health"])
print("Location:", player["location"])
print("Thanks for playing the Treasure Hunt Adventure!")
