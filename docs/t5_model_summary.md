# T5 Model Summary

## Model Architecture
- **Name:** T5-small
- **Type:** Text-to-Text Transfer Transformer
- **Layers:** 6 encoder layers, 6 decoder layers
- **Hidden size:** 512
- **Attention heads:** 8

## Training
- **Script:** `training/train_t5.py`
- **Dataset:** `training/AgroQAData.json`
- **Epochs:** As defined in the training script
- **Loss:** CrossEntropyLoss
- **Optimizer:** AdamW

## Output
- Saved in `models/distilbert/` as:
  - `model.safetensors` (weights)
  - `tokenizer.json`, `vocab.txt` (tokenizer files)
- Used in `app/demo.py` for inference.

## Notes
- Fine-tuned specifically on agricultural Q&A dataset.
- Can be further trained or extended with more data.
