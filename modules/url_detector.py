from pathlib import Path
from urllib.parse import urlparse
import ipaddress
import re
import joblib

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "url_phishing_model.joblib"
_MODEL = None

SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly", "rebrand.ly"}
SUSPICIOUS_WORDS = {"login", "verify", "update", "secure", "account", "banking", "password", "confirm", "wallet", "signin"}
BRAND_WORDS = {"paypal", "google", "microsoft", "apple", "amazon", "netflix"}

def _load_model():
    global _MODEL
    if _MODEL is None and MODEL_PATH.exists():
        _MODEL = joblib.load(MODEL_PATH)
    return _MODEL

def analyze_url(raw_url: str) -> dict:
    value = raw_url.strip()
    candidate = value if "://" in value else "http://" + value
    parsed = urlparse(candidate)
    host = (parsed.hostname or "").lower()
    if not host:
        return {"score": 85, "risk": "High", "verdict": "Invalid or incomplete URL", "indicators": ["The URL could not be parsed."], "model_prediction": "unavailable", "model_confidence": None}

    indicators = []
    if parsed.scheme != "https": indicators.append("The URL does not use HTTPS.")
    if "@" in parsed.netloc: indicators.append("The URL contains '@' in its authority section, which can obscure the destination.")
    if len(value) > 100: indicators.append("The URL is unusually long.")
    if host.count(".") >= 4: indicators.append("The hostname contains many subdomain levels.")
    if "-" in host: indicators.append("The hostname contains hyphens.")
    found_words = sorted(word for word in SUSPICIOUS_WORDS if word in value.lower())
    if found_words: indicators.append("The URL contains account or verification terms: " + ", ".join(found_words[:5]) + ".")
    if host in SHORTENERS: indicators.append("The domain is a URL-shortening service, which hides the final destination.")
    try:
        ipaddress.ip_address(host)
        indicators.append("The URL uses an IP address instead of a domain name.")
    except ValueError:
        pass
    if any(brand in host for brand in BRAND_WORDS) and not any(host == b or host.endswith("." + b + ".com") or host.endswith("." + b) for b in BRAND_WORDS):
        indicators.append("A recognizable brand name appears in the hostname; verify the domain carefully.")

    model = _load_model()
    if model is None:
        return {"score": 0, "risk": "Unknown", "verdict": "ML model not found", "indicators": indicators + ["Run: python scripts/train_url_model.py"], "model_prediction": "unavailable", "model_confidence": None}
    prediction = str(model.predict([candidate])[0])
    probabilities = model.predict_proba([candidate])[0]
    classes = list(model.classes_)
    phishing_probability = float(probabilities[classes.index("phishing")])
    score = round(phishing_probability * 100)
    risk = "High" if score >= 70 else "Medium" if score >= 40 else "Low"
    verdict = "ML model flags phishing-like patterns" if prediction == "phishing" else "ML model predicts legitimate-like patterns"
    if not indicators:
        indicators.append("No common structural warning signs were found by the basic indicator checks.")
    indicators.insert(0, f"Machine Learning prediction: {prediction} (phishing score: {score}/100).")
    return {"score": score, "risk": risk, "verdict": verdict, "indicators": indicators, "model_prediction": prediction, "model_confidence": float(round(max(probabilities) * 100, 1))}
