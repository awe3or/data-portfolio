class Card:
    suits = ['clubs', 'diamonds', 'hearts', 'spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

    def __init__(self, suit, rank):
        if suit not in self.suits:
            raise ValueError('Invalid suit')
        if rank not in self.ranks:
            raise ValueError('Invalid rank')
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f'{self.rank}-{self.suit}'

    def get_value(self):
        if self.rank in ['J', 'Q', 'K']:
            return 10
        elif self.rank == 'A':
            return 11
        else:
            return int(self.rank)


if __name__ == "__main__":
    card1 = Card('hearts', '7')
    card2 = Card('spades', 'K')
    card3 = Card('clubs', 'A')

    print("Тест карт:")
    print(card1)
    print(card2)
    print(card3)

    print("\nТест очков:")
    print(f"{card1.get_value()}")
    print(f"{card2.get_value()}")
    print(f"{card3.get_value()}")
