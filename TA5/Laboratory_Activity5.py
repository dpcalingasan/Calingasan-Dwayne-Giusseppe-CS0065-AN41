from textblob import TextBlob


def main():
    counts = {"Positive": 0, "Neutral": 0, "Negative": 0}
    for index in range(1, 11):
        sentence = input(f"Enter sentence {index}/10: ").strip()
        while not sentence:
            sentence = input("Please enter a non-empty sentence: ").strip()

        p = TextBlob(sentence).sentiment.polarity
        if p < 0:
            sentiment = "Negative"
        elif p == 0:
            sentiment = "Neutral"
        else:
            sentiment = "Positive"

        counts[sentiment] += 1
        print(f"{sentiment} (polarity: {p:.3f})")

    print("\nSUMMARY (10 sentences)")
    for sentiment, count in counts.items():
        print(f"{sentiment}: {count}")
    print(f"Total: {sum(counts.values())}")


if __name__ == "__main__":
    main()
