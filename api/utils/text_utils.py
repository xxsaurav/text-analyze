import re
from collections import Counter

def tokenize_text(text):
    """
    Tokenizes paragraph text into lowercase words and counts frequencies.
    """
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    return dict(Counter(words))
