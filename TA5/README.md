# TA5: Sentiment Analysis

This repository contains the required output for TA5. The project demonstrates sentiment analysis using TextBlob and word counting with public positive and negative word datasets.

## Files
- `TA5_Calingasan.py` - Python script that analyzes 10 sentences using TextBlob
- `TA5_Calingasan(challenge).py` - Python script that counts happy and sad words
- `dataset/` - positive and negative word lists with dataset documentation
- `README.md` - project overview

## Description
The project uses two approaches to analyze sentence sentiment. The first uses TextBlob to calculate polarity, classify 10 sentences as positive, neutral, or negative, and summarize the results.

The second uses the public Hu and Liu Opinion Lexicon to count happy and sad words. The program compares these counts to determine whether the sentence has a positive, negative, or neutral tone.

The programs include:
- Sentiment classification using TextBlob polarity
- A summary of results for 10 sentences
- A `number_happy(sentence)` function
- A `number_sad(sentence)` function
- Tone classification based on word counts

## Features
- Interactive sentence input
- Positive, neutral, and negative classification
- Polarity score display
- Summary of sentiment totals
- Case-insensitive whole-word matching
- Repeated-word counting
- Blank-input validation

## Folder Structure
```text
TA5/
├── README.md
├── TA5_Calingasan.py
├── TA5_Calingasan(challenge).py
└── dataset/
    ├── README.md
    ├── positive-words.txt
    └── negative-words.txt
```

## How to Run
1. Download or clone the repository.
2. Open a terminal in the project folder.
3. Install TextBlob:
   ```bash
   python -m pip install textblob
   ```
4. Run the main activity:
   ```bash
   python TA5_Calingasan.py
   ```
5. Enter 10 sentences to view their classifications and the summary.
6. Run the challenge:
   ```bash
   python "TA5_Calingasan(challenge).py"
   ```
7. Enter a sentence to view the happy-word count, sad-word count, and final tone.

### Dataset Path
Keep the `dataset` folder beside the Python scripts. The challenge script should use this path:

```python
DATA = Path(__file__).resolve().parent / "dataset"
```

## Dataset
The challenge uses the **Hu and Liu Opinion Lexicon**, containing separate positive and negative word lists. These lists represent happy and sad words for this activity.

- `dataset/positive-words.txt` - 2,006 positive words
- `dataset/negative-words.txt` - 4,783 negative words

Source: [Bing Liu's Opinion Lexicon](https://www.cs.uic.edu/~liub/FBS/sentiment-analysis.html#datasets)

See [dataset documentation](dataset/README.md) for attribution and license information.

## Limitations
The challenge uses simple word counting and does not interpret context, negation, or sarcasm. For example, “not happy” still contains one positive word.

## Author
Dwayne Giusseppe P. Calingasan

## Course and Section
BSCSSE AN41
