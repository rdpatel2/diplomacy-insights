import random
import json
from diplomacy import Game
from diplomacy.utils.export import to_saved_game_format

# Creating a game
# Alternatively, a map_name can be specified as an argument. e.g. Game(map_name='pure')
game = Game()
while not game.is_game_done:

    # Getting the list of possible orders for all locations
    possible_orders = game.get_all_possible_orders()

    # For each power, randomly sampling a valid order
    for power_name in game.powers.keys():
        power_orders = [random.choice(possible_orders[loc]) 
                        for loc in game.get_orderable_locations(power_name)
                        if possible_orders[loc]]

        game.set_orders(power_name, power_orders)
    

    # Messages can be sent locally with game.add_message
    # e.g. game.add_message(Message(sender='FRANCE',
    #                               recipient='ENGLAND',
    #                               message='This is a message',
    #                               phase=self.get_current_phase(),
    #                               time_sent=int(time.time())))

    # Processing the game to move to the next phase
    game.process()

# Exporting the game to disk to visualize (game is appended to file)
# Alternatively, we can do >> file.write(json.dumps(to_saved_game_format(game)))
def normalize_orders(obj):
    if isinstance(obj, dict):
        for key, value in obj.items():
            # specifically target orders dict entries
            if key == "orders" and isinstance(value, dict):
                for power, orders in value.items():
                    if orders is None:
                        value[power] = []
            else:
                normalize_orders(value)
    elif isinstance(obj, list):
        for item in obj:
            normalize_orders(item)


to_saved_game_format(game, output_path='game.json')

with open("game.json", "r") as f:
    data = json.load(f)

normalize_orders(data)

with open("game.json", "w") as f:
    json.dump(data, f, indent=2)