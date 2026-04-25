from flask import Flask, render_template, request
from services.embedder import get_embedder
from services.rubric import build_rubric_points
from services.scorer import score_answer

app = Flask(__name__)

# Load embedder once
EMBEDDER = get_embedder()

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/grade", methods=["POST"])
def grade():
    """Grade student answer against answer key."""
    answer_key = request.form.get("answer_key", "").strip()
    student_answer = request.form.get("student_answer", "").strip()
    max_marks_raw = request.form.get("max_marks", "10").strip()

    try:
        max_marks = float(max_marks_raw)
        if max_marks <= 0:
            raise ValueError()
    except Exception:
        max_marks = 10.0

    # Create rubric points from answer key
    rubric_points = build_rubric_points(answer_key, max_points=8)

    result = score_answer(
        embedder=EMBEDDER,
        answer_key=answer_key,
        student_answer=student_answer,
        rubric_points=rubric_points,
        max_marks=max_marks,
    )

    return render_template("result.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
