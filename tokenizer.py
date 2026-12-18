import re
from pathlib import Path

ROOT = Path(__file__).parent
# splits sentences into tokens: 
# "Python is a nice, really nice language, don't you think?" ---
# ---> "Python", "is", "a", "nice", ",", "don", "'", "t", "you", "think", "?"
pattern = r"\d+(?:\.\d+)+|[^\W\d_]+(?=\d)|\w+(?:[-–‑/]\w+)*|\S" # <--- monstrosity


def tokenize(text):
    return re.findall(pattern, text)


def features(words):
    """Feature engineering"""
    tokens = [re.sub(r"\d", "#", word.lower()) for word in words]
    rows = []
    for i in range(len(words)):
        row = {"start": i == 0, "end": i == len(words) - 1}
        for j in range(max(0, i - 5), min(len(words), i + 6)):
            row[f"word{j - i}"] = tokens[j]
        rows.append(row)
    return rows
