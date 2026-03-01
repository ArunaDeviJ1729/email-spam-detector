# List of common spam words
SPAM_WORDS = [
    # Money related
    "free", "win", "winner", "cash", "prize", "money",
    "credit", "loan", "debt", "earn", "income", "profit",
    "million", "billion", "dollars", "pounds", "rupees",

    # Urgency related
    "urgent", "immediately", "limited", "expires", "hurry",
    "act now", "don't wait", "last chance", "today only",

    # Action related
    "click", "click here", "call now", "apply now",
    "buy now", "order now", "subscribe", "sign up",

    # Offer related
    "offer", "deal", "discount", "sale", "cheap", "lowest",
    "guaranteed", "bonus", "gift", "reward", "coupon",

    # Suspicious related
    "congratulations", "selected", "chosen", "lucky",
    "claim", "redeem", "verify", "confirm", "password",
    "account", "banking", "secure", "update",

    # Common spam phrases
    "you have won", "you are selected", "call immediately",
    "no credit check", "100% free", "risk free"
]

# Function to get reasons why email is spam
def get_reasons(email_text):
    email_lower = email_text.lower()
    reasons = []

    # Check spam words
    found_words = []
    for word in SPAM_WORDS:
        if word in email_lower:
            found_words.append(word)

    if found_words:
        reasons.append(f"Contains suspicious words: {', '.join(found_words[:5])}")

    # Check ALL CAPS
    words = email_text.split()
    caps_words = [w for w in words if w.isupper() and len(w) > 2]
    if len(caps_words) > 2:
        reasons.append("Contains too many CAPITAL LETTERS")

    # Check exclamation marks
    if email_text.count('!') > 2:
        reasons.append("Too many exclamation marks")

    # Check money symbols
    if '$' in email_text or 'pound' in email_text or 'Rs' in email_text:
        reasons.append("Contains money symbols")

    # Check links
    if 'http' in email_lower or 'www' in email_lower:
        reasons.append("Contains suspicious links")

    return reasons
