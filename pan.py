current_state = "START"
print("--- WELCOME TO THE DUNGEON CRAWLER ---")
print("Type your commands to choose your path.\n")
while True:
    user_input = input("> ").lower().strip()
    if current_state == "START":
        print("You wake up in a dark room. There is a DOOR to your left and a dark TUNNEL to your right.")
        current_state = "CHOOSING_PATH"
        continue
    elif current_state == "CHOOSING_PATH":
        if "door" in user_input:
            print("\nYou open the door. A massive sleeping dragon fills the room! Do you sneak PASTS it, or RUN back?")
            current_state = "DRAGON_ROOM"
        elif "tunnel" in user_input:
            print("\nYou walk down the tunnel and find a chest full of gold! YOU WIN!")
            break
        else:
            print("I don't understand. Type 'door' or 'tunnel'.")
    elif current_state == "DRAGON_ROOM":
        if "past" in user_input or "sneak" in user_input:
            print("\nYou successfully sneak past! You find the exit and escape. YOU WIN!")
            break
        elif "run" in user_input:
            print("\nYou trip while running back. The dragon wakes up... GAME OVER.")
            break
        else:
            print("Hurry! Type 'past' or 'run'!")
