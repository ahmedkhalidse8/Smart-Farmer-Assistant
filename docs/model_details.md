# Model Details

This project uses two main models:

## 1. T5 Model
- **Type:** Text-to-Text Transfer Transformer (T5-small)
- **Purpose:** Generate answers to user questions.
- **Files:** 
  - `training/train_t5.py` (training script)
  - `models/distilbert/model.safetensors` (model weights)
  - `models/distilbert/tokenizer.json` and `vocab.txt` (tokenizer files)

## 2. DistilBERT Model
- **Type:** DistilBERT (lightweight BERT)
- **Purpose:** Handles feature extraction and additional NLP tasks.
- **Files:**
  - `models/distilbert/config.json` (model configuration)
  - `models/distilbert/model.safetensors` (weights)
  - `models/distilbert/tokenizer.json` (tokenizer)

## Training Dataset
- **File:** `training/AgroQAData.json`
- Contains 3,000+ examples of agricultural Q&A.

## Notes
- Model weights are saved in `.safetensors` and `.h5` formats.
- Fine-tuning is done using Hugging Face `transformers` library.
- T5 is fine-tuned specifically on agricultural Q&A data, but can be extended.
