lazy import random
lazy from words import fruits_words, vegetables_words


class HangMan:
    def __init__(self, word_about: str) -> None:
        self.word_about = word_about

        self.word_to_guess: str = ""
        self.word_to_show: list[str] = []
        self.correct_amount: int = 0
        self.wrong_amount: int = 0
        self.is_winning: bool = False


    def determine_word(self) -> None:
        if self.word_about == "Fruits":
            self.word_to_guess = random.choice(fruits_words).lower()

        elif self.word_about == "Vegetables":
            self.word_to_guess = random.choice(vegetables_words).lower()

        for _ in range(len(self.word_to_guess)):
            self.word_to_show.append("_")


    def show_art(self) -> None:
        art: list[list[str]] = [[" O "],
                                [" O ",
                                 " | "],
                                [" O ",
                                 " |\\"],
                                [" O ",
                                 "/|\\"],
                                [" O ",
                                 "/|\\",
                                 "/ "],
                                [" O ",
                                 "/|\\",
                                 "/ \\"]]

        for row in art[self.wrong_amount]:
            print(row)


    def answer_word(self) -> None:
        unique_word: set[str] = set(self.word_to_show)
        while self.wrong_amount != 5:
            self.show_art()

            for letter in self.word_to_show:
                print(letter, end=" ")
            print("")

            if self.correct_amount == len(self.word_to_guess):
                print("You win!")
                self.is_winning = True
                return
            
            your_guess: str = input("Guess the word by guessing the letter: ").lower()

            if your_guess in self.word_to_guess and your_guess not in unique_word:
                for i in range(len(self.word_to_guess)):
                    if self.word_to_guess[i] == your_guess:
                        self.word_to_show[i] = your_guess
                        unique_word.add(your_guess)
                        self.correct_amount += 1

            if your_guess not in self.word_to_guess:
                self.wrong_amount += 1


            
        self.show_art()
        print("Sorry, you are lose!")   