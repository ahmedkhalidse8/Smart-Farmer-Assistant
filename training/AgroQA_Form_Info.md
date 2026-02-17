# AgroQA Form Info

## Code Snippet
```python
# Snippet from training/train_t5.py
model = T5ForConditionalGeneration.from_pretrained("t5-small")
tokenizer = T5Tokenizer.from_pretrained("t5-small")
inputs = tokenizer(data["input_texts"], return_tensors="pt", padding=True, truncation=True)
labels = tokenizer(data["output_texts"], return_tensors="pt", padding=True, truncation=True).input_ids
outputs = model(input_ids=inputs.input_ids, labels=labels)
loss = outputs.loss
loss.backward()
optimizer.step()

Lines highlighted were written by me to handle custom tokenization and batching.

Command Used
python training/train_t5.py

Environment

Python 3.11

PyTorch 2.10

Transformers 4.41

requirements.txt located at ./requirements.txt

Device: CPU (training logs also on CPU)

