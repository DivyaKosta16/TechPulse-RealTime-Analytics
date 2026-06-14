from io import BytesIO  
from collections import Counter 

from agents.report_agent import generate_report
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

from data_agent import fetch_market_news
from agents.prediction_agent import predict_market

st.title("TechPulse")

st.caption("Real-Time Technology Intelligence & Trend Analysis Platform")

topic = st.text_input("Enter Technology Topic")


st.subheader("Compare Technologies")

compare_topics = st.text_input(
    "Enter topics separated by comma",
    "AI,Tesla,Bitcoin"
)

st.subheader("Technology Comparison")

topics_list = [t.strip() for t in compare_topics.split(",")]

comparison_data = [] 

for tech in topics_list:
        comparison_data.append({
        "Technology": tech,
        "Status": "Analysis Available"
    })

comparison_df = pd.DataFrame(comparison_data)

st.dataframe(comparison_df)

if st.button("Analyze Market"):

    news_df = fetch_market_news(topic)

    st.write(news_df)

    if news_df.empty:

        st.warning("No news found")

    else:

        st.subheader("Live Market News")

        st.header("🌐 Real-Time News API Integration")

        st.success("Live news fetched from NewsData.io API")

        st.info("Source: NewsData.io | Real-Time Technology News Feed")

        st.dataframe(
           news_df[["Title", "Source", "Published"]]
   )

        st.subheader("News Links")

        for i, row in news_df.iterrows():
            st.markdown(f"🔗 [{row['Title']}]({row['URL']})")  


        sentiments = []

        for title in news_df["Title"]:

            analysis = TextBlob(str(title))

            sentiments.append(analysis.sentiment.polarity)

        news_df["Sentiment"] = sentiments

        positive = len([s for s in sentiments if s > 0])
        negative = len([s for s in sentiments if s < 0])
        neutral = len([s for s in sentiments if s == 0])

        st.subheader("Sentiment Summary")

        st.subheader("Sentiment Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric("Positive News", positive)
        col2.metric("Negative News", negative)
        col3.metric("Neutral News", neutral)

        fig, ax = plt.subplots()

        categories = ["Positive", "Negative", "Neutral"]
        counts = [positive, negative, neutral]

        ax.bar(categories, counts)

        ax.set_xlabel("Sentiment Type")
        ax.set_ylabel("Number of News")
        ax.set_title("Sentiment Distribution")

        st.pyplot(fig)

        max_index = sentiments.index(max(sentiments))
        min_index = sentiments.index(min(sentiments))   

        st.subheader("Top News Analysis")

        st.write("Most Positive News:")
        st.success(news_df.iloc[max_index]["Title"])

        st.write("Most Negative News:")
        st.error(news_df.iloc[min_index]["Title"])

        st.subheader("Trending Keywords")

        st.subheader("News Source Analysis")

        source_counts = news_df["Source"].value_counts()

        st.bar_chart(source_counts)

        all_titles = " ".join(news_df["Title"].astype(str))

        words = all_titles.split()

        stop_words = [
            "the", "and", "for", "with", "from",
            "this", "that", "will", "have", "has",
            "are", "was", "were", "about", "into"
        ]

        tech_keywords = [
            "AI", "OpenAI", "NVIDIA", "Tesla", "Microsoft",
            "Google", "Apple", "Amazon", "Meta",
            "ChatGPT", "Gemini", "Bitcoin", "AMD",
            "Intel", "Samsung"
        ]

        filtered_words = []

        for word in words:
            clean_word = word.strip(".,!?():;\"'")

            if clean_word in tech_keywords:
                filtered_words.append(clean_word)

        keyword_counts = Counter(filtered_words)

        top_keywords = keyword_counts.most_common(5)

        for keyword, count in top_keywords:
            st.write(f"🔥 {keyword} ({count})")

        prediction = predict_market(sentiments)
        avg_sentiment = sum(sentiments) / len(sentiments)

        confidence = round(abs(avg_sentiment) * 100, 2)

        st.subheader("Confidence Score")

        st.progress(int(confidence))
        st.write(f"Confidence: {confidence}%")

        st.subheader("Market Prediction")
        st.success(prediction)
        st.subheader("AI Recommendation")
        st.subheader("AI Recommendation")

        if confidence >= 60 and prediction == "Positive":
            st.success("🟢 BUY")
            st.write("Reason: Positive sentiment is strong.")

        elif confidence >= 60 and prediction == "Negative":
            st.error("🔴 SELL")
            st.write("Reason: Negative sentiment is strong.")

        else:
            st.warning("🟡 HOLD")
        st.write("Reason: Market sentiment is mixed.")  

        st.subheader("Technology Risk Meter")

        if confidence >= 70 and prediction == "Positive":
           st.success("🟢 Low Risk")

        elif confidence >= 50:
             st.warning("🟡 Medium Risk")

        else:
           st.error("🔴 High Risk") 

           
        report = generate_report(
            topic,
            len(news_df),
            prediction,
            positive,
            negative,
            neutral,
            confidence
        )
        st.code(report)

        st.subheader("Market Report")
        st.write(report) 

        pdf_data = BytesIO()

        pdf_data.write(report.encode())

        pdf_data.seek(0)

        print(report)
        st.download_button(
            "📥 Download Report",
            report,
            file_name="TechPulse_Report.txt"
       )
        

        st.subheader("Search History")

        history_df = pd.read_csv("history.csv")  

        st.subheader("Search Analytics Dashboard")

        title_text = " ".join(history_df["Topic"].astype(str))

        search_keywords = [
            "AI", "Cybersecurity", "Cloud",
            "Blockchain", "OpenAI",
            "NVIDIA", "Tesla", "Microsoft"
        ]

        search_count = {}

        for keyword in search_keywords:
            search_count[keyword] = title_text.lower().count(keyword.lower())

        search_df = pd.DataFrame(
            list(search_count.items()),
            columns=["Technology", "Count"]
        )


        st.subheader("Historical Sentiment Trend")

        fig3, ax3 = plt.subplots()

        history_df["Sentiment"] = pd.to_numeric(
            history_df["Sentiment"],
            errors="coerce"
        )    

        ax3.plot(history_df["Sentiment"])

        ax3.set_xlabel("News Records")

        ax3.set_ylabel("Sentiment Score")

        st.pyplot(fig3)

        st.subheader("Sentiment Analysis")

        fig, ax = plt.subplots()

        ax.plot(sentiments)

        ax.set_xlabel("News Number")
        ax.set_ylabel("Sentiment Score")

        st.pyplot(fig)

        news_df.to_csv(
            "history.csv",
            mode="a",
            index=False
    )
