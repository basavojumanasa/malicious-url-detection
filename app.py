import re
from sklearn.ensemble import RandomForestClassifier

# URL nunchi features teyadam
def get_features(url):
    return [
        len(url),
        url.count('.'),
        1 if '@' in url else 0,
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,
        1 if url.startswith('https') else 0
    ]

# Data: Safe = 0, Malicious = 1
urls = ["https://www.google.com", "https://www.github.com", "https://www.amazon.in",
        "http://free-prize-win-now.xyz", "http://192.168.1.1/login", "http://paypal-verify.tk"]
labels = [0, 0, 0, 1, 1, 1]

# Model Training
X = [get_features(u) for u in urls]
model = RandomForestClassifier()
model.fit(X, labels)

# Prediction
def check(url):
    result = model.predict([get_features(url)])[0]
    return "Malicious" if result == 1 else "Safe"

print("https://www.google.com ->", check("https://www.google.com"))
print("http://free-prize-win-now.xyz ->", check("http://free-prize-win-now.xyz"))
