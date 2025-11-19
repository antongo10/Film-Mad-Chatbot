import re
from typing import Dict, List


POSITIVE_WORDS = {
    "love",
    "like",
    "great",
    "awesome",
    "amazing",
    "fantastic",
    "fun",
    "enjoy",
    "cool",
    "best",
}

NEGATIVE_WORDS = {
    "hate",
    "dislike",
    "bad",
    "boring",
    "terrible",
    "awful",
    "sad",
    "worse",
    "worst",
}

GENRE_WORDS = {
    "action",
    "comedy",
    "drama",
    "thriller",
    "sci-fi",
    "science fiction",
    "fantasy",
    "animation",
    "adventure",
    "crime",
    "romance",
}


def _detect_sentiment(text: str) -> str:
    t = text.lower()
    pos = sum(1 for w in POSITIVE_WORDS if re.search(r"\b" + re.escape(w) + r"\b", t))
    neg = sum(1 for w in NEGATIVE_WORDS if re.search(r"\b" + re.escape(w) + r"\b", t))
    if pos - neg >= 1:
        return "positive"
    if neg - pos >= 1:
        return "negative"
    return "neutral"


def _detect_intent(text: str) -> str:
    t = text.lower()
    # Recommendation
    if any(k in t for k in ["recommend", "suggest", "what to watch", "looking for", "watch something"]):
        return "recommendation"
    # Opinion
    if any(k in t for k in ["opinion", "think", "like", "love", "hate", "dislike"]):
        return "opinion"
    # Trivia
    if any(k in t for k in ["trivia", "fact", "did you know", "tell me something", "fun fact"]):
        return "trivia"
    # Help
    if any(k in t for k in ["help", "menu", "how do", "commands"]):
        return "help"
    return "chitchat"


def _extract_genres(text: str) -> List[str]:
    t = text.lower()
    genres = []
    for g in GENRE_WORDS:
        if re.search(r"\b" + re.escape(g) + r"\b", t):
            # normalize sci-fi alias
            if g == "science fiction":
                genres.append("sci-fi")
            else:
                genres.append(g)
    return genres


def analyze(text: str, kb) -> Dict:
    """Analyze user input: intent, sentiment, and simple entities/genres.

    kb: KnowledgeBase, used to find titles mentioned in text.
    """
    sentiment = _detect_sentiment(text)
    intent = _detect_intent(text)
    genres = _extract_genres(text)
    titles = kb.find_titles_in_text(text) if kb else []
    return {
        "intent": intent,
        "sentiment": sentiment,
        "genres": genres,
        "film_titles": titles,
        "raw_text": text,
    }