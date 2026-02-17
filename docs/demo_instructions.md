# Demo Instructions

## Requirements

- Python 3.11+
- Install dependencies:
pip install -r requirements.txt


- Ensure the following folders exist:
- `t5-agroqa-model/`
- `models/`
- `app/`

---

## Run the Application

From project root:

```bash
python app/demo.py
Demo Features
1. Text Input
Type a question and press "Enter" to get an answer.

2. Voice Input
Click the "Speak" button and ask a question verbally.

(Note: Voice input uses Google Speech Recognition and requires internet connection.)

3. Image Upload
Upload a crop image to classify it using the trained MobileNet model.

Notes
T5 model inference runs locally.

No external AI API is used for generating answers.

Image classification also runs locally.

