import re

def clean_text(s: str) -> str:
    s = s.strip()
    s = re.sub(r"\s+", " ", s)
    return s

def split_into_points(answer_key: str):
    """
    Splits answer key into rubric-like points.
    Priority:
    - bullet points
    - numbered lines
    - sentences
    """
    text = answer_key.strip()
    if not text:
        return []

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    bullet_like = []
    for ln in lines:
        if ln.startswith(("-", "*", "•")) or re.match(r"^\d+[\).]\s+", ln):
            bullet_like.append(re.sub(r"^(\-|\\*|•|\d+[\).])\s*", "", ln).strip())

    if len(bullet_like) >= 2:
        return bullet_like

    # fallback: sentence split
    sentences = re.split(r"(?<=[.!?])\s+", text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 0]
    return sentences
