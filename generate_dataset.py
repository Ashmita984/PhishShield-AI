import pandas as pd
import random

data = []

# Safe URLs
for _ in range(5000):
    data.append([
        random.randint(10,40),
        1,
        random.randint(1,2),
        random.randint(0,1),
        0,
        random.randint(0,3),
        0,
        random.randint(2,3),
        1
    ])

# Phishing URLs
for _ in range(5000):
    data.append([
        random.randint(40,150),
        random.randint(0,1),
        random.randint(2,8),
        random.randint(2,10),
        random.randint(0,2),
        random.randint(3,20),
        random.randint(1,5),
        random.randint(3,8),
        0
    ])

columns = [
    "url_length",
    "https",
    "dot_count",
    "hyphen_count",
    "at_count",
    "digit_count",
    "suspicious_words",
    "subdomain_count",
    "label"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("newsarmor_dataset.csv", index=False)

print("Dataset Created!")