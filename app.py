from flask import Flask, render_template, request
import random

app = Flask(__name__)

classes = [
    "Cassava Mosaic Disease",
    "Cassava Green Mottle Virus",
    "Cassava Brown Streak Disease",
    "Cassava Bacterial Blight",
    "Healthy Leaf"
]

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    prediction = random.choice(classes)
    return {"prediction": prediction, "confidence": round(random.uniform(80, 99), 2)}

if __name__ == "__main__":
    app.run(debug=True)
