import random
from entities.card import Card


class Deck:
    def __init__(self):
        self.cards = []
        self.build()

    def build(self):
        self.cards = []
        for suit in Card.suits:
            for rank in Card.ranks:
                card = Card(suit, rank)
                self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self):
        if len(self.cards) > 0:
            return self.cards.pop()
        else:
            return None

    def __len__(self):
        return len(self.cards)


if __name__ == "__main__":
    deck = Deck()
    print(f"Создана колода из {len(deck)} карт")

    deck.shuffle()
    print("Колода перемешана")

    for i in range(3):
        card = deck.deal()
        print(f"Карта {i + 1}: {card}")

    print(f"Осталось карт в колоде: {len(deck)}")
