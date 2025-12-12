import players

def menu():
    while True:
        print("\n" + "="*30)
        print("    Fodboldsystem Menu")
        print("="*30)
        print("1: Vis alle spillere (list)")
        print("2: Vis spillere med nummer (tuple)")
        print("3: Søg efter spiller (tuple)")
        print("4: Vis unikke spillernumre (set)")
        print("5: Tilføj numre til set")
        print("6: Vis deck (mål og assists)")
        print("7: Vis rail (mål pr. kamp)")
        print("8: Tilføj spiller")
        print("9: Vis spillere med position (dict)")
        print("10: Filtrer spillere efter position (dict)")
        print("11: Slet spiller")
        print("12: Rediger spillernavn")
        print("0: Afslut")
        print("="*30)

        choice = input("Vælg en mulighed: ").strip()

        if choice == "1":
            sort_by = input("Sorter efter [alphabet/goals/assists]: ").strip().lower() or None
            players.show_players(sorted_by=sort_by)

        elif choice == "2":
            players.show_player_tuples()

        elif choice == "3":
            query = input("Indtast spillerens nummer eller navn: ").strip()
            players.search_player_tuples(query)

        elif choice == "4":
            players.show_player_numbers()

        elif choice == "5":
            nums = input("Indtast numre adskilt med komma: ").strip()
            nums_list = [int(x) for x in nums.split(",") if x.strip().isdigit()]
            players.add_numbers_to_set(*nums_list)

        elif choice == "6":
            sort_by = input("Sorter efter (goals/assists): ").strip().lower() or None
            players.show_deck(sorted_by=sort_by)

        elif choice == "7":
            players.show_rail()

        elif choice == "8":
            name = input("Spillerens navn: ").strip()
            number = int(input("Spillerens nummer: "))
            position = input("Spillerens position: ").strip()
            players.add_player(name, number, position)

        elif choice == "9":
            players.show_players_dict()

        elif choice == "10":
            position = input("Indtast position (f.eks. RW/ST/CM): ").strip()
            players.filter_players_by_position(position)

        elif choice == "11":
            name = input("Indtast navnet på spilleren der skal slettes: ").strip()
            players.delete_player(name)

        elif choice == "12":
            old_name = input("Indtast spillerens nuværende navn: ").strip()
            new_name = input("Indtast spillerens nye navn: ").strip()
            players.edit_player_name(old_name, new_name)

        elif choice == "0":
            print("Farvel!")
            break

        else:
            print("Ugyldigt valg, prøv igen.")


if __name__ == "__main__":
    menu()
