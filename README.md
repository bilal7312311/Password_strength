# Password Strength Classifier

A machine learning model that classifies a password as **Weak**, **Medium** or **Strong**,
with a Flask + HTML/CSS web frontend.

## Project structure

```
colab/pipeline.py      Data cleaning, feature extraction, model comparison and training (run in Google Colab)
colab/*.ipynb          Colab notebook (download from Colab: File > Download > .ipynb)
model.pkl              Trained Decision Tree model (pickle file)
features.py            Feature extraction used by the web app (same as in training)
app.py                 Flask backend: loads model.pkl and serves the form
templates/index.html   Frontend page
static/style.css       Styling
screenshots/           Screenshots of the working frontend
```

## How it works

1. The user enters a password in the form.
2. `features.py` extracts: length, uppercase, lowercase, numeric and special-character counts (plus ratios, unique characters, entropy, etc.).
3. The features are sent to the trained model loaded from `model.pkl`.
4. The predicted class (0 = Weak, 1 = Medium, 2 = Strong) is shown on the page.

## Run the web app locally

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Re-train the model (Google Colab)

Upload `archive.zip` (Kaggle dataset) and `colab/pipeline.py` to `/content`, then:

```python
!unzip -o archive.zip
!python pipeline.py
```

## Results

| Item | Value |
|---|---|
| Rows after cleaning | 669,269 |
| Selected model | Decision Tree (max depth 12) |
| Test accuracy | 100% (133,854 test passwords) |

Note: in this dataset the strength label depends only on password length
(<= 7 weak, 8-13 medium, >= 14 strong), so the model reproduces that rule exactly.
