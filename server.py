from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detection")

@app.route("/emotionDetector")
def sent_analyzer():
    # Retrieve the text to analyze from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')
    # Pass the text to the sentiment_analyzer function and store the response
    emotions = emotion_detector(text_to_analyze)
    # Return a formatted string with the sentiment label and score
    result_message = (
    f"For the given statement, the system response is "
    f"'anger': {emotions['anger']}, 'disgust': {emotions['disgust']}, "
    f"'fear': {emotions['fear']}, 'joy': {emotions['joy']} and "
    f"'sadness': {emotions['sadness']}. The dominant emotion is {emotions['dominant_emotion']}.")
    return result_message

@app.route("/")
def render_index_page():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

