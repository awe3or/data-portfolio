from entities.hand import Hand


class Dealer:
    def __init__(self):
        self.hand = Hand()
        self.is_standing = False

    def should_hit(self):
        if self.is_standing:
            return False
        value = self.hand.get_value()
        return value < 17

    def add_card(self, card):
        self.hand.add_card(card)

    def clear_hand(self):
        self.hand = Hand()
        self.is_standing = False

    def stand(self):
        self.is_standing = True

    def __str__(self):
        return f"Dealer's hand: {self.hand}"
