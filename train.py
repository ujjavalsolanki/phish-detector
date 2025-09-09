import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
data = pd.read_csv('data/phishing.csv')

# For example, let's assume the CSV has 'url' and 'label' columns
# You can adjust this based on your CSV
X = data['url'].values
y = data['label'].values

# Simple feature extraction: length of URL (you can improve this)
X_features = [[len(url)] for url in X]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X_features, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred)*100:.2f}%")

# Save model
joblib.dump(model, 'phish_model.pkl')
print("Model saved as phish_model.pkl")
