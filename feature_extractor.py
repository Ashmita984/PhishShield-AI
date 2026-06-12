from urllib.parse import urlparse
import re

def extract_features(url):

    suspicious_words = [
        "login",
        "verify",
        "secure",
        "account",
        "update",
        "bank",
        "paypal",
        "signin",
        "confirm"
    ]

    parsed = urlparse(url)

    features = [

        len(url),                          # URL Length

        1 if url.startswith("https") else 0,

        url.count("."),

        url.count("-"),

        url.count("@"),

        sum(c.isdigit() for c in url),

        sum(word in url.lower()
            for word in suspicious_words),

        len(parsed.netloc.split("."))

    ]

    return features