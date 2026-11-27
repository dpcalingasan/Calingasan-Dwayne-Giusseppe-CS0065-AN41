import re
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def load_words(filename):
    with (DATA / filename).open(encoding="latin-1") as source:
        return {line.strip().lower() for line in source
                if line.strip() and not line.lstrip().startswith(";")}


HAPPY_WORDS = load_words("positive-words.txt")
SAD_WORDS = load_words("negative-words.txt")


def words(sentence):
    return re.findall(r"[a-z0-9]+(?:['-][a-z0-9]+)*\+?",
                      sentence.lower().replace("\u2019", "'"))


def number_happy(sentence):
    return sum(word in HAPPY_WORDS for word in words(sentence))


def number_sad(sentence):
    return sum(word in SAD_WORDS for word in words(sentence))


def main():
    sentence = input("Enter a sentence: ").strip()
    while not sentence:
        sentence = input("Please enter a non-empty sentence: ").strip()
    happy = number_happy(sentence)
    sad = number_sad(sentence)
    print(f"Happy words: {happy}")
    print(f"Sad words: {sad}")
    if happy > sad:
        print("Positive (happy)")
    elif sad > happy:
        print("Negative (sad)")
    else:
        print("Neutral")


if __name__ == "__main__":
    main()
