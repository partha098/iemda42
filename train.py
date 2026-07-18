import pandas as pd
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Download NLTK stopwords (run once)
nltk.download('stopwords')

# -------------------------------
# Load Dataset
# -------------------------------
df = pd.read_csv("spam.csv")

print(df.head())
print(df.info())

# -------------------------------
# Text Cleaning
# -------------------------------
ps = PorterStemmer()
stop_words = set(stopwords.words("english"))

def clean_text(text):
    text = str(text).lower()

    # Remove punctuation and numbers
    text = re.sub(r'[^a-zA-Z]', ' ', text)

    words = text.split()

    words = [ps.stem(word) for word in words if word not in stop_words]

    return " ".join(words)

df["clean_message"] = df["message"].apply(clean_text)

# -------------------------------
# Convert Labels
# ham = 0
# spam = 1
# -------------------------------
df["label"] = df["label"].map({
    "ham": 0,
    "spam": 1
})

# -------------------------------
# Feature Extraction
# -------------------------------
vectorizer = TfidfVectorizer(max_features=5000)

X = vectorizer.fit_transform(df["clean_message"])

y = df["label"]

# -------------------------------
# Train/Test Split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# -------------------------------
# Train Model
# -------------------------------
model = MultinomialNB()

model.fit(X_train, y_train)

# -------------------------------
# Prediction
# -------------------------------
y_pred = model.predict(X_test)

# -------------------------------
# Evaluation
# -------------------------------
print("\nAccuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix")
print(confusion_matrix(y_test, y_pred))

# -------------------------------
# Predict New Email
# -------------------------------
while True:

    email = input("\nEnter Email (type 'exit' to quit): ")

    if email.lower() == "exit":
        break

    email_clean = clean_text(email)

    email_vector = vectorizer.transform([email_clean])

    prediction = model.predict(email_vector)

    if prediction[0] == 1:
        print("Spam Email")
    else:
        print("Not Spam")