from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import os

from film_mad_chatbot.knowledge_base import KnowledgeBase
from film_mad_chatbot.memory import Memory
from film_mad_chatbot import nlu
from film_mad_chatbot.dialogue_manager import DialogueManager


def slugify(title: str) -> str:
    return (
        title.lower().strip().replace(" ", "-")
        .replace(":", "")
        .replace("'", "")
        .replace(",", "")
    )


app = Flask(__name__)
app.secret_key = os.environ.get("FILM_MAD_SECRET", "dev-secret-key")

kb = KnowledgeBase()
memory = Memory()
dm = DialogueManager()


@app.context_processor
def inject_globals():
    return {
        "favorites": memory.favorites,
    }


@app.route("/")
def index():
    films = kb.films
    chat = session.get("chat", [])
    return render_template("index.html", films=films, chat=chat)


@app.route("/api/chat", methods=["POST"]) 
def api_chat():
    data = request.get_json() or {}
    message = data.get("message", "").strip()
    if not message:
        return jsonify({"error": "Empty message"}), 400
    intent_data = nlu.analyze(message, kb)
    reply = dm.handle(intent_data, memory, kb)
    chat = session.get("chat", [])
    chat.append({"role": "user", "text": message})
    chat.append({"role": "bot", "text": reply})
    session["chat"] = chat
    return jsonify({"reply": reply, "chat": chat})


@app.route("/film/<slug>")
def film_detail(slug):
    # find film by slug
    film = None
    for f in kb.films:
        if slugify(f.get("title", "")) == slug:
            film = f
            break
    if not film:
        return "Film not found", 404
    fact = kb.film_fact(film["title"]) or "No trivia available."
    return render_template("film_detail.html", film=film, trivia=fact)


@app.route("/api/favorite", methods=["POST"]) 
def api_favorite():
    data = request.get_json() or {}
    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "Missing title"}), 400
    memory.add_favorite(title)
    return jsonify({"favorites": memory.favorites})


@app.route("/favorites")
def favorites_page():
    fav_titles = memory.favorites
    fav_films = [kb.find_by_title(t) for t in fav_titles]
    fav_films = [f for f in fav_films if f]
    return render_template("favorites.html", films=fav_films)


@app.route("/api/trivia")
def api_trivia():
    title = request.args.get("title", "").strip()
    if not title:
        return jsonify({"error": "Missing title"}), 400
    fact = kb.film_fact(title)
    if not fact:
        return jsonify({"error": "No trivia available"}), 404
    return jsonify({"title": title, "trivia": fact})


@app.route("/api/save", methods=["POST"]) 
def api_save():
    memory.save_persistent()
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)