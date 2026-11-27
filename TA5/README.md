# TA5: Sentiment Analysis

This repository contains the required output for TA5. The project demonstrates sentiment analysis using TextBlob and word counting with public positive and negative word datasets.

## Files
- `TA5_Calingasan.py` - Python script that analyzes 10 sentences using TextBlob
- `TA5_Calingasan(challenge).py` - Python script that counts happy and sad words
- `Laboratory Activity 5.pdf` - The laboratory activity file.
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

## How to Run
1. Open a terminal in the project folder.
2. Install TextBlob:
   ```bash
   python -m pip install textblob
   ```
3. Run the main activity:
   ```bash
   python TA5_Calingasan.py
   ```
4. Enter 10 sentences to view their classifications and the summary.
5. Run the challenge:
   ```bash
   python "TA5_Calingasan(challenge).py"
   ```
6. Enter a sentence to view the happy-word count, sad-word count, and final tone.

### Challenge Dataset Setup
The challenge requires a `data` folder beside the Python script containing:
- `positive-words.txt`
- `negative-words.txt`

These dataset files are not shown in the current repository listing. Add them before running the challenge.

## Dataset
The challenge uses the **Hu and Liu Opinion Lexicon**, containing separate positive and negative word lists. These lists represent happy and sad words for this activity.

Source: [Bing Liu's Opinion Lexicon](https://www.cs.uic.edu/~liub/FBS/sentiment-analysis.html#datasets)

The word-counting approach does not interpret context, negation, or sarcasm.

## Author
Dwayne Giusseppe P. Calingasan

## Course and Section
BSCSSE AN41
