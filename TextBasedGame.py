# Julia Dusenberry
# function to display players instructions
def show_instructions():
    print("Island Bunker Adventure Game \n\n" "You are playing as Amelia Earhart who has crash landed on an island in "
          "the middle of the Pacific Ocean.\n"
          "Upon searching for shelter you have discovered an underground bunker and become trapped inside with a "
          "giant coral covered Merman!\n")
    print("Collect 6 items to win the game, or be defeated by the Giant Merman!")
    print("Move commands: go South, go North, go East, go West")
    print("Add to Inventory: get 'item name'\n"
          "To quit game: quit\n")


# function that takes the direction from player and current room as arguments and updates player status
def get_new_state(direction_from_user, current_room, rooms_items):
    direction = direction_from_user.split()[1]
    if direction in rooms_items[current_room]:
        return rooms_items[current_room][direction]
    else:
        print('You can\'t go that way!')
        return current_room


# function to display status for current room, the inventory, if there is an item in the room and valid moves
def show_status(current_room, inventory, current_moves, rooms_items):
    print('You are in the', current_room)
    print('Inventory: ' + str(inventory))
    print('Moves: ' + str(current_moves))
    if 'item' in rooms_items[current_room]:
        room_item = rooms_items[current_room]['item']
        print('You see a ' + room_item)
    print('--------------------------------------------------------------------------------------------------')


# function for main game
def main():
    # dictionary of rooms and their items
    rooms_items = {
        'Main Room': {'South': 'Infirmary', 'North': 'Electrical Room', 'East': 'Dining Hall', 'West': 'Armory'},
        'Infirmary': {'North': 'Main Room', 'East': 'Storage Room', 'item': 'Jelly Bracelet'},
        'Storage Room': {'West': 'Infirmary', 'item': 'Coral Shield'},
        'Electrical Room': {'South': 'Main Room', 'East': 'Control Room', 'item': 'Galvanic Saber'},
        'Control Room': {'West': 'Electrical Room', 'item': 'Giant Merman'},
        'Dining Hall': {'North': 'Captain\'s Quarters', 'West': 'Main Room', 'item': 'Conch Shell'},
        'Captain\'s Quarters': {'South': 'Dining Hall', 'item': 'Doubloon Necklace'},
        'Armory': {'East': 'Main Room', 'item': 'Dust Bomb'}
    }
    # initialize the game
    inventory = []
    current_room = 'Main Room'
    show_instructions()
    # loop until the player wins, loses, or quits
    while True:
        show_status(current_room, inventory, rooms_items[current_room], rooms_items)
        direction_from_user = input('Enter your move: \n')

        # if player presses quit, the game ends
        if direction_from_user == 'quit':
            print('Thanks for playing!')
            result = 'Quit'
            break

        # movement command condition
        if direction_from_user.startswith('go '):
            current_room = get_new_state(direction_from_user, current_room, rooms_items)

        # item pick up condition
        elif direction_from_user.startswith('get '):
            # Extract the item name after "get "
            item = ' '.join(direction_from_user.split()[1:])
            room_item = rooms_items[current_room].get('item', '').lower()
            if room_item == item.lower():
                inventory.append(item)
                rooms_items[current_room].pop('item')
                print(f'You have added {item} to your inventory.')
            else:
                print(
                    'Item not found in this room. Make sure you are in the right room and that you spelled the item '
                    'correctly.')

        # invalid commands condition
        else:
            print("Invalid move. Please enter 'go' or 'get' followed by a valid direction or item name.")

        # win/lost condition
        if current_room == 'Control Room':
            if len(inventory) == 6:
                print('You have collected all the items and defeated the Giant Merman! You are able to escape the '
                      'bunker.')
                result = 'Won'
            else:
                print('You have not collected all the items and the Giant Merman has defeated you.')
                result = 'Lost'
            break

    # print result
    print('Game result: {0}'.format(result))


# run game
main()
