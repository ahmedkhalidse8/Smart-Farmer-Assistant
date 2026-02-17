# AgroQA Form Results

## Evaluation Metrics
- Eval Loss: 0.3375
- Rouge-1: 0.0876
- Rouge-2: 0.0049
- Rouge-L: 0.0856

## Example Error Analysis
Input: "What is nitrogen fixation?"
Predicted: "The process of nitrogen gas being converted..."
Actual: "Conversion of nitrogen in soil to ammonia..."
Reason for error: model sometimes confuses general vs. domain-specific terms.
Attempted fix: increased tokenization coverage for agro-specific terms.

Checkpoint: results/checkpoint-305
AgroQA_Results.md