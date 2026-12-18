import streamlit as st
from collections import defaultdict, Counter

st.title("Next Word Prediction Using NLP")

st.write("Predict the next word for multiple sentences.")

# Training Dataset
data = [
    "I love python programming",
    "I love machine learning",
    "I love artificial intelligence",
    "Python is a programming language",
    "Python is easy to learn",
    "Machine learning is interesting",
    "Artificial intelligence is growing",
    "I am learning python",
    "I am learning machine learning",
    "I want to become a developer",
    "I want to learn python",
    "Data science is interesting"
]

# Create Bigram Model
model = defaultdict(Counter)

for sentence in data:
    words = sentence.lower().split()

    for i in range(len(words) - 1):
        current_word = words[i]
        next_word = words[i + 1]

        model[current_word][next_word] += 1


# Prediction Function
def predict_next_word(sentence):

    words = sentence.lower().split()

    if not words:
        return "Please enter a sentence"

    last_word = words[-1]

    if last_word in model:
        prediction = model[last_word].most_common(1)[0][0]
        return prediction

    return "No prediction available"


# Multiple Sentence Input
user_input = st.text_area(
    "Enter Multiple Sentences (One sentence per line):"
)

if st.button("Predict Next Words"):

    sentences = user_input.strip().split("\n")

    st.subheader("Prediction Results")

    for i, sentence in enumerate(sentences):

        if sentence.strip():

            prediction = predict_next_word(sentence)

            st.write(
                f"{i+1}. {sentence} → {prediction}"
            )