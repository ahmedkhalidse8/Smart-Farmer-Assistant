# Smart Farmer Assistant

Smart Farmer Assistant is an AI-powered application designed to provide farmers with quick answers to agricultural questions and assist with farm-related tasks. It includes:

- A **trained T5 model** for natural language Q&A.
- A **DistilBERT model** for additional NLP tasks.
- A **demo interface** with voice and camera support.

## Project Structure

app/ # Front-end interface files and icons
models/ # Pretrained and fine-tuned models
training/ # Training scripts and datasets
docs/ # Project documentation
requirements.txt # Python dependencies
.gitignore # Files/folders ignored by Git


## Features

- Question answering based on agricultural knowledge.
- Voice input and camera support.
- Easy to train and fine-tune models.

## Installation

```bash
pip install -r requirements.txt

Usage

Run the demo:

python app/demo.py

---

## **3️⃣ `docs/model_details.md`**  
Explain your **model files, architectures, and training dataset**. Save in **`docs/`**.  

```markdown
# Model Details

This project uses two main models:

## 1. T5 Model
- **Type:** Text-to-Text Transfer Transformer (T5-small)
- **Purpose:** Generate answers to user questions.
- **Files:** 
  - `training/train_t5.py`
  - `models/distilbert/model.safetensors` (weights)
  - `models/distilbert/tokenizer.json` and `vocab.txt`

## 2. DistilBERT Model
- **Type:** DistilBERT (lightweight BERT)
- **Purpose:** Handles feature extraction and additional NLP tasks.
- **Files:**
  - `models/distilbert/config.json`
  - `models/distilbert/model.safetensors`
  - `models/distilbert/tokenizer.json`

## Training Dataset
- **File:** `training/AgroQAData.json`
- Contains 3,000+ examples of agricultural Q&A.

## Notes
- Model weights are saved in `.safetensors` and `.h5` formats.
- Fine-tuning is done using Hugging Face `transformers` library.
