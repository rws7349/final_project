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
        label = formatted_response['documentEmotion']['label']
        score = formatted_response['documentEmotion']['score']
    # If the response status code is 500 or anything unexpected, set to None
    else:
        label = None
        score = None

    # Return the label and score in a dictionary
    return {'label': label, 'score': score}