"""Train an L2 logistic regression model on labeled address tokens."""

import json
import joblib
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from threadpoolctl import threadpool_limits
from tokenizer import ROOT, tokenize, features


def load_data(split):
    X, y = [], []
    with open(ROOT / "data" / f"{split}.jsonl", encoding="utf-8") as file:
        for line in file:
            address = json.loads(line)
            words = tokenize(address["text"])
            for row, label in zip(features(words), address["labels"]):
                if label != "UNSURE":
                    X.append(row)
                    y.append(label)
    return X, y


X_train, y_train = load_data("train")
X_test, y_test = load_data("test")
model = make_pipeline(DictVectorizer(), LogisticRegression(alpha=0.5, max_iter=500))
with threadpool_limits(1):
    model.fit(X_train, y_train)
print(f"Token accuracy: {model.score(X_test, y_test):.2%}")
joblib.dump(model, ROOT / "address.joblib", compress=3)
