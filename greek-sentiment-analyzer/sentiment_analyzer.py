"""
Greek Sentiment Analyzer
------------------------
A simple NLP project for Greek text sentiment analysis.

It uses a small rule-based approach so it can run with plain Python,
without installing extra libraries. This makes it easy to upload to GitHub
as a beginner-friendly Language Technology / NLP portfolio project.
"""

import re
import unicodedata


POSITIVE_WORDS = {
    "καλος", "καλη", "καλο", "καταπληκτικος", "καταπληκτικη", "καταπληκτικο",
    "τελειος", "τελεια", "τελειο", "υπεροχος", "υπεροχη", "υπεροχο",
    "φανταστικος", "φανταστικη", "φανταστικο", "εξαιρετικος", "εξαιρετικη",
    "εξαιρετικο", "αγαπω", "αρεσει", "χαρα", "ευχαριστημενος",
    "ευχαριστημενη", "ομορφος", "ομορφη", "ομορφο", "θετικος", "θετικη",
    "θετικο", "πετυχημενος", "πετυχημενη", "πετυχημενο"
}

NEGATIVE_WORDS = {
    "κακος", "κακη", "κακο", "απαραδεκτος", "απαραδεκτη", "απαραδεκτο",
    "αθλιος", "αθλια", "αθλιο", "χαλι", "μισω", "δεν", "απογοητευση",
    "απογοητευτικος", "απογοητευτικη", "απογοητευτικο", "προβλημα",
    "προβληματα", "ασχημος", "ασχημη", "ασχημο", "αρνητικος",
    "αρνητικη", "αρνητικο", "αργος", "αργη", "αργο", "λαθος"
}


def remove_accents(text: str) -> str:
    """Convert Greek text to lowercase and remove accents."""
    text = text.lower()
    normalized = unicodedata.normalize("NFD", text)
    return "".join(char for char in normalized if unicodedata.category(char) != "Mn")


def tokenize(text: str) -> list[str]:
    """Split text into words, keeping Greek and Latin letters."""
    text = remove_accents(text)
    return re.findall(r"[α-ωa-z]+", text)


def analyze_sentiment(text: str) -> dict:
    """Return sentiment label, score, and matched words."""
    words = tokenize(text)

    positive_matches = [word for word in words if word in POSITIVE_WORDS]
    negative_matches = [word for word in words if word in NEGATIVE_WORDS]

    positive_score = len(positive_matches)
    negative_score = len(negative_matches)

    if positive_score > negative_score:
        sentiment = "Θετικό"
    elif negative_score > positive_score:
        sentiment = "Αρνητικό"
    else:
        sentiment = "Ουδέτερο"

    return {
        "sentiment": sentiment,
        "positive_score": positive_score,
        "negative_score": negative_score,
        "positive_words": positive_matches,
        "negative_words": negative_matches,
    }


def main():
    print("Greek Sentiment Analyzer")
    print("-" * 30)
    print("Γράψε 'exit' για έξοδο.\n")

    while True:
        text = input("Γράψε ελληνικό κείμενο: ")

        if text.lower() == "exit":
            print("Έξοδος...")
            break

        result = analyze_sentiment(text)

        print("\nΑποτέλεσμα:")
        print(f"Συναίσθημα: {result['sentiment']}")
        print(f"Θετικό σκορ: {result['positive_score']}")
        print(f"Αρνητικό σκορ: {result['negative_score']}")
        print(f"Θετικές λέξεις που βρέθηκαν: {result['positive_words']}")
        print(f"Αρνητικές λέξεις που βρέθηκαν: {result['negative_words']}")
        print("-" * 30)


if __name__ == "__main__":
    main()
