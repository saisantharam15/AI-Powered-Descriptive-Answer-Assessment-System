# Quick Start Guide - Assessment Checker

## 60-Second Setup

### Step 1: Install Dependencies (1 minute)
```powershell
cd c:\Users\tanis\OneDrive\Desktop\cod\assessment-checker
C:\Users\tanis\OneDrive\Desktop\cod\venv\Scripts\python -m pip install -r requirements.txt
```

### Step 2: Start the Application
```powershell
C:\Users\tanis\OneDrive\Desktop\cod\venv\Scripts\python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### Step 3: Open in Browser
Go to: **http://127.0.0.1:5000**

---

## Using the App

### Example: Grade a Science Question

**Step 1**: Prepare your answer key
```
Copy-paste the teacher's expected answer or key points:

Example:
"Photosynthesis uses light energy, water, and CO2 to produce glucose and oxygen. 
Light reactions occur in thylakoids. Calvin cycle occurs in stroma. 
Chlorophyll absorbs light energy."
```

**Step 2**: Prepare the student answer
```
Example student response:
"Plants use sunlight and water with CO2 to make glucose. 
The light reactions happen in the thylakoid and the dark reactions in stroma. 
Chlorophyll is the pigment that absorbs light."
```

**Step 3**: Set max marks
```
Enter: 10 (or any value you want)
```

**Step 4**: Click "Grade Answer"

**Step 5**: Review results
- **Score**: Points earned (e.g., 8/10)
- **Similarity**: How well matched (0.75 = 75%)
- **Coverage**: Percentage of rubric covered (80%)
- **Feedback**: Point-by-point breakdown

---

## Common Scenarios

### Scenario 1: Mathematics Problem

**Answer Key:**
```
1. Apply the Pythagorean theorem (a² + b² = c²)
2. Substitute the given values
3. Simplify to find the answer
4. Include proper units
```

**Student Answer:**
```
Using the Pythagorean theorem with a=3 and b=4, I got c=5 meters.
```

**Result:** Score 3/4 (missed explicit steps but got answer)

### Scenario 2: Short Answer Question

**Answer Key:**
```
DNA is a molecule that contains genetic instructions for life.
It is made of nucleotides with bases A, T, G, C.
Information is stored in the sequence of these bases.
```

**Student Answer:**
```
DNA stores genetic information through a sequence of four bases.
```

**Result:** Score 2-3/3 (concise but covers main points)

### Scenario 3: Essay Question

**Answer Key:**
```
Industrial Revolution started in Britain.
It led to urbanization and social changes.
Technology transformed manufacturing.
Working conditions were often poor.
Wealth inequality increased.
It had global economic impact.
```

**Student Answer:**
```
The Industrial Revolution began in 18th-century Britain, where new machines and factories 
replaced hand labor. This caused mass migration to cities where people worked long hours in 
poor conditions for low wages. The wealthy factory owners became richer while workers remained 
poor. The changes eventually spread to other countries and fundamentally changed global society 
and economics.
```

**Result:** Score 8-9/10 (comprehensive coverage with good understanding)

---

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `Ctrl+C` (in terminal) | Stop the app |
| `F5` (in browser) | Reload results |
| `Tab` | Move between form fields |

---

## Troubleshooting

### Problem: "Port 5000 already in use"
**Solution**: 
```powershell
# Find and kill process using port 5000
Get-NetTCPConnection -LocalPort 5000 | Stop-Process -Force
```

### Problem: "Module not found" errors
**Solution**:
```powershell
C:\Users\tanis\OneDrive\Desktop\cod\venv\Scripts\python -m pip install -r requirements.txt
```

### Problem: App runs but webpage won't load
**Solution**:
1. Check terminal for errors
2. Wait 30 seconds (first load downloads NLP model ~500MB)
3. Try refreshing browser

### Problem: Grading seems inaccurate
**Solution**:
1. Make answer key clear and detailed
2. Ensure student answer is complete
3. Adjust thresholds in `services/scorer.py` (lines 7-8)

---

## File Management

### To Change Threshold for Stricter Grading
Edit `services/scorer.py`:
```python
FULL_TH = 0.8        # More strict (was 0.7)
PARTIAL_TH = 0.5     # More strict (was 0.4)
```

### To Change Port Number
Edit `app.py`, last line:
```python
if __name__ == "__main__":
    app.run(debug=True, port=5001)  # Change port here
```

---

## Best Practices

1. **Answer Key**
   - Use clear, complete sentences
   - Include all important concepts
   - Avoid vague language

2. **Student Answer**
   - Ensure complete sentences
   - Use relevant terminology
   - Provide detailed explanations

3. **Max Marks**
   - Set reasonable values (5-20 typical)
   - Adjust based on question complexity

4. **Review Results**
   - Check feedback for accuracy
   - Adjust thresholds if needed
   - Export results if needed

---

## Advanced Usage

### Batch Grading
Currently need to grade one answer at a time. For batch grading, use Python:
```python
from services.scorer import score_answer
from services.embedder import get_embedder

embedder = get_embedder()
answers = [...]  # List of student answers
for student_answer in answers:
    result = score_answer(embedder, answer_key, student_answer, rubric_points, max_marks)
```

### Export Results
Results can be copied directly from the webpage or exported via browser's "Save As" feature.

---

## Support Files

- **README.md**: Full documentation
- **METRICS.md**: Detailed metrics explanation
- **requirements.txt**: Python dependencies
- **services/**: Core grading logic
- **templates/**: HTML interface
- **static/**: CSS styling

---

## Next Steps

1. ✅ Start the app
2. ✅ Test with an example question
3. ✅ Adjust thresholds if needed
4. ✅ Use for actual grading
5. ✅ Review METRICS.md for deeper understanding

Happy Grading! 🎓
