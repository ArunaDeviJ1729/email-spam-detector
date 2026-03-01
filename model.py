import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

# Step 1 - Load Dataset
df = pd.read_csv('spam.csv', encoding='latin-1')
print("Dataset Loaded")
print(df.head())

# Step 2 - Keep only useful columns
df = df[['v1', 'v2']]
df.columns = ['label', 'message']
print("\nShape:", df.shape)

# Step 3 - Convert spam/ham to numbers
df['label'] = df['label'].map({'ham': 0, 'spam': 1})

# Step 4 - Split data
X_train, X_test, y_train, y_test = train_test_split(
    df['message'], df['label'], test_size=0.2, random_state=42)

# Step 5 - Convert text to numbers
vectorizer = CountVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Step 6 - Train the model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Step 7 - Check accuracy
predictions = model.predict(X_test_vec)
accuracy = accuracy_score(y_test, predictions)
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

# Step 8 - Save model and vectorizer
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('vectorizer.pkl', 'wb') as f:
    pickle.dump(vectorizer, f)

print("\nModel Saved Successfully")

