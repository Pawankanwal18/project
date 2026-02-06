import pandas as pd
import urllib.request
import zipfile
import os
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, precision_score, f1_score

# Load the dataset
if os.path.exists("SMSSpamCollection"):
    data = pd.read_csv("SMSSpamCollection", sep='\t', header=None, names=['label', 'message'])
else:
    # Download the dataset
    try:
        url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip"
        filename = "smsspamcollection.zip"
        urllib.request.urlretrieve(url, filename)

        # Extract the zip file
        with zipfile.ZipFile(filename, 'r') as zip_ref:
            zip_ref.extractall(".")

        # Remove the zip file after extraction
        os.remove(filename)

        data = pd.read_csv("SMSSpamCollection", sep='\t', header=None, names=['label', 'message'])
    except Exception as e:
        print(f"Error downloading or extracting dataset: {e}")
        exit(1)

# Download NLTK data
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')

# Preprocess function
def preprocess(text):
    text = text.lower()
    tokens = word_tokenize(text)
    tokens = [word for word in tokens if word.isalnum()]
    stop_words = set(stopwords.words('english'))
    tokens = [word for word in tokens if word not in stop_words]
    return ' '.join(tokens)

# Apply preprocessing
data['processed'] = data['message'].apply(preprocess)

# Feature extraction using TF-IDF
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data['processed'])
y = data['label'].map({'ham': 0, 'spam': 1})

# Split into train/test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model (Naive Bayes)
model = MultinomialNB()
model.fit(X_train, y_train)

# Predict on test set
y_pred = model.predict(X_test)

# Evaluate performance
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print(f"Accuracy: {accuracy}")
print(f"Precision: {precision}")
print(f"F1 Score: {f1}")

# Interactive Spam Detection
print("\n" + "="*50)
print("SPAM DETECTOR - USER INTERACTIVE MODE")
print("="*50)
print("Enter messages to check if they are SPAM or HAM (legitimate)")
print("Type 'exit' or 'quit' to stop\n")

while True:
    user_message = input("Enter a message: ").strip()
    
    if user_message.lower() in ['exit', 'quit']:
        print("Exiting Spam Detector. Goodbye!")
        break
    
    if not user_message:
        print("Please enter a valid message.\n")
        continue
    
    # Preprocess the user message
    processed_message = preprocess(user_message)
    
    # Vectorize the message
    message_vector = vectorizer.transform([processed_message])
    
    # Make prediction
    prediction = model.predict(message_vector)[0]
    confidence = model.predict_proba(message_vector)[0]
    
    # Display result
    result = "SPAM ⚠️" if prediction == 1 else "HAM ✓ (Legitimate)"
    spam_confidence = confidence[1] * 100 if prediction == 1 else confidence[0] * 100
    
    print(f"\n📊 Result: {result}")
    print(f"   Confidence: {spam_confidence:.2f}%")
    print("-" * 50 + "\n")