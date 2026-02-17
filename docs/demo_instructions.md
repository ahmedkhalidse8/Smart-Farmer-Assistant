# Demo Instructions

## Requirements
- Python 3.11+
- Packages: See `requirements.txt`
- Models must be present in `models/` folder.

## Run the Demo
1. Navigate to the project root:
```bash
cd D:\Project\Smart Farmer Assistant
Run the demo script:
python app/demo.py
Features in the demo:

Text input: Type a question and get an answer.

Voice input: Click the mic icon and speak your question.

Camera input: Take a picture (if required) and the model processes it.

Icons & UI: Camera and mic icons are in app/.

Notes

Ensure the models are downloaded and present in models/.

Use requirements.txt to install missing dependencies.

---

## **5️⃣ `docs/t5_model_summary.md`**  
Explain the **T5 model specifically**.  

```markdown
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
- **Epochs:** Depending on configuration in `train_t5.py`
- **Loss:** CrossEntropyLoss
- **Optimizer:** AdamW

## Output
- Saved in `models/distilbert/` as:
  - `model.safetensors` (weights)
  - `tokenizer.json`, `vocab.txt` (tokenizer files)
- Used in `app/demo.py` for inference.

## Notes
- Fine-tuned specifically on agricultural question-answer dataset.
- Can be further trained with more data if required.
