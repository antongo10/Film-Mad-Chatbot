from typing import Dict, List


def _mirror_prefix(sentiment: str) -> str:
    if sentiment == "positive":
        return "Love that energy! "
    if sentiment == "negative":
        return "I hear you—let's keep it real. "
    return ""


def format_recommendations(recs: List[Dict]) -> str:
    if not recs:
        return "Hmm, I'm short on ideas right now. Try mentioning a genre you enjoy."
    lines = []
    for f in recs:
        genres = ", ".join(f.get("genres", [])[:3])
        lines.append(f"- {f['title']} ({f.get('year', 'n/a')}) — {genres}")
    return "Here are a few picks:\n" + "\n".join(lines)


def recommend(intent_data: Dict, kb) -> str:
    sentiment = intent_data.get("sentiment", "neutral")
    genres = intent_data.get("genres", [])
    prefix = _mirror_prefix(sentiment)
    recs: List[Dict] = []
    if genres:
        # recommend from first detected genre
        recs = kb.find_by_genre(genres[0], limit=3)
        return prefix + format_recommendations(recs)
    # mood-based fallback
    recs = kb.recommend_by_mood(sentiment, limit=3)
    return prefix + format_recommendations(recs)


def opinion(intent_data: Dict, kb) -> str:
    sentiment = intent_data.get("sentiment", "neutral")
    titles = intent_data.get("film_titles", [])
    prefix = _mirror_prefix(sentiment)
    if titles:
        t = titles[0]
        film = kb.find_by_title(t)
        if not film:
            return prefix + f"I couldn't find details on {t}, but tell me more—what did you think?"
        return prefix + (
            f"{t}? I'd say it's {('a classic' if film.get('year',0) < 2000 else 'a modern standout')}. "
            f"If you enjoyed it, you might also like {film.get('genres', ['films'])[0]} picks. Want suggestions?"
        )
    return prefix + "Tell me about a film you like or dislike, and I'll weigh in."


def trivia(intent_data: Dict, kb) -> str:
    titles = intent_data.get("film_titles", [])
    if titles:
        fact = kb.film_fact(titles[0])
        if fact:
            return f"Trivia time: {fact}"
    # generic trivia via first film
    film = kb.random_recommendations(limit=1)
    if film:
        t = film[0]["title"]
        fact = kb.film_fact(t)
        return f"Trivia time: {fact}"
    return "I'm light on trivia right now. Try naming a film!"


def chitchat(intent_data: Dict) -> str:
    sentiment = intent_data.get("sentiment", "neutral")
    prefix = _mirror_prefix(sentiment)
    return prefix + "We can chat films, share opinions, or I can recommend something. Mention a genre or say 'recommend'."


def help_text() -> str:
    return (
        "Commands: \n"
        "- say 'recommend' or mention a genre (e.g., 'action') for picks\n"
        "- share opinions (e.g., 'I love Inception')\n"
        "- ask for trivia (e.g., 'Give me a fact about The Godfather')\n"
        "- 'favorites' to list saved favorites, 'save' to persist\n"
        "- 'quit' to exit\n"
    )