import random
import string
from enum import Enum, auto


class WrongInputError(Exception):
    pass


class GameResult(Enum):
    WON = auto()
    LOST = auto()


class User:
    def __init__(self):
        self.lives = 8
        self.won = 0
        self.lose = 0

    def get_stat(self):
        return {GameResult.WON: self.won, GameResult.LOST: self.lose}


class HangmanGame:
    right_word: list
    hide_word: list
    history: list
    game_result: GameResult

    def __init__(self):
        self.user = User()
        self.words = ["python", "java", "swift", "javascript"]

    def reset_game(self):
        self.right_word = random.choice(self.words)
        self.hide_word = ["-"] * len(self.right_word)
        self.history = []
        self.user.lives = 8
        self.game_result = GameResult.LOST

    def guess_letter(self, guessed_letter):
        if guessed_letter in self.hide_word:
            self.user.lives -= 1
            print("No improvements.")
            return True

        if guessed_letter not in self.right_word:
            self.user.lives -= 1
            print("That letter doesn't appear in the word.")
            return False

        for index, right_word_letter in enumerate(self.right_word):
            if guessed_letter == right_word_letter:
                self.hide_word[index] = right_word_letter

        return True

    def validate_user_input(self, guess_letter):
        if not guess_letter or len(guess_letter) > 1:
            raise ValueError("Please, input a single letter.")
        if guess_letter not in string.ascii_lowercase:
            raise ValueError("Please, enter a lowercase letter from the English alphabet.")
        if guess_letter in self.history:
            raise ValueError("You've already guessed this letter.")

    def start_game(self):
        self.reset_game()

        while self.user.lives > 0 and not self.is_hidden_word_opened():
            self.show_current_progress()

            try:
                guessed_letter = self.request_user_input()
                self.validate_user_input(guessed_letter)
            except WrongInputError:
                continue
            except ValueError as err:
                self.show_error(str(err))
                continue

            self.guess_letter(guessed_letter)
            self.history.append(guessed_letter)

        self.end_game()

    def is_hidden_word_opened(self):
        return "".join(self.hide_word) == "".join(self.right_word)

    def end_game(self):
        if self.is_hidden_word_opened():
            print(f"\nYou guessed the word {''.join(self.right_word)}!")
            print("You survived!")
            self.user.won += 1
        else:
            print("You lost!")
            self.user.lose += 1

    def show_statistics(self):
        statistics = self.user.get_stat()
        print(f"You won: {statistics[GameResult.WON]} times.")
        print(f"You lost: {statistics[GameResult.LOST]} times.")

    def show_menu(self):
        return input("Type \"play\" to play the game, \"results\" to show the scoreboard, and \"exit\" to quit: ")

    def show_game_title(self):
        print("H A N G M A N")

    def show_current_progress(self):
        print("\n" + "".join(self.hide_word))

    def show_error(self, msg):
        print(msg)

    def request_user_input(self):
        return input("Input a letter: ")

    def run(self):
        self.show_game_title()
        while user_input := self.show_menu():
            match user_input:
                case "play":
                    self.start_game()
                case "results":
                    self.show_statistics()
                case "exit":
                    exit()


if __name__ == '__main__':
    HangmanGame().run()
