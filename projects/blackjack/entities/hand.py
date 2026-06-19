class Hand:
    def __init__(self):
        self.cards = []

    def add_card(self, card):
        self.cards.append(card)

    def get_value(self):
        value = 0
        aces = 0
        for card in self.cards:
            if card.rank == "A":
                aces += 1
                value += 11
            else:
                value += card.get_value()
        while value > 21 and aces > 0:
            value -= 10
            aces -= 1
        return value

    def is_blackjack(self):
        if len(self.cards) == 2 and self.get_value() == 21:
            return True
        return False

    def is_busted(self):
        return self.get_value() > 21

    def __str__(self):
        cards_str = ','.join(str(card) for card in self.cards)
        return f'({cards_str})'


if __name__ == "__main__":
    from entities.card import Card

    hand1 = Hand()
    hand1.add_card(Card('hearts', '7'))
    hand1.add_card(Card('spades', 'K'))
    print(f"Рука 1: {hand1}")
    print(f"Очки: {hand1.get_value()}")
    print(f"Блэкджек: {hand1.is_blackjack()}")
    print(f"Перебор: {hand1.is_busted()}")
