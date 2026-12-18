# Final project

A Flask application for analyzing English text with IBM Watson NLP. It reports anger, disgust, fear, joy, sadness, and the dominant emotion.

Install the runtime dependencies with `python -m pip install -r requirements.txt`, then run `python server.py` and open http://127.0.0.1:5000.

Run the offline tests with `python -m unittest -v`. They use mocked Watson responses. Live emotion scores require access to the course's Watson endpoint.

