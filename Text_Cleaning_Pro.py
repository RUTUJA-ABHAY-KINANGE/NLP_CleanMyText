# Let users enter text and choose cleaning options via checkboxes in Streamlit

import streamlit as st              # Streamlit library to create web applications using Python
import string                       # Built-in library that contains punctuation symbols
from nltk.corpus import stopwords   # Used to get common stopwords like is, am, the, and
from nltk.tokenize import word_tokenize  # Used to split text into words (tokens)
import nltk                         # Main NLTK library for NLP tasks

# Download required NLTK resources (run once, then you can comment them)
# nltk.download('punkt')            # Needed for word tokenization
# nltk.download('punkt_tab')        # Needed internally by tokenizer
# nltk.download('stopwords')        # Needed to remove stopwords

st.title("🧹 Clean My Text")        # Displays the title of the web app

text = st.text_area("Enter your text:")  
# Creates a text box where the user can enter input text

lower = st.checkbox("Convert to lowercase")  
# Checkbox to decide whether to convert text to lowercase

remove_punct = st.checkbox("Remove punctuation")  
# Checkbox to decide whether punctuation symbols should be removed

remove_num = st.checkbox("Remove numbers")  
# Checkbox to decide whether numbers should be removed from text

remove_stop = st.checkbox("Remove stopwords")  
# Checkbox to decide whether common words like 'is', 'the' should be removed

if st.button("Clean Text"):  
    # Code inside this block runs only when the button is clicked

    result = text  
    # Store the original text in a variable for step-by-step cleaning

    if lower:  
        result = result.lower()  
        # Converts all characters to lowercase for uniformity

    if remove_punct:  
        result = ''.join([ch for ch in result if ch not in string.punctuation])  
        # Removes punctuation symbols like !, ?, ., ,

    if remove_num:  
        result = ''.join([ch for ch in result if not ch.isdigit()])  
        # Removes numbers like 1, 2, 3 from the text

    if remove_stop:  
        words = word_tokenize(result)  
        # Splits the text into individual words

        result = ' '.join([word for word in words if word not in stopwords.words('english')])  
        # Removes stopwords and joins the remaining words back into a sentence

    st.subheader("Cleaned Text:")  
    # Displays a subheading for the output section

    st.write(result)  
    # Displays the final cleaned text on the web app
