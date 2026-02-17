# T5 Model Summary

## Architecture

- Model: T5-small (fine-tuned)
- Encoder layers: 6
- Decoder layers: 6
- Hidden size: 512
- Attention heads: 8
- Vocabulary size: 32,128

---

## Dataset

- File: `training/AgroQAData.json`
- Format: JSON
- Structure:
  {
    "text": "crop name",
    "question": "user question",
    "answer": "correct answer"
  }

- Total examples: ~3,000

---

## Training Configuration

- Script: `training/train_t5.py`
- Optimizer: AdamW
- Learning rate: 3e-4
- Epochs: 1 (configurable)
- Evaluation: ROUGE metric
- Device: CPU (as used in training logs)

---

## Output

After training, the model is saved in:

t5-agroqa-model/


This folder contains:
- model.safetensors
- config.json
- tokenizer files
- training_args.bin

The model is used in `app/demo.py` for local inference.