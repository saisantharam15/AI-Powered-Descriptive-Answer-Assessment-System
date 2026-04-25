# Assessment Checker

A semantic-based automatic assessment tool that grades student answers against teacher-provided answer keys using NLP embeddings.

## Quick Start

### 1. Setup Virtual Environment
```bash
cd assessment-checker
C:\Users\tanis\OneDrive\Desktop\cod\venv\Scripts\python -m pip install -r requirements.txt
```

### 2. Run the Application
```bash
C:\Users\tanis\OneDrive\Desktop\cod\venv\Scripts\python app.py
```

### 3. Access the Web Interface
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

## How It Works

The app uses **semantic similarity** to automatically grade student answers:

1. **Answer Key Extraction**: Parses teacher's answer key into key rubric points
2. **Student Answer Analysis**: Processes student response text
3. **Semantic Matching**: Uses pre-trained NLP embeddings to compare student answer against rubric points
4. **Scoring**: Assigns points based on similarity coverage
5. **Feedback**: Provides detailed point-by-point feedback

## Features

- **Automatic Grading**: No manual computation needed
- **Detailed Feedback**: Shows which points the student covered or missed
- **Flexible Scoring**: Supports full and partial marks
- **Pre-trained Models**: Uses Sentence Transformers (no training required)
- **Web Interface**: User-friendly form-based input

## Configuration

Edit thresholds in `services/scorer.py`:
- `FULL_TH`: Similarity threshold for full marks (default: 0.7)
- `PARTIAL_TH`: Threshold for partial marks (default: 0.4)

## Project Structure

```
assessment-checker/
├── app.py                 # Flask main application
├── requirements.txt       # Python dependencies
├── services/
│   ├── embedder.py       # NLP embedding generation
│   ├── rubric.py         # Rubric point extraction
│   ├── scorer.py         # Core scoring algorithm
│   └── utils.py          # Text processing utilities
├── templates/
│   ├── index.html        # Input form
│   └── result.html       # Results display
└── static/
    └── style.css         # Styling
```

## Input Format

### Answer Key
Can be in any of these formats:
- Bullet points: `• Point 1 • Point 2`
- Numbered lists: `1. Point 1 2. Point 2`
- Sentences: `Point 1. Point 2.`
- Mixed format

### Student Answer
Free-form text. The system will automatically extract meaning.

## Output Metrics

- **Score**: Points earned out of maximum
- **Similarity**: Average semantic similarity to rubric
- **Coverage**: Percentage of rubric points covered
- **Feedback**: Point-by-point analysis
- **Word Count**: Length of student response

## Dependencies

- Flask 3.0.3
- Sentence-Transformers 2.7.0
- NumPy 1.24.3
- Scikit-learn 1.3.0
- Python-dotenv 1.0.1

## Troubleshooting

**Module not found errors**: Ensure all packages are installed
```bash
C:\Users\tanis\OneDrive\Desktop\cod\venv\Scripts\python -m pip install -r requirements.txt
```

**Port already in use**: The app runs on port 5000 by default. Kill existing processes or change port in `app.py`

**Embedding model download**: First run may take time as it downloads pre-trained models (~500MB)

## Notes

- No training or datasets needed
- Uses pre-trained universal sentence embeddings
- Supports any subject/language within model's training data
- Accuracy varies with answer key clarity and student response length
- See QUICK_START.md for immediate setup
- See METRICS.md for detailed metric explanations
