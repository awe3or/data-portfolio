from entities.hand import Hand
from entities.card import Card


class Player:
    def __init__(self, name='Player', starting_chips=1000000):
        self.name = name
        self.chips = starting_chips
        self.hand = Hand()
        self.bet = 0
        self.has_doubled = False
        self.is_standing = False

    def place_bet(self, amount):
        if amount <= 0:
            raise ValueError("Ставка должна быть положительной")
        if amount > self.chips:
            raise ValueError('Недостаточно фишек')
        self.bet = amount
        self.chips -= amount

    def can_double_down(self):
        if len(self.hand.cards) == 2 and self.chips >= self.bet and not self.has_doubled:
            return True
        return False

    def double_down(self, card):
        if not self.can_double_down():
            raise ValueError('Нельзя удвоить ставку')
        self.chips -= self.bet
        self.bet *= 2
        self.hand.add_card(card)
        self.has_doubled = True
        self.is_standing = True

    def hit(self, card):
        self.hand.add_card(card)

    def stand(self):
        self.is_standing = True

    def win_bet(self):
        """Выиграть ставку (получаем удвоенную ставку)"""
        winnings = self.bet * 2
        self.chips += winnings
        self.bet = 0
        print(f"Вы выиграли {winnings} фишек! Теперь у вас {self.chips} фишек")

    def lose_bet(self):
        """Проиграть ставку"""
        print(f"Вы проиграли {self.bet} фишек")
        self.bet = 0

    def clear_hand(self):
        """Очистить руку для новой игры"""
        self.hand = Hand()
        self.is_standing = False
        self.has_doubled = False
        self.bet = 0
