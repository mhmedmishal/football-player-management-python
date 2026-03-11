players = []

def add_player():
    name = input("Enter player name: ")
    position = input("Enter position: ")
    goals = input("Enter goals scored: ")

    player = {
        "name": name,
        "position": position,
        "goals": goals
    }

    players.append(player)
    print("Player added successfully!\n")


def view_players():
    if not players:
        print("No players found.\n")
        return

    for i, player in enumerate(players, 1):
        print(f"{i}. {player['name']} - {player['position']} - Goals: {player['goals']}")
    print()


def search_player():
    name = input("Enter player name to search: ")

    for player in players:
        if player["name"].lower() == name.lower():
            print(f"Found: {player['name']} - {player['position']} - Goals: {player['goals']}\n")
            return

    print("Player not found.\n")


def delete_player():
    name = input("Enter player name to delete: ")

    for player in players:
        if player["name"].lower() == name.lower():
            players.remove(player)
            print("Player deleted.\n")
            return

    print("Player not found.\n")


while True:
    print("Football Player Management System")
    print("1. Add Player")
    print("2. View Players")
    print("3. Search Player")
    print("4. Delete Player")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_player()
    elif choice == "2":
        view_players()
    elif choice == "3":
        search_player()
    elif choice == "4":
        delete_player()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice\n")
