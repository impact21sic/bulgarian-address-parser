"""Split text into words and punctuation, keeping forms like 3-ти and 12/14 together."""

import re
from pathlib import Path

ROOT = Path(__file__).parent
# Split letters before digits (бл45), but keep 12А, 3-ти and 704.269 intact.
pattern = r"\d+(?:\.\d+)+|[^\W\d_]+(?=\d)|\w+(?:[-–‑/]\w+)*|\S"


def tokenize(text):
    return re.findall(pattern, text)


def features(words):
    """Describe each token by its spelling and nearby tokens."""
    tokens = [re.sub(r"\d", "#", word.lower()) for word in words]
    rows = []
    for i in range(len(words)):
        row = {"start": i == 0, "end": i == len(words) - 1}
        for j in range(max(0, i - 5), min(len(words), i + 6)):
            row[f"word{j - i}"] = tokens[j]
        rows.append(row)
    return rows
