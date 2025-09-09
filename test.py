import joblib

# Load the trained model
model = joblib.load("phish_model.pkl")

print("=== Phish Detector ===")
url = input("Enter a URL to check: ")

# Feature: just URL length for now
features = [[len(url)]]

prediction = model.predict(features)[0]

if prediction == 1:
    print("⚠️ Phishing URL detected!")
else:
    print("✅ URL looks safe.")
