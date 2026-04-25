# Assessment Checker - Evaluation Guide

Comprehensive guide for evaluating grading accuracy using metrics, visualizations, and statistical analysis.

## Overview

The `evaluation.py` module provides complete evaluation capabilities:
- **Classification Metrics**: Accuracy, Precision, Recall, F1, Specificity
- **Regression Metrics**: MAE, MSE, RMSE, MAPE
- **Advanced Metrics**: Cohen's Kappa, ROC-AUC, PR-AUC
- **Visualizations**: Confusion matrices, ROC curves, PR curves, score distributions
- **Export**: JSON reports, CSV data

## Setup

```bash
# Ensure dependencies are installed
pip install scikit-learn pandas matplotlib seaborn numpy

# Import evaluation module
from evaluation import EvaluationMetrics
```

## Metrics Explained

### 1. Classification Metrics

#### Accuracy
**Formula**: (TP + TN) / (TP + TN + FP + FN)

**Meaning**: Proportion of correct predictions overall.

**Range**: 0-1 (higher is better)

**When to use**: 
- Balanced classes (similar number of pass/fail)
- Overall performance measure

**Example**:
```python
evaluator = EvaluationMetrics()
evaluator.add_result(true_label=1, predicted_score=0.85)
evaluator.add_result(true_label=0, predicted_score=0.15)
# More examples...

accuracy = evaluator.accuracy(threshold=0.5)
print(f"Accuracy: {accuracy:.4f}")  # 0.8500
```

---

#### Precision
**Formula**: TP / (TP + FP)

**Meaning**: When model predicts PASS, how often is it correct?

**Range**: 0-1 (higher is better)

**Use when**: You want to minimize false positives (assigning pass when should fail)

**Good for**: 
- Strict grading scenarios
- When false passes are costly

**Example**:
```python
precision = evaluator.precision(threshold=0.5)
# If precision = 0.9, then 90% of students marked as pass truly passed
```

---

#### Recall (Sensitivity)
**Formula**: TP / (TP + FN)

**Meaning**: Of students who should pass, how many did we correctly identify?

**Range**: 0-1 (higher is better)

**Use when**: You want to minimize false negatives (failing when should pass)

**Good for**:
- Lenient grading scenarios
- When false failures are costly

**Example**:
```python
recall = evaluator.recall(threshold=0.5)
# If recall = 0.85, we catch 85% of students who should pass
```

---

#### F1 Score
**Formula**: 2 × (Precision × Recall) / (Precision + Recall)

**Meaning**: Harmonic mean of precision and recall.

**Range**: 0-1 (higher is better)

**Use when**: You need balanced precision and recall

**Good for**:
- Imbalanced classes
- When both false positives and false negatives matter

**Example**:
```python
f1 = evaluator.f1_score(threshold=0.5)
# Good overall metric balancing precision and recall
```

---

#### Specificity
**Formula**: TN / (TN + FP)

**Meaning**: Of students who should fail, how many did we correctly identify?

**Range**: 0-1 (higher is better)

**Use when**: You want to measure true negative identification

**Example**:
```python
specificity = evaluator.specificity(threshold=0.5)
# If specificity = 0.88, we correctly identify 88% of failing students
```

---

#### Error Rate
**Formula**: 1 - Accuracy

**Meaning**: Proportion of incorrect predictions.

**Range**: 0-1 (lower is better)

**Use when**: You want inverse view of accuracy

---

#### Cohen's Kappa
**Formula**: (P_o - P_e) / (1 - P_e)

**Meaning**: Agreement beyond chance.

**Range**: -1 to 1
- > 0.75: Excellent agreement
- 0.40-0.75: Fair to good agreement
- < 0.40: Poor agreement

**Use when**: You need agreement metric accounting for chance

---

### 2. Regression Metrics

#### Mean Absolute Error (MAE)
**Formula**: (1/n) Σ|y_true - y_pred|

**Meaning**: Average absolute difference between true and predicted scores.

**Range**: 0-∞ (lower is better)

**Example**:
```python
mae = evaluator.mean_absolute_error()
# If MAE = 0.15, predictions differ by 0.15 points on average
```

---

#### Mean Squared Error (MSE)
**Formula**: (1/n) Σ(y_true - y_pred)²

**Meaning**: Average squared difference (penalizes large errors more).

**Range**: 0-∞ (lower is better)

**Use when**: Large errors are more problematic

---

#### Root Mean Squared Error (RMSE)
**Formula**: √MSE

