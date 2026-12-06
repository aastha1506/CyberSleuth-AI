import re

URGENT = [
    "urgent", "immediately", "within 24 hours", "account suspended",
    "verify your account", "password expires", "unusual activity",
    "confirm your identity", "click here", "limited time"
]
SENSITIVE = ["password", "otp", "one-time password", "bank details", "credit card", "social security"]
def analyze_email(text: str) -> dict:
    content = text.lower()
    score, indicators = 0, []
    found_urgent = [term for term in URGENT if term in content]
    found_sensitive = [term for term in SENSITIVE if term in content]
    links = re.findall(r"https?://\S+", text, flags=re.I)
    if found_urgent:
        score += min(40, 12 * len(found_urgent))
        indicators.append("Urgency or account-pressure language found: " + ", ".join(found_urgent[:5]) + ".")
    if found_sensitive:
        score += min(35, 15 * len(found_sensitive))
        indicators.append("The message mentions sensitive information: " + ", ".join(found_sensitive[:4]) + ".")
    if links:
        score += min(30, 10 * len(links))
        indicators.append(f"The message contains {len(links)} web link(s). Inspect destinations carefully before opening.")
    if "dear customer" in content or "dear user" in content:
        score += 10
        indicators.append("Generic greeting detected; unexpected generic greetings can be a warning sign.")
    if "!!!" in text or text.count("$") >= 2:
        score += 5
        indicators.append("Excessive punctuation or money-related symbols detected.")
    score = min(score, 100)
    risk = "High" if score >= 55 else "Medium" if score >= 25 else "Low"
    verdict = "Potential phishing indicators" if risk == "High" else "Review carefully" if risk == "Medium" else "No common indicators detected"
    return {"score": score, "risk": risk, "verdict": verdict, "indicators": indicators}
