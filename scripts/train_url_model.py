"""Train a beginner-friendly URL text classifier on the included sample dataset."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset" / "url_samples.csv"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)
MODEL_PATH = MODEL_DIR / "url_phishing_model.joblib"

data = pd.read_csv(DATA).dropna()
X = data["url"].astype(str)
y = data["label"].astype(str)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)
model = Pipeline([
    ("tfidf", TfidfVectorizer(analyzer="char", ngram_range=(3, 5), max_features=12000)),
    ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
])
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(f"Dataset rows: {len(data)}")
print(f"Training rows: {len(X_train)} | Test rows: {len(X_test)}")
print(f"Test accuracy: {accuracy_score(y_test, predictions):.3f}")
print("Confusion matrix [legitimate, phishing]:")
print(confusion_matrix(y_test, predictions, labels=["legitimate", "phishing"]))
print(classification_report(y_test, predictions, zero_division=0))
joblib.dump(model, MODEL_PATH)
print(f"Saved trained model to: {MODEL_PATH}")
