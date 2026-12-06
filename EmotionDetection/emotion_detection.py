"""Module for performing emotion analysis using the Watson NLP API."""

import json
import requests


def emotion_detector(text_to_analyze):
    """Analyze the emotion of the given text and return its label and score."""
    # Define the URL for the sentiment analysis API
    url = (
        'https://sn-watson-emotion.labs.skills.network/v1/'
        'watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )

    # Create the payload with the text to be analyzed
    myobj = {"raw_document": {"text": text_to_analyze}}

    # Set the headers with the required model ID for the API
    header = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    # Make a POST request to the API with the payload, headers, and timeout
    response = requests.post(url, json=myobj, headers=header, timeout=10)

    # If the response status code is 200, extract the label and score from the response
    if response.status_code == 200:
        # Parse the response from the API
        formatted_response = json.loads(response.text)
        scores = formatted_response["emotionPredictions"][0]["emotion"]

        dominant_emotion = max(scores, key=scores.get)

        return {
                 "anger": scores["anger"],
                 "disgust": scores["disgust"],
                 "fear": scores["fear"],
                 "joy": scores["joy"],
                 "sadness": scores["sadness"],
                 "dominant_emotion": dominant_emotion,
        }
    # If the response status code is 400, extract the label and score from the response
    elif response.status_code == 400:
        # Parse the response from the API
 
        return {
                 "anger": None,
                 "disgust": None,
                 "fear": None,
                 "joy": None,
                 "sadness": None,
                 "dominant_emotion": None,
        }