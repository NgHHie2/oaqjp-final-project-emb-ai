"""Flask interface for the Watson NLP emotion detector."""
from flask import Flask, render_template, request
from requests import RequestException

from EmotionDetection import emotion_detector

app = Flask(__name__)
INVALID_TEXT = "Invalid text! Please try again!"


@app.get("/")
def render_index_page():
    """Serve the emotion detection form."""
    return render_template("index.html")


@app.get("/emotionDetector")
def detect_emotion():
    """Analyze the submitted text and describe the result."""
    text = request.args.get("textToAnalyze", "").strip()
    if not text:
        return INVALID_TEXT, 400

    try:
        result = emotion_detector(text)
    except (RequestException, KeyError, IndexError, ValueError):
        return "Emotion analysis is temporarily unavailable.", 502

    dominant = result["dominant_emotion"]
    if dominant is None:
        return INVALID_TEXT, 400

    scores = ", ".join(
        f"'{emotion}': {score}" for emotion, score in result.items()
        if emotion != "dominant_emotion"
    )
    return (f"For the given statement, the system response is {scores}. "
            f"The dominant emotion is {dominant}.")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
