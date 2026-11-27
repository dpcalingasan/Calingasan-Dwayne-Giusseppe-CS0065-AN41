# TA5: Sentiment Analysis Dataset

This folder contains the word lists used by `TA5_Calingasan(challenge).py` to count happy and sad words.

## Files
- `positive-words.txt` - positive words used to count happy words
- `negative-words.txt` - negative words used to count sad words
- `README.md` - dataset overview and attribution

## Description
The challenge compares each word in the entered sentence against the positive and negative word lists.

The program determines the tone using these rules:
- More happy words: **Positive (happy)**
- More sad words: **Negative (sad)**
- Equal counts: **Neutral**

Matching ignores capitalization and surrounding punctuation. Repeated matching words are counted separately.

## Folder Setup
Keep this folder beside the challenge script:

```text
TA5/
├── TA5_Calingasan.py
├── TA5_Calingasan(challenge).py
├── README.md
└── dataset/
    ├── README.md
    ├── positive-words.txt
    └── negative-words.txt
```

In `TA5_Calingasan(challenge).py`, set the dataset path to:

```python
DATA = Path(__file__).resolve().parent / "dataset"
```

## Source and Attribution
These files come from the **Opinion Lexicon by Bing Liu**, developed through work by Minqing Hu and Bing Liu.

- Positive word list: **2,006 words**
- Negative word list: **4,783 words**
- Source: [Bing Liu's Opinion Lexicon](https://www.cs.uic.edu/~liub/FBS/sentiment-analysis.html#datasets)
- License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

### Reference
Hu, M., & Liu, B. (2004). *Mining and summarizing customer reviews*. Proceedings of the ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 168–177.

## Limitations
Positive and negative opinion words approximate happy and sad words for this activity. Simple word counting does not interpret negation, context, or sarcasm.

## Author
Dwayne Giusseppe P. Calingasan

## Course and Section
BSCSSE AN41
