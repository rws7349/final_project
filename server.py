''' Executing this function initiates the application of sentiment
    analysis to be executed over the Flask channel and deployed on
    localhost:5000.
'''
import json
# Import Flask, render_template, request from the flask pramework package :
from flask import Flask, render_template, request
# Import the emotion_dector function from the package created:
from EmotionDetection.emotion_detection import emotion_detector

#Initiate the flask app :
app = Flask("Emotion Detector")


''' This code receives the text from the HTML interface and 
        runs emotion dection over it using emotion_dector()
        function. The output returned shows the label and its confidence 
        score for the provided text.
'''
@app.route("/emotionDetector")

def sent_analyzer():
    ''' This function initiates the rendering of the main application
        page over the Flask channel
    '''
     # Retrieve the text to analyze from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')
    # Pass the text to the sentiment_analyzer function and store the response
    response = emotion_detector(text_to_analyze)
    # Extract the label and score from the response
    # Parse the response from the API
    formatted_response = emotion_detector(text_to_analyze)

    anger = formatted_response["anger"]
    disgust = formatted_response["disgust"]
    fear = formatted_response["fear"]
    joy = formatted_response["joy"]
    sadness = formatted_response["sadness"]
    dominant_emotion = formatted_response["dominant_emotion"]

   # Check if the label is None, indicating an error or invalid input
    if dominant_emotion is None:
        return "Invalid input! Try again."

    # Return a formatted string with the sentiment label and score
    return (
        f"For the given statement, the system response is "
        f"'anger':{anger}, 'disgust':{disgust},'fear':{fear},'joy':{joy}, and 'sadness':{sadness}. "
        f"The dominant emotion is <strong>{dominant_emotion}<strong>."
    )

@app.route("/")
def render_index_page():
    ''' This functions executes the flask app and deploys it on localhost:5000
    '''
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)