import streamlit as st
import pandas as pd
from textblob import TextBlob

# Load the dataset
df = pd.read_csv('processed_reviews.csv')

# Function to get sentiment
def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        return 'Positive'
    elif polarity < 0:
        return 'Negative'
    else:
        return 'Neutral'

# ---- Custom CSS ----
st.markdown("""
    <style>
        .title { 
            font-size: 36px; 
            font-weight: 700; 
            color: #4CAF50; 
            text-align: center; 
        }
        .subtitle {
            font-size: 20px; 
            color: #555; 
            text-align: center;
        }
        .card {
            padding: 20px;
            background-color: #f8f9fa;
            border-radius: 12px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.05);
        }
    </style>
""", unsafe_allow_html=True)

# ---- Title Section ----
st.markdown('<p class="title">📊 Sentiment Analysis Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Analyze product reviews using TextBlob sentiment scoring</p>', unsafe_allow_html=True)
st.write("")

# ---- Dataset Preview ----
st.subheader("🔍 Dataset Overview")
with st.expander("Click to view dataset"):
    st.dataframe(df.head())

# ---- Sentiment Distribution ----
st.subheader("📈 Sentiment Distribution")

sentiment_counts = df['Sentiment'].value_counts()

col1, col2, col3 = st.columns(3)
col1.metric("😊 Positive", sentiment_counts.get("Positive", 0))
col2.metric("😐 Neutral", sentiment_counts.get("Neutral", 0))
col3.metric("😡 Negative", sentiment_counts.get("Negative", 0))

st.bar_chart(sentiment_counts)

# ---- Live Sentiment Analyzer ----
st.subheader("📝 Try Your Own Review")

with st.container():
    user_review = st.text_area("Enter a product review:", "", placeholder="Enter your review")

    if st.button("Analyze Sentiment"):
        result = get_sentiment(user_review)

        if result == "Positive":
            st.success(f"😊 Sentiment: **{result}**")
        elif result == "Negative":
            st.error(f"😡 Sentiment: **{result}**")
        else:
            st.warning(f"😐 Sentiment: **{result}**")
