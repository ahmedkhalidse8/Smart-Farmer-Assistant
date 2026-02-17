# Smart Farmer Assistant

Smart Farmer Assistant is an AI-powered application designed to provide farmers with quick answers to agricultural questions and assist with crop identification.

The system includes:

- A fine-tuned **T5 model** for agricultural Question & Answer.
- A **MobileNetV2 image classification model** for crop identification.
- A desktop demo interface built with Tkinter.
- Optional voice input using speech recognition.

---

## Project Structure

app/ # GUI application (demo.py, UI assets)
training/ # Dataset and training script
t5-agroqa-model/ # Fine-tuned T5 model (local inference)
models/ # Image classification model (.h5 file)
results/ # Training checkpoints
docs/ # Documentation files
requirements.txt # Python dependencies


---

## Features

- Agricultural Question Answering (T5 fine-tuned model)
- Crop image classification (MobileNetV2)
- Text input support
- Voice input support (Google Speech Recognition)
- Simple Tkinter-based GUI

---

## Installation

```bash
pip install -r requirements.txt
Running the Demo
python app/demo.py
Model Details
T5 model is fine-tuned on ~3,000 agricultural Q&A examples.

Image classifier uses a trained .h5 MobileNet model.

All inference is performed locally.

No external AI API is used for generating answers.


---

# ✅ 2️⃣ NEW `docs/model_details.md`

```markdown
# Model Details

This project uses two trained models:

---

## 1. T5 Question-Answering Model

- **Base Architecture:** T5-small
- **Framework:** Hugging Face Transformers
- **Fine-tuned on:** Agricultural Q&A dataset
- **Dataset file:** `training/AgroQAData.json`
- **Number of examples:** ~3,000
- **Saved model folder:** `t5-agroqa-model/`

### Training Script
- File: `training/train_t5.py`
- Framework: PyTorch + Transformers
- Evaluation metric: ROUGE
- Loss function: CrossEntropyLoss

### Inference
Loaded in:
app/demo.py


Model is loaded locally using:
T5ForConditionalGeneration.from_pretrained("t5-agroqa-model")


No external API is used for answer generation.

---

## 2. Image Classification Model

- **Architecture:** MobileNetV2
- **Framework:** TensorFlow / Keras
- **Saved as:** `.h5`
- **Location:** `models/model_20240815-153554.h5`
- **Purpose:** Crop classification from images


Dataset not included due to size. Contact author if required.