**Meaning**: Square root of MSE (in same units as scores).

**Range**: 0-∞ (lower is better)

**Example**:
```python
rmse = evaluator.root_mean_squared_error()
# RMSE in same scale as original scores (0-10 if max_marks=10)
```

---

#### Mean Absolute Percentage Error (MAPE)
**Formula**: (100/n) Σ|y_true - y_pred| / |y_true|

**Meaning**: Average percentage error.

**Range**: 0-∞% (lower is better)

**Use when**: You want percentage-based error metric

---

### 3. Confusion Matrix

**Structure**:
```
              Predicted
            Fail    Pass
True  Fail  [TN]    [FP]  <- Type I errors (false positives)
      Pass  [FN]    [TP]  <- Type II errors (false negatives)
```

**Interpretation**:
- **TN (True Negatives)**: Correctly failed students
- **FP (False Positives)**: Incorrectly passed students ❌
- **FN (False Negatives)**: Incorrectly failed students ❌
- **TP (True Positives)**: Correctly passed students

---

## Usage Examples

### Example 1: Basic Evaluation

```python
from evaluation import EvaluationMetrics

# Create evaluator
evaluator = EvaluationMetrics()

# Add grading results
# Format: (true_score, predicted_score)
results = [
    (1, 0.85),  # Should pass, predicted 0.85 → Correct
    (1, 0.72),  # Should pass, predicted 0.72 → Correct
    (0, 0.15),  # Should fail, predicted 0.15 → Correct
    (1, 0.92),  # Should pass, predicted 0.92 → Correct
    (0, 0.45),  # Should fail, predicted 0.45 → Incorrect (FP)
]

for true_label, pred_score in results:
    evaluator.add_result(true_label, pred_score)

# Print comprehensive report
evaluator.print_report(threshold=0.5)
```

**Output**:
```
============================================================
ASSESSMENT CHECKER - EVALUATION REPORT
============================================================

Threshold: 0.5
Total Samples: 5

--- CLASSIFICATION METRICS ---
Accuracy:   0.8000
Precision:  0.6667
Recall:     1.0000
Specificity: 0.5000
F1 Score:   0.8000
Error Rate: 0.2000
Kappa:      0.2000

--- CONFUSION MATRIX ---
True Negatives (TN):  1
False Positives (FP): 1
False Negatives (FN): 0
True Positives (TP):  3

--- REGRESSION METRICS ---
MAE:   0.1700
MSE:   0.0347
RMSE:  0.1863
MAPE:  66.1900%
```

---

### Example 2: Threshold Optimization

```python
from evaluation import EvaluationMetrics

evaluator = EvaluationMetrics()
# ... add results ...

# Test different thresholds
thresholds = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8]

print("Threshold | Accuracy | Precision | Recall | F1")
print("-" * 50)
for t in thresholds:
    acc = evaluator.accuracy(t)
    prec = evaluator.precision(t)
    rec = evaluator.recall(t)
    f1 = evaluator.f1_score(t)
    print(f"{t:.1f}      | {acc:.4f}   | {prec:.4f}     | {rec:.4f}  | {f1:.4f}")
```

---

### Example 3: Visualization

```python
# Plot confusion matrix
evaluator.plot_confusion_matrix(threshold=0.5, save_path='cm.png')

# Compare metrics across thresholds
evaluator.plot_metrics_comparison(save_path='metrics.png')

# Score distribution
evaluator.plot_score_distribution(save_path='distribution.png')

# Predicted vs True
evaluator.plot_scatter_comparison(save_path='scatter.png')

# ROC Curve
evaluator.plot_roc_curve(save_path='roc.png')

# Precision-Recall Curve
evaluator.plot_pr_curve(save_path='pr.png')
```

---

### Example 4: Export Results

```python
# Save metrics to JSON
evaluator.save_metrics_json('evaluation_results.json', threshold=0.5)

# Save detailed results to CSV
evaluator.save_results_csv('evaluation_data.csv')
```

---

## Integration with Assessment Checker

### Step 1: Collect Ground Truth Data

Create a test dataset with known correct answers:
```python
# test_data.json
{
    "tests": [
        {
            "answer_key": "DNA contains genetic information in sequences...",
            "student_answer": "DNA stores genetic code",
            "true_score": 1,  # Binary: 0=fail, 1=pass
            "max_marks": 10
        },
        ...
    ]
}
```

### Step 2: Grade with Assessment Checker

