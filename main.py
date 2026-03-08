import os
import random

config_art_path = "arts/2.txt"
""" path to the gallow art """

config_word_language_path = "words/english.txt"
""" path to txt file with words """

config_alphabet_path = "supplementary/alphabet.txt "
""" path to the letter`s arts """

config_losses_limit = 6
""" obvious """

config_rows_count = 210
""" symbols count in the gallow art """


def print_art_fragment(path: str, rows_count: int) -> None:
    """
    printing 'rows_count'-symbols from the art at path

    path: str - path to art file

    rows_count: int - count of rows to draw
    """
    file = open(path, "r", encoding="utf-8")
    art = file.read()
    art = art.split("\n")
    for i in range(0, rows_count):
        print(art[i])
    file.close()


def print_art(path: str) -> None:
    """
    printing whole art from path

    path: str - path to art file
    """
    file = open(path, "r", encoding="utf-8")
    art = file.read()
    art = art.split("\n")
    for row in art:
        print(row)
    file.close()


def get_random_word(path: str, word_length: int) -> str:
    """
    getting random word from the file at path

    path: str - path to words file

    word_length: int - length of random word.
    Any number less than 0 means random length
    """
    file = open(path, "r", encoding="windows-1251")
    arr = file.read().split("\n")

    if word_length <= 0 and word_length <= 20:
        for word in arr:
            if len(word) == word_length:
                return word

    return arr[random.randint(0, len(arr) - 1)]


def parse_alphabet(path: str) -> list:
    """
    parsing each ascii art letter from the
    path and returning list wit alphabetic order

    path: str - path to alphabet file
    """
    file = open(path, "r", encoding="utf-8")
    arr = file.read().split("|")

    alphabet = [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ]
    for j in range(0, 6):
        for i in range(1, 28):
            alphabet[i] += arr[j * 28 + i] + "\n"

    alphabet.pop(0)
    file.close()
    return alphabet


def print_word(string: str, alphabet: list) -> None:
    """
    printing a 'string' using arts in alphabet list

    string: str - string to print

    alphabet: list - list that contains art for each letter
    """
    string = string.replace(" ", "-")
    string = string.lower()
    arr = []
    for char in string:
        if char != "-":
            index = (ord(char) - 97) % len(alphabet)
            arr.append(alphabet[index].split("\n")[:-1])
        else:
            arr.append(alphabet[-1].split("\n")[:-1])

    for i in range(0, 6):
        for j in range(0, len(string)):
            print(arr[j][i], end=" ")
        print()


def cls() -> None:
    """clearing console"""
    os.system("cls" if os.name == "nt" else "clear")


def main() -> None:
    '''main function - main logic of the programm'''
    cls()
    alphabet = parse_alphabet(config_alphabet_path)

    print_art("supplementary/greetings")
    print_word("Press any key to start", alphabet)

    input()
    cls()

    print_word("Enter vord length", alphabet)
    word_length = int(input())
    cls()

    goal_word = get_random_word(config_word_language_path, word_length).lower()

    hidden_word = "-" * len(goal_word)
    misses = 0

    while True:
        delta = config_rows_count // config_losses_limit
        print_art_fragment(config_art_path, misses * delta)
        print()
        print_word("guees the letter", alphabet)
        print(">" + "=" * 145 + "<")
        print_word(hidden_word, alphabet)

        letter = str(input()).lower()
        if not letter:
            cls()
            continue

        if ord(letter) < ord("a") or ord(letter) > ord("z"):
            cls()
            continue

        cls()

        if letter in goal_word:

            hidden_word = list(hidden_word)

            for i in range(0, len(goal_word)):
                if goal_word[i] == letter:
                    hidden_word[i] = letter

            hidden_word = "".join(hidden_word)
        else:
            misses += 1

        if misses == config_losses_limit:
            cls()
            print_art("supplementary/died.txt")
            print_art_fragment(config_art_path, config_rows_count)
            print_word("your vord vas " + goal_word, alphabet)
            break
        elif "-" not in hidden_word:
            cls()
            print_word("vin congratulations", alphabet)
            break


if __name__ == "__main__":
    main()
