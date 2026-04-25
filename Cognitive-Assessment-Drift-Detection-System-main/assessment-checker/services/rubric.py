from services.utils import clean_text, split_into_points

def build_rubric_points(answer_key: str, max_points: int = 8):
    """
    Converts answer key into <= max_points rubric points.
    """
    pts = split_into_points(answer_key)
    pts = [clean_text(p) for p in pts if len(clean_text(p)) >= 8]

    # If too many points, keep top N (first N is usually okay for exam keys)
    if len(pts) > max_points:
        pts = pts[:max_points]

    # If nothing found, fallback to entire answer key as one point
    if not pts and answer_key.strip():
        pts = [clean_text(answer_key)]

    return pts
