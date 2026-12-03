import pickle
from pathlib import Path

import pandas as pd
from flask import Flask, render_template, request

from features import extract_features

BASE = Path(__file__).parent
with open(BASE / "model.pkl", "rb") as f:
    bundle = pickle.load(f)
MODEL, FEATURES = bundle["model"], bundle["features"]

LABELS = {0: "Weak", 1: "Medium", 2: "Strong"}
app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        pw = request.form.get("password", "")
        if not pw:
            error = "Please enter a password."
        elif len(pw) > 128:
            error = "Password is too long (max 128 characters)."
        else:
            feats = extract_features(pw)                       # steps 1-2: take password, extract features
            row = pd.DataFrame([feats])[FEATURES]
            pred = int(MODEL.predict(row)[0])                  # steps 3-4: send to .pkl model, get result
            result = {                                         # step 5: display result
                "label": LABELS[pred],
                "css": LABELS[pred].lower(),
                "features": {
                    "Length": feats["length"],
                    "Uppercase": feats["n_upper"],
                    "Lowercase": feats["n_lower"],
                    "Numeric": feats["n_digit"],
                    "Special": feats["n_special"],
                },
            }
    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)
