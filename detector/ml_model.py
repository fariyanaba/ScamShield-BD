import os
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

from .dataset import DATASET


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'scam_model_v2.pkl')
MODEL_PATH = os.path.join(BASE_DIR, 'scam_model_v3.pkl')


messages = [item[0] for item in DATASET]
labels = [item[1] for item in DATASET]


def train_model():

    model = Pipeline([
        ('tfidf', TfidfVectorizer(
            analyzer='char',
            ngram_range=(2, 5)
        )),
        ('classifier', MultinomialNB())
    ])

    model.fit(messages, labels)

    joblib.dump(model, MODEL_PATH)

    return model


def predict_scam(message):

    if not message or not message.strip():
        return "Legitimate", 0.0

    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        model = train_model()

    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]
    confidence = max(probabilities) * 100

    return prediction, round(confidence, 2)
