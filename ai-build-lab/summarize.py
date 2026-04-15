import json
import re
import sys

POSITIVE_WORDS = {
    "good", "great", "excellent", "positive", "happy", "love", "like", "amazing",
    "wonderful", "success", "improve", "improved", "benefit", "beneficial", "best"
}
NEGATIVE_WORDS = {
    "bad", "terrible", "poor", "negative", "sad", "hate", "dislike", "awful",
    "worst", "failure", "fail", "worse", "problem", "issue", "harm", "risk"
}
UNCERTAIN_PHRASES = {
    "not sure", "unsure", "uncertain", "maybe", "not certain", "not convinced",
    "not clear", "not clear yet", "hard to say"
}


def read_input_text(path):
    if path:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def score_sentiment(text):
    lower = text.lower()
    for phrase in UNCERTAIN_PHRASES:
        if phrase in lower:
            return "neutral"
    words = re.findall(r"[a-zA-Z']+", lower)
    pos = sum(1 for w in words if w in POSITIVE_WORDS)
    neg = sum(1 for w in words if w in NEGATIVE_WORDS)
    if pos > neg:
        return "positive"
    if neg > pos:
        return "negative"
    return "neutral"


def make_summary(sentences):
    if not sentences:
        return ""
    return sentences[0]


def make_key_points(sentences):
    if not sentences:
        return []
    points = sentences[:3]
    return points


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else None
    text = read_input_text(path)
    if not text.strip():
        print(json.dumps({"error": "Input is empty. Provide text via stdin or a file."}, indent=2))
        return
    sentences = split_sentences(text)

    result = {
        "summary": make_summary(sentences),
        "key_points": make_key_points(sentences),
        "sentiment": score_sentiment(text),
    }

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
