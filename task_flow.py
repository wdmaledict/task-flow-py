# TASK FLOW (v1) - terminal version

# FEATURES (v1)
# - Show board (automatic, before every menu)
# - Create list
# - Create card
# - Move card to another list
# - Delete card
# - Update card (change title)
# - Quit

# LATER (future versions)
# - Update list
# - Delete list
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
  {"title": "To Do", "id":1},
  {"title": "In Progress", "id":2},
  {"title": "Done", "id":3},
]

cards = [
    {"id": 1, "title": "Finish the plan", "list_id":1 },
    {"id": 2, "title": "Create repo", "list_id":3 },
]

def show_board(lists, cards):
    for column in lists:
        print(column["title"])
        for card in cards:
            if card["list_id"] == column["id"]:
                print(f" - [{card['id']}] {card['title']}")

def show_menu():
    print()
    print("--Menu--")
    print("0", "Quit")

while True:
    print()
    show_board(lists, cards)
    show_menu()             
                
    choice = input("Choose an option: ").strip().lower()
    if choice in ("0", "quit"):
        print("Exiting program")
        break
    else:
        print("Invalid choice")    

  