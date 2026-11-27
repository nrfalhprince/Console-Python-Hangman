lazy from hang_man_module import HangMan

def main() -> None:
    word_theme: tuple[str, ...] = ("Fruits", "Vegetables")

    print("==============WORD THEME==============")
    for i in range(len(word_theme)):
        print(F"{i + 1}. {word_theme[i]}")
    print("======================================\n")
    
    while True:
        try:
            word_theme_num: int = int(input("Choose the word theme by the number!: "))
            if word_theme_num < 1 or word_theme_num > 2:
                print("Please input an existing number!")
            else:
                print(F"You chose {word_theme[word_theme_num - 1]}\n")
                break
        except ValueError:
            print("Please only input a number!")

    hangman_game: HangMan = HangMan(word_theme[word_theme_num - 1])
    hangman_game.determine_word()
    hangman_game.answer_word()

if __name__ == "__main__":
    main()