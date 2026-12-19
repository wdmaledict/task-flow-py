# TASK FLOW (v2) - terminal version

# FEATURES (v1)
# - Show board (automatic, before every menu)
# - Create list
# - Create card
# - Move card to another list
# - Delete card
# - Update card (change title)
# - Quit

# FEATURES (v2)
# - Input protection for all number inputs (get_int)
# - Validation: empty title, nonexistent list id
# - Refactor: move duplicated max_id into one function
# - Move main loop into main()
# - Update list
# - Delete list (also deletes its cards, y/n confirmation)

# LATER (future versions)
# - Move card position within the same list

# DATA (v1)
# lists: list of dictionaries, each list has: id, title
# cards: list of dictionaries, each card has: id, title, list_id
# - list_id (in cards): links each card to its parent list
# - not needed in v1: board_id, user_id (one board, no users), created_at, position

# FLOW (v1)
# 1. Start program (once, before the loop) -> create default lists
#    (To Do, In Progress, Done) and an empty list of cards
# 2. Loop start -> show board (all lists with their matching cards) + print menu
# 3. User selects an action from the menu:
#    - if valid: ask for the required input (title, card id, target list id) -> run the action
#    - if invalid: print "Invalid choice" and skip to the next iteration
# 4. If the user selects "Quit" -> break the loop and exit;
#    otherwise go back to step 2

lists = [
    {"title": "To Do", "id": 1},
    {"title": "In Progress", "id": 2},
    {"title": "Done", "id": 3},
]

cards = [
    {"id": 1, "title": "Finish the plan", "list_id": 1},
    {"id": 2, "title": "Create repo", "list_id": 3},
]


def get_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid whole number.")


def get_non_empty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")


def get_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "n"):
            return answer
        print("Please enter 'y' or 'n'.")


def show_board(lists, cards):
    for column in lists:
        print(column["title"])
        for card in cards:
            if card["list_id"] == column["id"]:
                print(f" - [{card['id']}] {card['title']}")


def show_menu():
    print()
    print("--Menu--")
    print("1. Create card")
    print("2. Move card")
    print("3. Delete card")
    print("4. Update card")
    print("5. Create list")
    print("6. Update list")
    print("7. Delete list")
    print("0. Quit")


def select_card(cards, action):
    card_id = get_int(f"Enter card number to {action}: ")

    for card in cards:
        if card["id"] == card_id:
            return card

    return None


def select_list(lists, action):
    if not lists:
        print("No lists available.")
        return None

    while True:
        list_id = get_int(f"Enter list number to {action}: ")

        for column in lists:
            if column["id"] == list_id:
                return column

        print("List is not found")


def show_lists(lists):
    print("Available lists!")
    for column in lists:
        print(f"[{column['id']}] [{column['title']}]")


def show_cards(cards):
    print("Available cards!")
    for card in cards:
        print(f"[{card['id']}] [{card['title']}]")


# get_next_id
# INPUT:
#   - items (list of dictionaries, each containing an "id" key)
# PROCESSING:
#   - finds the highest existing "id" in items (0 if empty)
# OUTPUT:
#   - returns the next available integer ID (max_id + 1)
def get_next_id(items):
    max_id = 0
    for item in items:
        if item["id"] > max_id:
            max_id = item["id"]
    return max_id + 1


# create_card
# INPUT:
#   - card title (the user types the title/text for the new card)
#   - list_id (the available lists/columns with their IDs are shown first, and the user enters the target list ID)
# PROCESSING:
#   - generates a new unique card id
#   - creates a new card dictionary and appends it to the cards list
# OUTPUT:
#   - prints a confirmation message and displays the updated board
def create_card():
    if not lists:
        print("No lists available.")
        return

    title = get_non_empty_string("Please enter card title: ")

    show_lists(lists)

    target_list = select_list(lists, "assign")
    if target_list is None:
        return

    new_card = {
        "id": get_next_id(cards),
        "title": title,
        "list_id": target_list["id"],
    }
    cards.append(new_card)
    print("Card created!")


# move_card
# INPUT:
#   - card_id (the user selects which card to move by its ID/number shown on the board)
#   - target_list_id (the available lists with their IDs are shown, and the user selects the destination list ID)
# PROCESSING:
#   - searches through cards to find the dictionary matching card_id
#   - updates that card's "list_id" to target_list_id
# OUTPUT:
#   - prints a confirmation message or an error message if the card or list ID is not found
def move_card():
    show_cards(cards)

    card_to_move = select_card(cards, "move")
    if card_to_move is None:
        print("Card is not found")
        return

    show_lists(lists)

    target_list = select_list(lists, "move to")
    if target_list is None:
        return

    card_to_move["list_id"] = target_list["id"]
    print("Card moved")


