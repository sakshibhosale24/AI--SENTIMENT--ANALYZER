from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

print("AI SENTIMENT ANALYZER")
print("---------------------")

text = input("Enter your sentence: ")

analyzer = SentimentIntensityAnalyzer()

result = analyzer.polarity_scores(text)

score = result["compound"]

print("Sentiment Score:", score)

if score >= 0.05:
    print("Sentiment: Positive 😊")

elif score <= -0.05:
    print("Sentiment: Negative 😞")

else:
    print("Sentiment: Neutral 😐")