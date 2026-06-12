from flask import Flask, render_template, request
import joblib
import pandas as pd

from feature_extractor import extract_features

app = Flask(__name__)

model = joblib.load("model.pkl")

FEATURE_NAMES = [
    "url_length",
    "https",
    "dot_count",
    "hyphen_count",
    "at_count",
    "digit_count",
    "suspicious_words",
    "subdomain_count"
]

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    url = request.form['url']

    features = extract_features(url)

    features_df = pd.DataFrame(
        [features],
        columns=FEATURE_NAMES
    )

    prediction = model.predict(features_df)[0]
    probability = model.predict_proba(features_df)[0]

    safe_score = round(probability[1] * 100, 2)
    phishing_score = round(probability[0] * 100, 2)

    if prediction == 1:
            result = "✅ Safe URL"

            if safe_score > 90:
                threat_level = "Very Low"
            else:
                threat_level = "Low"

    else:
            result = "🚨 Phishing URL"

            if phishing_score > 90:
                threat_level = "High"
            else:
                threat_level = "Medium"

    return render_template(
        "index.html",
        prediction=result,
        threat_level=threat_level,
        safe_score=safe_score,
        phishing_score=phishing_score,
        url=url
    )

if __name__ == "__main__":
    app.run(debug=True)