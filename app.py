
from flask import Flask, render_template, request

app = Flask(__name__)
history = []

def analyze_sentiment(text):
    text = text.lower()
    negative = ['stress','tired','anxiety','sad','depressed','angry','worried','burnout','pressure']
    positive = ['happy','good','great','relaxed','excited','calm','confident','motivated']

    score = 50
    for w in negative:
        if w in text:
            score += 8
    for w in positive:
        if w in text:
            score -= 8

    score = max(0, min(100, score))

    if score >= 70:
        level = "High Stress"
        advice = "Take a break, breathe deeply, and talk to someone you trust."
    elif score >= 40:
        level = "Moderate Stress"
        advice = "Try short walks, organize tasks, and rest well."
    else:
        level = "Low Stress"
        advice = "Great! Maintain your routine and keep a positive mindset."

    history.append(score)
    return level, score, advice

@app.route("/", methods=["GET","POST"])
def index():
    sentiment = score = advice = None
    if request.method == "POST":
        text = request.form["text"]
        sentiment, score, advice = analyze_sentiment(text)
    return render_template("index.html", sentiment=sentiment, score=score, advice=advice, history=history)

if __name__ == "__main__":
    app.run(debug=True)
