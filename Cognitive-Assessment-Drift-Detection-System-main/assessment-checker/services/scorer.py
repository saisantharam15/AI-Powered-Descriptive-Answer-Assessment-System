import re
from services.embedder import embed_texts, cosine_sim
from services.utils import clean_text

def split_sentences(text: str):
    text = clean_text(text)
    # simple sentence split (good enough for project)
    parts = re.split(r"(?<=[.!?])\s+", text)
    parts = [p.strip() for p in parts if p.strip()]
    # if student wrote in lines without punctuation
    if len(parts) <= 1:
        parts = [p.strip() for p in text.splitlines() if p.strip()]
    return parts if parts else [text]

def marks_from_similarity(sim: float, weight: float):
    """
    Smooth partial credit:
    - < 0.50 => 0
    - 0.50 to 0.72 => scaled partial
    - >= 0.72 => full
    """
    if sim < 0.50:
        return 0.0, "missing"
    if sim >= 0.72:
        return weight, "full"

    # scale between 0.50..0.72
    t = (sim - 0.50) / (0.72 - 0.50)  # 0..1
    m = round(weight * (0.35 + 0.65 * t), 3)  # at 0.50 => 35% of weight
    return m, "partial"

def score_answer(embedder, answer_key: str, student_answer: str, rubric_points, max_marks: float):
    answer_key = clean_text(answer_key)
    student_answer = clean_text(student_answer)

    if not answer_key or not student_answer:
        return {
            "max_marks": max_marks,
            "score": 0.0,
            "similarity": 0.0,
            "coverage_ratio": 0.0,
            "point_results": [],
            "feedback": ["Answer key or student answer is empty."],
        }

    # Overall similarity (teacher vs student)
    key_vec, stu_vec = embed_texts(embedder, [answer_key, student_answer])
    overall_sim = cosine_sim(key_vec, stu_vec)

    points = rubric_points[:] if rubric_points else [answer_key]
    n = len(points)

    # Split student into sentences and embed once
    stu_sents = split_sentences(student_answer)
    stu_embs = embed_texts(embedder, stu_sents)

    # Embed rubric points once
    pt_embs = embed_texts(embedder, points)

    # Give equal weight per point
    weight = max_marks / max(n, 1)

    point_results = []
    total_point_marks = 0.0
    matched_points = 0

    for i, p in enumerate(points):
        p_emb = pt_embs[i]

        # best matching student sentence
        sims = [cosine_sim(p_emb, se) for se in stu_embs]
        best_sim = max(sims) if sims else 0.0
        best_idx = int(sims.index(best_sim)) if sims else 0
        evidence = stu_sents[best_idx] if stu_sents else student_answer

        m, verdict = marks_from_similarity(best_sim, weight)
        total_point_marks += m

        if verdict != "missing":
            matched_points += 1

        point_results.append({
            "point": p,
            "similarity": round(best_sim, 3),
            "verdict": verdict,
            "evidence": evidence
        })

    # Coverage ratio based on marks
    coverage_ratio = total_point_marks / max_marks if max_marks else 0.0

    # Combine rubric marks with overall similarity (light influence)
    # This helps if rubric split is imperfect but meaning is correct.
    combined = 0.85 * (total_point_marks / max_marks) + 0.15 * overall_sim

    # Anti-gaming penalty: long answer but low rubric marks
    penalty = 0.0
    wc = len(student_answer.split())
    if wc > 180 and coverage_ratio < 0.40:
        penalty += 0.10
    if wc > 260 and coverage_ratio < 0.50:
        penalty += 0.15

    final_01 = max(0.0, min(1.0, combined - penalty))
    score = round(final_01 * max_marks, 2)

    # Feedback
    missing = [r["point"] for r in point_results if r["verdict"] == "missing"]

    feedback = [f"Matched concepts: {matched_points}/{n}"]
    if missing:
        feedback.append("Missing key points:")
        feedback.extend([f"- {m}" for m in missing[:6]])
        if len(missing) > 6:
            feedback.append(f"- (+{len(missing)-6} more)")

    if overall_sim < 0.35:
        feedback.append("Overall meaning match is low. Add more relevant concepts.")
    elif overall_sim > 0.75:
        feedback.append("Overall meaning match is strong. Improve by including any missing rubric points.")

    return {
        "max_marks": max_marks,
        "score": score,
        "similarity": round(overall_sim, 3),
        "coverage_ratio": round(coverage_ratio, 3),
        "penalty": round(penalty, 3),
        "word_count": wc,
        "point_results": point_results,
        "feedback": feedback,
    }
