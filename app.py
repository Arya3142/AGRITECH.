from flask import Flask, jsonify, render_template
import pickle

app = Flask(__name__)

# Load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict")
def predict():
    # Example input:
    # day, month, year, prev_price
    future = [[15, 3, 2026, 2000]]

    result = model.predict(future)

    return jsonify({
        "predicted_price": float(result[0])
    })

if __name__ == "__main__":
    app.run(debug=True)