import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

def preprocess_text(text):
    text = str(text).lower()

    # Remove HTML tags
    text = re.sub(r"<[^>]*>", " ", text)

    # Remove selected punctuation
    text = re.sub(r"""[,;:!?()"' ]""", " ", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()

    # Tokenize
    tokens = word_tokenize(text)

    # Remove stopwords and lemmatize
    cleaned_tokens = [
        lemmatizer.lemmatize(word, pos="v")
        for word in tokens
        if word not in stop_words
    ]

    return " ".join(cleaned_tokens)