"""Predict address components interactively."""

import joblib
from tokenizer import ROOT, tokenize, features

model = joblib.load(ROOT / "address.joblib")


def predict(text):
    """Join adjacent tokens with the same label, preserving original spelling."""
    words = tokenize(text)
    labels = model.predict(features(words)) if words else []
    result = {}
    previous = None
    end = 0
    for word, role in zip(words, labels):
        start = text.index(word, end)
        if role != "NONE":
            if role == previous:
                result[role][-1] += text[end:start] + word
            else:
                result.setdefault(str(role), []).append(word)
        previous = role
        end = start + len(word)
    return result


if __name__ == "__main__":
    print("Enter an address or /quit to exit.")
    while True:
        address = input("\nAddress> ").strip()
        if address == "/quit":
            break
        for role, values in predict(address).items():
            print(f"{role}: {', '.join(values)}")
