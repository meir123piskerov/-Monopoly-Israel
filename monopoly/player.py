from monopoly.data import tiles_data


class Player:
    def __init__(self, name, location, amount, property: list):
        self.name = name
        self.location = location
        self.amount = amount
        self.property = property

    def add_property(self,location):
        self.property.append(location)

    def payment(self, amount):
        self.amount -= amount

    def add(self, amount):
        self.amount += amount

    def update_location(self,roll_dice):
        self.location += roll_dice


