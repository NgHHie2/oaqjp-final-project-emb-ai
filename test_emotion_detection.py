"""Offline tests for emotion scoring and Flask error handling."""
import unittest
from unittest.mock import Mock, patch

from EmotionDetection import emotion_detector
from EmotionDetection.emotion_detection import EMOTIONS
from server import INVALID_TEXT, app


class EmotionDetectionTests(unittest.TestCase):
    """Exercise the package against representative Watson responses."""

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_five_dominant_emotions(self, post):
        """Classify each representative fixture and preserve all five scores."""
        examples = {
            "joy": "I am glad this happened",
            "anger": "I am really mad about this",
            "disgust": "I feel disgusted just hearing about this",
            "sadness": "I am so sad about this",
            "fear": "I am really afraid that this will happen",
        }
        for dominant, sentence in examples.items():
            with self.subTest(emotion=dominant):
                scores = dict.fromkeys(EMOTIONS, 0.1)
                scores[dominant] = 0.9
                post.return_value = Mock(status_code=200)
                post.return_value.json.return_value = {
                    "emotionPredictions": [{"emotion": scores}]
                }
                result = emotion_detector(sentence)
                self.assertEqual(result, {**scores, "dominant_emotion": dominant})
                self.assertEqual(
                    post.call_args.kwargs["json"], {"raw_document": {"text": sentence}}
                )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_watson_400(self, post):
        """Represent rejected input with empty scores."""
        post.return_value.status_code = 400
        self.assertEqual(
            emotion_detector(""), dict.fromkeys((*EMOTIONS, "dominant_emotion"))
        )

    def test_blank_input(self):
        """Reject whitespace without contacting Watson."""
        response = app.test_client().get("/emotionDetector", query_string={"textToAnalyze": " "})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_data(as_text=True), INVALID_TEXT)


if __name__ == "__main__":
    unittest.main()

