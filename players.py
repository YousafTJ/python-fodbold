from player_class import FootballPlayer
import random

# -----------------------------
# DATAINITIALISERING
# -----------------------------
players = [
    FootballPlayer("Messi", 10, 12, 8),
    FootballPlayer("Haaland", 9, 15, 3),
    FootballPlayer("Salah", 11, 10, 7),
    FootballPlayer("De Bruyne", 17, 5, 12),
    FootballPlayer("Mbappe", 7, 13, 6),
    FootballPlayer("Kane", 20, 11, 5),
    FootballPlayer("Lewandowski", 19, 14, 4),
    FootballPlayer("Modric", 8, 3, 10)
]

player_numbers = {p.number for p in players}

player_positions = {
    "Messi": "RW",
    "Haaland": "ST",
    "Salah": "RW",
    "De Bruyne": "CM",
    "Mbappe": "ST",
    "Kane": "ST",
    "Lewandowski": "ST",
    "Modric": "CM"
}

# Til kampdata
for p in players:
    p.matches = [[random.randint(0,2), random.randint(1,90)] for _ in range(10)]

# -----------------------------
# FUNKTIONER
# -----------------------------

def show_players(sorted_by=None):
    print("\n=== Liste med spillere ===\n")
    to_show = players.copy()
    if sorted_by == "alphabet": to_show.sort(key=lambda p: p.name)
    elif sorted_by == "goals": to_show.sort(key=lambda p: p.goals, reverse=True)
    elif sorted_by == "assists": to_show.sort(key=lambda p: p.assists, reverse=True)

    for idx, p in enumerate(to_show, 1):
        print(f"{idx}. {p.name} (Goals={p.goals}, Assists={p.assists})")
    print(f"\nTotal spillere: {len(to_show)}\n")


def show_player_tuples():
    print("\n=== Spillere med nummer (tuple) ===\n")
    for p in players: 
        print((p.number, p.name))
    print(f"\nTotal spillere: {len(players)}\n")


def search_player_tuples(query):
    print(f"\n=== Søgning efter '{query}' ===\n")
    found = []
    for p in players:
        if str(p.number) == str(query) or query.lower() in p.name.lower():
            found.append(p)
            print((p.number, p.name))
    if not found: print("Ingen resultater fundet.")
    print(f"\nTotal fundet: {len(found)}\n")


def show_player_numbers():
    print("\n=== Unikke spillernumre (set) ===\n")
    for n in sorted(player_numbers): 
        print(n)
    print(f"\nTotal unikke numre: {len(player_numbers)}\n")


def add_numbers_to_set(*nums):
    for n in nums: 
        player_numbers.add(n)
    print(f"Tilføjede numre: {nums}\n")


def show_deck(sorted_by=None):
    print("\n=== Deck: mål og assists ===\n")
    deck_list = players.copy()
    if sorted_by == "goals": deck_list.sort(key=lambda p: p.goals, reverse=True)
    elif sorted_by == "assists": deck_list.sort(key=lambda p: p.assists, reverse=True)

    for p in deck_list: 
        print(f"{p.name}: Goals={p.goals}, Assists={p.assists}")
    print(f"\nTotal spillere: {len(deck_list)}\n")


def show_rail():
    print("\n=== Rail: mål pr. kamp ===\n")
    for p in players:
        print(f"{p.name}:")
        for i, m in enumerate(p.matches, 1): 
            print(f"  Kamp {i}: Goal {m[0]} at minute {m[1]}")
    print(f"\nTotal spillere: {len(players)}\n")


def add_player(name, number, position="Unknown"):
    for p in players:
        if p.name == name:
            print("Spilleren findes allerede")
            return
    new_player = FootballPlayer(name, number, 0, 0, [[0,0] for _ in range(10)])
    players.append(new_player)
    player_numbers.add(number)
    player_positions[name] = position
    print(f"Tilføjede spiller {name} med nummer {number} og position {position}\n")


def delete_player(name):
    for p in players:
        if p.name.lower() == name.lower():
            players.remove(p)
            player_numbers.discard(p.number)
            player_positions.pop(p.name, None)
            print(f"Spiller '{p.name}' slettet.\n")
            return
    print("Spiller ikke fundet.\n")


def edit_player_name(old_name, new_name):
    """Rediger spillerens navn i listen og dict"""
    for p in players:
        if p.name.lower() == old_name.lower():
            p.name = new_name
            if old_name in player_positions:
                player_positions[new_name] = player_positions.pop(old_name)
            print(f"Spillernavn ændret fra '{old_name}' til '{new_name}'\n")
            return
    print("Spiller ikke fundet.\n")


def show_players_dict():
    print("\n=== Spillere med position (dict) ===\n")
    for name, pos in player_positions.items(): 
        print(f"{name}: {pos}")
    print(f"\nTotal spillere: {len(player_positions)}\n")


def filter_players_by_position(position):
    print(f"\n=== Spillere med position {position} ===\n")
    filtered = {name: pos for name, pos in player_positions.items() if pos.upper() == position.upper()}
    for name, pos in filtered.items(): 
        print(f"{name}: {pos}")
    print(f"\nTotal: {len(filtered)}\n")
