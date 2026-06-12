import joblib
import pandas as pd

model = joblib.load("model.pkl")

# Example suspicious URL features
sample = pd.DataFrame([[
    85,  # url_length
    0,   # https
    5,   # dot_count
    6,   # hyphen_count
    1,   # at_count
    10,  # digit_count
    4,   # suspicious_words
    5    # subdomain_count
]], columns=[
    "url_length",
    "https",
    "dot_count",
    "hyphen_count",
    "at_count",
    "digit_count",
    "suspicious_words",
    "subdomain_count"
])

prediction = model.predict(sample)[0]
probability = model.predict_proba(sample)[0]

print("Prediction:", prediction)
print("Probabilities:", probability)

if prediction == 1:
    print("✅ Safe URL")
else:
    print("🚨 Phishing URL")