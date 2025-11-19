import json
import os
from typing import Dict, List, Optional


class Memory:
    """Session memory with optional JSON persistence for favorites."""

    def __init__(self, persist_path: Optional[str] = None):
        if persist_path is None:
            persist_path = os.path.abspath(
                os.path.join(os.path.dirname(__file__), "..", "data", "user_memory.json")
            )
        self.persist_path = persist_path
        self.recent_topics: List[str] = []
        self.mood: str = "neutral"
        self.favorites: List[str] = []
        self._load_persistent()

    def _load_persistent(self) -> None:
        try:
            if os.path.exists(self.persist_path):
                with open(self.persist_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.favorites = data.get("favorites", [])
        except Exception:
            # don't crash if file malformed
            self.favorites = []

    def save_persistent(self) -> None:
        data = {"favorites": self.favorites}
        os.makedirs(os.path.dirname(self.persist_path), exist_ok=True)
        with open(self.persist_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def add_topic(self, topic: str) -> None:
        if topic:
            self.recent_topics.append(topic)
            # limit size
            if len(self.recent_topics) > 20:
                self.recent_topics = self.recent_topics[-20:]

    def set_mood(self, mood: str) -> None:
        self.mood = mood or "neutral"

    def add_favorite(self, title: str) -> None:
        title = title.strip()
        if title and title not in self.favorites:
            self.favorites.append(title)