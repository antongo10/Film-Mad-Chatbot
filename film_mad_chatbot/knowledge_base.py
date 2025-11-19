import json
import os
from typing import List, Dict, Optional


class KnowledgeBase:
    """Loads and queries film data from a JSON file."""

    def __init__(self, data_path: Optional[str] = None):
        if data_path is None:
            data_path = os.path.abspath(
                os.path.join(os.path.dirname(__file__), "..", "data", "films.json")
            )
        self.data_path = data_path
        self.films: List[Dict] = []
        self._load()

    def _load(self) -> None:
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"Films dataset not found at {self.data_path}")
        with open(self.data_path, "r", encoding="utf-8") as f:
            self.films = json.load(f)

    def list_genres(self) -> List[str]:
        genres = set()
        for film in self.films:
            for g in film.get("genres", []):
                genres.add(g)
        return sorted(genres)

    def find_by_title(self, title: str) -> Optional[Dict]:
        title_norm = title.strip().lower()
        for film in self.films:
            if film.get("title", "").strip().lower() == title_norm:
                return film
        return None

    def find_titles_in_text(self, text: str) -> List[str]:
        text_norm = text.lower()
        matches = []
        for film in self.films:
            t = film.get("title", "").lower()
            if t and t in text_norm:
                matches.append(film["title"])
        return matches

    def find_by_genre(self, genre: str, limit: int = 5) -> List[Dict]:
        g = genre.strip().lower()
        results = [f for f in self.films if g in [x.lower() for x in f.get("genres", [])]]
        return results[:limit]

    def random_recommendations(self, limit: int = 3) -> List[Dict]:
        # Simple deterministic shuffle based on title to avoid randomness across runs
        films_sorted = sorted(self.films, key=lambda x: x.get("title", ""))
        return films_sorted[:limit]

    def recommend_by_mood(self, sentiment: str, limit: int = 3) -> List[Dict]:
        sentiment = (sentiment or "neutral").lower()
        if sentiment == "positive":
            # Uplifting or fun genres
            pool = [f for f in self.films if any(g in ["comedy", "animation", "adventure"] for g in [x.lower() for x in f.get("genres", [])])]
        elif sentiment == "negative":
            # Thoughtful dramas or cathartic action
            pool = [f for f in self.films if any(g in ["drama", "thriller", "action"] for g in [x.lower() for x in f.get("genres", [])])]
        else:
            pool = self.films
        return sorted(pool, key=lambda x: x.get("year", 0), reverse=True)[:limit]

    def film_fact(self, title: str) -> Optional[str]:
        film = self.find_by_title(title)
        if not film:
            return None
        facts = film.get("facts", [])
        if not facts:
            # fallback factual string
            actors = ", ".join(film.get("actors", [])[:3])
            return f"{film['title']} ({film.get('year')}) stars {actors}."
        # deterministic: return first fact
        return facts[0]