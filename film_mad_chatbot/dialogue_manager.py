from typing import Dict

from . import response_generator as rg


class DialogueManager:
    """Controls conversation flow and applies emotional mirroring."""

    def __init__(self):
        self.state = "idle"

    def handle(self, intent_data: Dict, memory, kb) -> str:
        # update mood
        memory.set_mood(intent_data.get("sentiment", "neutral"))

        intent = intent_data.get("intent")
        text = intent_data.get("raw_text", "")

        # track topics mentioned
        for t in intent_data.get("film_titles", []):
            memory.add_topic(t)

        if intent == "help":
            self.state = "idle"
            return rg.help_text()
        elif intent == "recommendation":
            self.state = "recommendation"
            return rg.recommend(intent_data, kb)
        elif intent == "opinion":
            self.state = "opinion"
            # if positive about a film, add to favorites
            if intent_data.get("sentiment") == "positive" and intent_data.get("film_titles"):
                memory.add_favorite(intent_data["film_titles"][0])
            return rg.opinion(intent_data, kb)
        elif intent == "trivia":
            self.state = "trivia"
            return rg.trivia(intent_data, kb)
        else:
            self.state = "idle"
            # lightweight heuristics: if user asked about favorites
            if "favorites" in text.lower():
                favs = memory.favorites
                if favs:
                    return "Your favorites: " + ", ".join(favs)
                return "You don't have any favorites saved yet. Share a film you love!"
            return rg.chitchat(intent_data)