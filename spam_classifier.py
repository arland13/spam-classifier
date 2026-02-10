import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv(
    "data\\spam.csv",
    sep = ":",
    header=None,
    names=["label", "message"],
    encoding="latin-1"
)

df['label_num'] = df['label'].map({'ham': 0, 'spam': 1})
X = df['message']
y = df['label_num']

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words='english'
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

model = MultinomialNB(alpha=0.5)
model.fit(X_train_tfidf, y_train)

def evaluation(y_test):
    y_pred = model.predict(X_test_tfidf)
    return {
        'accuracy_score' : f"Accuracy: {accuracy_score(y_test, y_pred)}",
        'confusion_matrix' : confusion_matrix(y_test, y_pred),
        'classification_report' : classification_report(y_test, y_pred)
    }

def vectorize_word_array(text):
    # 1. wrap text in a list (single sample)
    text_vec = vectorizer.transform([text])

    # 2. predict
    pred = model.predict(text_vec)

    return pred    