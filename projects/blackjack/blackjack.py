import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game.game_logic import Game
from entities.deck import Deck


def main():
    game = Game()
    while True:
        print("***Start blackjack game***")
        while True:
            try:
                bet_input = input("PLAYER'S BET: ")
                bet_amount = int(bet_input)

                if bet_amount <= 0:
                    print("Error. WRONG INPUT:")
                    print("__player's bet must be positive integer")
                    print("TRY AGAIN:")
                elif bet_amount > game.player.chips and game.player.chips != float('inf'):
                    print("Error. WRONG INPUT:")
                    print(f"__player's bet must be less than or equal to {game.player.chips}")
                    print("TRY AGAIN:")
                else:
                    game.player.place_bet(bet_amount)
                    break

            except ValueError:
                print("Error. WRONG INPUT:")
                print("__player's bet must be positive integer")
                print("TRY AGAIN:")

        game.deal_initial_cards()

        if not game.check_initial_blackjack():
            game.player_turn()

            if not game.game_over:
                game.dealer_turn()
                game.determine_winner()

        print("***Game finish***")
        print(f"У вас осталось {game.player.chips} фишек")

        if game.player.chips <= 0:
            print("У вас закончились фишки. Игра окончена!")
            break

        play_again = input("\nХотите сыграть еще раз? (y/n): ").lower()
        if play_again not in ['y', 'yes', 'д', 'да']:
            print("Спасибо за игру! До свидания!")
            break

        game.player.clear_hand()
        game.dealer.clear_hand()

        if len(game.deck) < 10:
            game.deck = Deck()


if __name__ == "__main__":
    main()
