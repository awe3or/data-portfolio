from entities.deck import Deck
from players.player import Player
from players.dealer import Dealer


class Game:
    def __init__(self):
        self.deck = Deck()
        self.player = Player()
        self.dealer = Dealer()
        self.game_over = False
        self.last_player_action = ""

    def deal_initial_cards(self):
        self.deck.shuffle()
        self.player.hand.add_card(self.deck.deal())
        self.player.hand.add_card(self.deck.deal())
        self.dealer.hand.add_card(self.deck.deal())
        self.print_initial_state()

    def check_initial_blackjack(self):
        '''Проверить блэкджек у игрока после раздачи'''
        if self.player.hand.is_blackjack():
            print('Blackjack! Игрок выигрывает автоматически! Поздравляем :)')
            self.game_over = True
            return True
        return False

    def player_turn(self):
        '''Ход игрока'''
        while not self.player.is_standing and not self.player.hand.is_busted():
            print('\nВаш ход:')
            print(f'Ваша рука: {self.player.hand} - {self.player.hand.get_value()} очков')
            print(f'Карта дилера: {self.dealer.hand}')

            action = input('Выберите действие (hit/stand/double):').lower().strip()
            self.last_player_action = action
            if action == 'hit':
                card = self.deck.deal()
                self.player.hit(card)
                print(f'Вы взяли карту: {card}')
            elif action == 'stand':
                self.player.stand()
                print('Вы остановились')
            elif action == 'double' and self.player.can_double_down():
                card = self.deck.deal()
                self.player.double_down(card)
                print(f'Удвоение! Вы взяли карту: {card}')
            else:
                print('Неверное действие или нельзя удвоить')

        if self.player.hand.is_busted():
            print('Перебор! Вы проиграли :(')
            self.game_over = True

    def dealer_turn(self):
        '''Ход дилера'''
        if self.game_over:
            return

        print('\nХод дилера:')
        if len(self.dealer.hand.cards) == 1:
            card = self.deck.deal()
            self.dealer.add_card(card)
            print(f'Дилер взял карту: {card}')
            print(f'Рука дилера: {self.dealer.hand} - {self.dealer.hand.get_value()}')
        while self.dealer.should_hit():
            card = self.deck.deal()
            self.dealer.add_card(card)
            print(f'Дилер взял карту: {card}')
            print(f'Рука дилера: {self.dealer.hand} - {self.dealer.hand.get_value()}')

        self.dealer.stand()
        print('Дилер остановился')

    def determine_winner(self):
        '''Определить победителя'''
        player_value = self.player.hand.get_value()
        dealer_value = self.dealer.hand.get_value()

        print(f'\n=== РЕЗУЛЬТАТЫ ===')
        print(f'Игрок: {player_value} очков {self.player.hand}')
        print(f'Дилер: {dealer_value} очков {self.dealer.hand}')

        if self.player.hand.is_busted():
            print("Игрок проиграл (перебор)")
            self.player.lose_bet()
        elif self.dealer.hand.is_busted():
            print("Игрок выиграл (перебор дилера)")
            self.player.win_bet()
        elif player_value > dealer_value:
            print("Игрок выиграл")
            self.player.win_bet()
        elif player_value < dealer_value:
            print("Игрок проиграл")
            self.player.lose_bet()
        else:
            print("Ничья")
            self.player.chips += self.player.bet

    def print_initial_state(self):
        print('Карты розданы!')
        print(f"___player's bet: {self.player.bet} chips")
        print(f"___player's start hand: {self.player.hand}")
        print(f"___dealer's start hand: {self.dealer.hand}")

    def get_last_player_action(self):
        return self.last_player_action.capitalize()
