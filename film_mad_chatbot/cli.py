import sys

from .knowledge_base import KnowledgeBase
from .memory import Memory
from . import nlu
from .dialogue_manager import DialogueManager


WELCOME = (
    "Welcome to Film Mad Chatbot!\n"
    "Type 'help' for commands, mention genres for recommendations, or say 'quit' to exit.\n"
)


def main():
    kb = KnowledgeBase()
    memory = Memory()
    dm = DialogueManager()
    print(WELCOME)
    while True:
        try:
            user = input("You > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user:
            continue

        if user.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break

        if user.lower() in {"save"}:
            memory.save_persistent()
            print("Saved your favorites.")
            continue

        intent_data = nlu.analyze(user, kb)
        reply = dm.handle(intent_data, memory, kb)
        print(f"Bot > {reply}")


if __name__ == "__main__":
    sys.exit(main())