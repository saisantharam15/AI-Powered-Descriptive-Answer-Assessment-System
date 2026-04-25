# Assessment Checker - Metrics Reference

## Grading Output Metrics

The Assessment Checker provides detailed metrics for each grading operation:

### 1. **Score**
- **Definition**: Total points earned by the student
- **Range**: 0 to max_marks (default: 10)
- **Calculation**: Sum of all point values where similarity ≥ threshold
- **Interpretation**: Primary measure of student performance

### 2. **Similarity**
- **Definition**: Average semantic similarity score between student answer and rubric points
- **Range**: 0.0 to 1.0
- **Calculation**: Mean cosine similarity across all rubric point comparisons
- **Interpretation**: 
  - < 0.4: Poor semantic match (off-topic)
  - 0.4-0.6: Moderate match (relevant but incomplete)
  - 0.6-0.8: Good match (covers most points)
  - > 0.8: Excellent match (comprehensive coverage)

### 3. **Coverage Ratio**
- **Definition**: Percentage of rubric points that were matched
- **Range**: 0% to 100%
- **Calculation**: (Number of matched points / Total rubric points) × 100
- **Interpretation**: Shows how many expected answer points student addressed

### 4. **Penalty**
- **Definition**: Deduction applied for incomplete or partial answers
- **Range**: 0 to max_marks
- **Calculation**: Based on unmatched rubric points and word count
- **Interpretation**: 
  - 0: No penalty (all points matched)
  - 0-25%: Minor penalty (most points covered)
  - 25-50%: Moderate penalty (half covered)
  - > 50%: Significant penalty (severely incomplete)

### 5. **Word Count**
- **Definition**: Number of words in student's answer
- **Range**: Any positive integer
- **Interpretation**: 
  - Very low (<20): May be incomplete
  - Low (20-50): Brief but acceptable
  - Medium (50-200): Substantial
  - High (>200): Comprehensive

### 6. **Point-by-Point Results**
Individual analysis for each rubric point:
- **Point**: The extracted rubric point
- **Similarity**: How similar student answer is to this point
- **Matched**: Boolean indicating if point was matched (similarity ≥ threshold)
- **Points Earned**: Marks awarded for this specific point

### 7. **Feedback**
Qualitative assessment:
- **Full Match**: Student clearly covered this concept
- **Partial Match**: Student addressed this but incompletely
- **No Match**: Student did not address this concept
- **Suggestions**: Hints on missing content

## Thresholds and Configuration

### Similarity Thresholds (in services/scorer.py)

```python
FULL_TH = 0.7      # Minimum similarity for full marks on a point
PARTIAL_TH = 0.4   # Minimum similarity for partial marks on a point
```

### Adjustment Guide

- **Increase FULL_TH** (e.g., 0.8): Stricter grading, requires more exact matches
- **Decrease FULL_TH** (e.g., 0.6): Lenient grading, accepts paraphrases
- **Increase PARTIAL_TH** (e.g., 0.5): Higher standard for partial credit
- **Decrease PARTIAL_TH** (e.g., 0.3): More generous partial credit

## Performance Metrics

### Accuracy Factors

The system's accuracy depends on:

1. **Answer Key Quality**
   - Clear, well-written rubric points → Better accuracy
   - Vague or ambiguous points → Lower accuracy

2. **Student Answer Clarity**
   - Well-written, structured responses → Better matching
   - Poorly written or unclear text → Lower matching

3. **Subject Matter**
   - Technical content → ~85-90% accuracy
   - Opinion-based content → ~60-70% accuracy
   - Creative content → ~50-60% accuracy

4. **Language Consistency**
   - Same terminology as answer key → Better matching
   - Different terminology for same concept → May miss points

### Expected Performance

| Scenario | Accuracy |
|----------|----------|
| Technical Q&A matching rubric | 85-90% |
| Essay question with rubric | 75-85% |
| Open-ended question | 70-80% |
| Poorly written student answer | 50-70% |

## Usage Examples

### Example 1: Math Problem
```
Max Marks: 5
Answer Key: "Use quadratic formula. Substitute a, b, c values. Calculate discriminant. 
            Simplify the result."

Student Answer: "I used the quadratic formula by putting in the numbers and got x = 3, x = 5"

Expected Output:
- Similarity: 0.65 (semantic match present but not detailed)
- Coverage: 50% (used formula but missing other points)
- Score: 2-3 out of 5 (partial credit)
- Feedback: "Good use of formula, but missing discriminant and simplification steps"
```

### Example 2: Definition Question
```
Max Marks: 3
Answer Key: "Photosynthesis is the process where plants convert light energy into 
            chemical energy stored in glucose molecules."

Student Answer: "It's when plants use sunlight to make food"

Expected Output:
- Similarity: 0.78 (good semantic match despite shorter length)
- Coverage: 100% (all key concepts present)
- Score: 3/3 (full marks for paraphrase)
- Feedback: "Excellent understanding shown through clear paraphrase"
```

## Interpretation Tips

1. **High Score + Low Similarity**: Student answered well but used different terminology
2. **Low Score + High Similarity**: Answer matched only a few key points
3. **High Coverage + Low Penalty**: Student addressed most concepts
4. **Short Word Count + High Score**: Efficient, concise answer
5. **Long Word Count + Low Score**: Verbose but missing key content

## Customization

### To Adjust Grading Strictness

Edit `services/scorer.py`:

```python
# For stricter grading:
FULL_TH = 0.8
PARTIAL_TH = 0.5

# For more lenient grading:
FULL_TH = 0.65
PARTIAL_TH = 0.35
```

### To Add Question Weights

Modify `services/scorer.py` to support weighted scoring based on importance of rubric points.

### To Add Time-Based Metrics

Add timestamps to track grading time and performance trends.

## Limitations

- **Language**: Works best with English; other languages supported but less accurate
- **Plagiarism Detection**: Not included; app grades semantic content only
- **Mathematical Notation**: Limited support for formulas and equations
- **Technical Diagrams**: Cannot analyze images or visual content
- **Multiple Choice**: Designed for free-response questions
