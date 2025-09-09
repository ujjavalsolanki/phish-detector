from flask import Flask, render_template, request
import joblib

# Load your trained model
model = joblib.load("phish_model.pkl")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        url = request.form["url"]
        features = [[len(url)]]  # currently just URL length
        prediction = model.predict(features)[0]
        if prediction == 1:
            result = "⚠️ Phishing URL detected!"
        else:
            result = "✅ URL looks safe."
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
