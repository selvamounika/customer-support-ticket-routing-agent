def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity < -0.3:
        return "Frustrated"
    elif polarity > 0.3:
        return "Satisfied"
    else:
        return "Neutral"
FAQ = {
    "payment":"Please verify your card details and retry.",
    "export":"Large exports may fail above 100MB.",
    "login":"Try resetting your password."
}