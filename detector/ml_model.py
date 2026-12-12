import os
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'scam_model.pkl')


# Sample training dataset
messages = [
    "Send your OTP to claim your prize",
    "Your bank account is blocked verify now",
    "Congratulations you won a lottery",
    "Click here to get free money",
    "Send your password immediately",
    "Urgent send money now",
    "আপনার ওটিপি পাঠান",
    "আপনি লটারি জিতেছেন",
    "পুরস্কার পেতে পিন দিন",
    "বিকাশে টাকা পাঠান এখনই",
    "আপনার একাউন্ট বন্ধ হবে",
    "জরুরি ভিত্তিতে তথ্য দিন",

    "Hello how are you",
    "I will meet you tomorrow",
    "Your class starts at 10 AM",
    "Thank you for your help",
    "Please send me the assignment",
    "The meeting is postponed",
    "আমি ভালো আছি",
    "কাল তোমার সাথে দেখা হবে",
    "আজ আমাদের ক্লাস আছে",
    "ধন্যবাদ তোমাকে",
    "আমি বাসায় যাচ্ছি",
    "আগামীকাল পরীক্ষা হবে"
]

labels = [
    "Scam", "Scam", "Scam", "Scam",
    "Scam", "Scam", "Scam", "Scam",
    "Scam", "Scam", "Scam", "Scam",

    "Legitimate", "Legitimate", "Legitimate",
    "Legitimate", "Legitimate", "Legitimate",
    "Legitimate", "Legitimate", "Legitimate",
    "Legitimate", "Legitimate", "Legitimate"
]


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
