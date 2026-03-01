from flask import Flask, render_template, request
import pickle
import csv
import os
from datetime import datetime
from spam_words import SPAM_WORDS, get_reasons

app = Flask(__name__)

# Load saved model and vectorizer
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

# History file
HISTORY_FILE = 'history.csv'

# Create history file if not exists
if not os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Email Preview', 'Result', 'Confidence', 'Time'])

def highlight_spam_words(email_text):
    for word in SPAM_WORDS:
        if word.lower() in email_text.lower():
            email_text = email_text.replace(
                word, f'<span class="highlight">{word}</span>')
    return email_text

def save_history(email, result, confidence):
    with open(HISTORY_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            email[:50],
            result,
            confidence,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

def get_history():
    history = []
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            reader = csv.reader(f)
            next(reader)  # skip header
            for row in reader:
                history.append(row)
    return history[-10:]  # return last 10 records

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    confidence = None
    highlighted_email = None
    reasons = []
    history = get_history()

    if request.method == 'POST':
        email_text = request.form['email']

        # Predict
        email_vec = vectorizer.transform([email_text])
        prediction = model.predict(email_vec)[0]
        probability = model.predict_proba(email_vec)[0]

        # Result
        if prediction == 1:
            result = "SPAM"
            confidence = round(probability[1] * 100, 2)
        else:
            result = "NOT SPAM"
            confidence = round(probability[0] * 100, 2)

        # Highlight spam words
        highlighted_email = highlight_spam_words(email_text)

        # Get reasons
        reasons = get_reasons(email_text)

        # Save to history
        save_history(email_text, result, confidence)

        # Refresh history
        history = get_history()

    return render_template('index.html',
                           result=result,
                           confidence=confidence,
                           highlighted_email=highlighted_email,
                           reasons=reasons,
                           history=history)

if __name__ == '__main__':
    app.run(debug=True)