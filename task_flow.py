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