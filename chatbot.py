
import json
import re
import nltk

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download required NLTK data
nltk.download("punkt", quiet=True)

# Load FAQ questions and answers
with open("faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

# Clean and preprocess text
def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    tokens = nltk.word_tokenize(text)
    return " ".join(tokens)

# Prepare FAQ questions
questions = [preprocess(faq["question"]) for faq in faqs]
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(questions)

# Find the best matching answer
def get_answer(user_question):
    cleaned_question = preprocess(user_question)
    user_vector = vectorizer.transform([cleaned_question])

    similarities = cosine_similarity(user_vector, faq_vectors)[0]
    best_match = similarities.argmax()
    score = similarities[best_match]

    if score < 0.15:
        return "Sorry, I couldn't understand your question. Please try asking differently."

    return faqs[best_match]["answer"]
