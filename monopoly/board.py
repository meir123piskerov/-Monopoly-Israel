from monopoly.data import tiles_data
from monopoly.player import Player


class Board:
    count = 0

    def __init__(self, data: tiles_data):
        self.data = data

    def position_on_the_board(self, player: Player):
        if player.location > 40:
            player.location = player.location % 40
            player.amount += 200