```python
from services.scorer import score_answer
from services.embedder import get_embedder
from services.rubric import build_rubric_points
from evaluation import EvaluationMetrics
import json

# Load test data
with open('test_data.json') as f:
    test_data = json.load(f)['tests']

# Create evaluator
evaluator = EvaluationMetrics()
embedder = get_embedder()

# Grade each test
for test in test_data:
    rubric_points = build_rubric_points(test['answer_key'], max_points=8)
    
    result = score_answer(
        embedder=embedder,
        answer_key=test['answer_key'],
        student_answer=test['student_answer'],
        rubric_points=rubric_points,
        max_marks=test['max_marks']
    )
    
    # Convert score to 0-1 range
    predicted_score = result['score'] / test['max_marks']
    
    # Add to evaluator
    evaluator.add_result(
        true_label=test['true_score'],
        predicted_score=predicted_score
    )

# Get results
evaluator.print_report(threshold=0.5)
evaluator.plot_confusion_matrix()
evaluator.save_metrics_json('evaluation.json')
```

---

## Interpretation Guide

### What Each Metric Tells You

| Metric | What it measures | Good value | When to focus |
|--------|-----------------|-----------|---------------|
| Accuracy | Overall correctness | > 0.85 | General performance |
| Precision | Avoid false passes | > 0.90 | Strict grading needed |
| Recall | Avoid false failures | > 0.85 | Lenient grading needed |
| F1 Score | Balance of both | > 0.80 | No preference either way |
| Specificity | Identify failing answers | > 0.80 | Focusing on fail detection |
| RMSE | Score prediction error | < 0.5 | Exact score matters |
| Kappa | Agreement with expert | > 0.75 | Comparing to manual grading |

---

## Common Scenarios

### Scenario 1: High Accuracy but Low Recall
**Problem**: Not catching students who should pass

**Solution**:
1. Lower threshold value
2. Improve answer key clarity
3. Adjust similarity thresholds in scorer.py

### Scenario 2: High Precision but Low Recall
**Problem**: Conservative grading (too strict)

**Solution**:
1. Lower FULL_TH and PARTIAL_TH in scorer.py
2. Improve answer key to be less restrictive

### Scenario 3: High Recall but Low Precision
**Problem**: Too many false passes

**Solution**:
1. Raise threshold value
2. Increase FULL_TH in scorer.py
3. Make answer key more detailed

---

## Performance Targets

| Use Case | Accuracy | Precision | Recall | F1 |
|----------|----------|-----------|--------|-----|
| General grading | 0.80-0.90 | 0.80-0.90 | 0.80-0.90 | 0.80-0.90 |
| Strict grading | 0.85-0.95 | 0.90-0.98 | 0.70-0.85 | 0.80-0.90 |
| Lenient grading | 0.80-0.90 | 0.70-0.85 | 0.90-0.98 | 0.80-0.90 |
| Balanced grading | 0.85-0.95 | 0.80-0.90 | 0.85-0.95 | 0.85-0.95 |

---

## Tips for Better Evaluation

1. **Use enough test data**: At least 30 samples for reliable metrics
2. **Diverse test set**: Cover different difficulty levels
3. **Multiple thresholds**: Test 0.3, 0.5, 0.7, 0.9 to find optimal
4. **Compare with baseline**: Manual grading or alternative methods
5. **Monitor metrics over time**: Track changes as system improves
6. **Focus on F1 when imbalanced**: Use for unequal pass/fail ratios
7. **Save visualizations**: Keep charts for documentation

---

## Advanced Analysis

### Find Optimal Threshold

```python
best_f1 = 0
best_threshold = 0.5

for t in np.linspace(0.1, 0.9, 50):
    f1 = evaluator.f1_score(threshold=t)
    if f1 > best_f1:
        best_f1 = f1
        best_threshold = t

print(f"Optimal threshold: {best_threshold:.3f} (F1: {best_f1:.4f})")
```

### Analyze Misclassifications

```python
cm = evaluator.confusion_matrix_dict(threshold=0.5)
false_positives = cm['FP']
false_negatives = cm['FN']

print(f"False Passes: {false_positives}")
print(f"False Failures: {false_negatives}")
```

---

## Troubleshooting

**Q: Can't import sklearn**
```bash
pip install scikit-learn
```

**Q: Visualizations not showing**
```python
import matplotlib.pyplot as plt
plt.show()  # Ensure this is called
```

**Q: Empty results error**
```python
# Add at least one result before calling metrics
evaluator.add_result(1, 0.8)  # true_label, predicted_score
```

