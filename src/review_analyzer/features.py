"""Transparent lexicon sentiment analysis."""
import re
POSITIVE = {"excellent","friendly","fast","good","great","helpful","love","perfect","professional"}
NEGATIVE = {"bad","late","poor","rude","slow","terrible","broken","unhelpful","worst"}

def analyze(text: str) -> int:
    words = set(re.findall(r"[a-zA-Z]+", text.lower()))
    return len(words & POSITIVE) - len(words & NEGATIVE)
