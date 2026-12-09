import os

import joblib
import numpy as np
import pandas as pd
from flask import Flask, jsonify, request
from sklearn.linear_model import LinearRegression

app = Flask(__name__)
MODEL_PATH = os.environ.get("MODEL_PATH", "model.joblib")


def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    model = LinearRegression()
    model.fit(np.array([[0], [1], [2]]), np.array([0, 1, 2]))
    return model


@app.route("/predict", methods=["POST"])
def predict():
    df = pd.DataFrame(request.get_json())
    preds = load_model().predict(np.asarray(df[["x"]]))
    return jsonify(preds.tolist())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