# delete_card
# INPUT:
#   - available cards are shown first, then the user enters the card ID to delete
# PROCESSING:
#   - searches for the card matching the entered ID
#   - if the card is not found (None), prints an error message and exits early
#   - if found, removes the card dictionary from the cards list
# OUTPUT:
#   - prints "Card is not found" or "Card deleted"
def delete_card():
    show_cards(cards)

    card_to_delete = select_card(cards, "delete")

    if card_to_delete is None:
        print("Card is not found")
        return

    cards.remove(card_to_delete)
    print("Card deleted")


# update_card
# INPUT:
#   - available cards are shown first, then the user enters the card ID to update
#   - the user enters the new card title
# PROCESSING:
#   - searches for the card matching the entered ID
#   - if the card is not found (None), prints an error message and exits early
#   - if found, replaces the card's "title" with the new title
# OUTPUT:
#   - prints "Card is not found" or "Card updated"
def update_card():
    show_cards(cards)

    card_to_update = select_card(cards, "update")

    if card_to_update is None:
        print("Card is not found")
        return

    new_title = get_non_empty_string("Enter new card title: ")
    card_to_update["title"] = new_title
    print("Card updated")


# create_list
# INPUT:
#   - user enters the list title via input() (trimmed with .strip())
# PROCESSING:
#   - finds the highest existing list ID in lists
#   - creates a new list dictionary with "id" and "title"
#   - appends the new list dictionary to lists
# OUTPUT:
#   - prints "List created!" and updates lists in place with the new list
def create_list():
    title = get_non_empty_string("Please enter list title: ")

    new_list = {
        "id": get_next_id(lists),
        "title": title,
    }
    lists.append(new_list)
    print("List created!")


# update_list
# INPUT:
#   - available lists are shown first, then the user enters the list ID to update
#   - the user enters the new list title
# PROCESSING:
#   - searches for the list matching the entered ID via select_list
#   - if no list is available or not found (None), exits early
#   - if found, replaces the list's "title" with the new title
# OUTPUT:
#   - prints "List updated" or exits with message from select_list
def update_list():
    if not lists:
        print("No lists available.")
        return

    show_lists(lists)

    list_to_update = select_list(lists, "update")
    if list_to_update is None:
        return

    new_title = get_non_empty_string("Enter new list title: ")
    list_to_update["title"] = new_title
    print("List updated")


# delete_list
# INPUT:
#   - available lists are shown first, then the user selects the list ID to delete
#   - y/n confirmation from the user
# PROCESSING:
#   - checks if lists exist and selects target list via select_list
#   - asks for y/n confirmation; cancels if "n"
#   - collects cards where card["list_id"] == list_to_delete["id"] and removes them with cards.remove()
#   - removes the target list from lists
# OUTPUT:
#   - prints cancellation message or confirmation that the list and its cards were deleted
def delete_list():
    if not lists:
        print("No lists available.")
        return

    show_lists(lists)

    list_to_delete = select_list(lists, "delete")
    if list_to_delete is None:
        return

    confirm = get_yes_no(
        f"Delete '{list_to_delete['title']}' and all its cards? (y/n): "
    )
    if confirm == "n":
        print("Deletion cancelled.")
        return

    cards_to_delete = []
    for card in cards:
        if card["list_id"] == list_to_delete["id"]:
            cards_to_delete.append(card)

    for card in cards_to_delete:
        cards.remove(card)

    lists.remove(list_to_delete)
    print("List deleted.")


# main
# INPUT:
#   - menu choice entered by the user
# PROCESSING:
#   - runs the board display, menu, and action dispatch loop until quit
# OUTPUT:
#   - prints board, menus, action results, and exit message
def main():
    while True:
        print()
        show_board(lists, cards)
        show_menu()

        choice = input("Choose an option: ").strip().lower()
        if choice in ("0", "quit"):
            print("Exiting program...")
            break
        elif choice == "1":
            create_card()
        elif choice == "2":
            move_card()
        elif choice == "3":
            delete_card()
        elif choice == "4":
            update_card()
        elif choice == "5":
            create_list()
        elif choice == "6":
            update_list()
        elif choice == "7":
            delete_list()
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()