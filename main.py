import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

# Load the key from .env and stop early if it is missing.
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

if not API_KEY or API_KEY == "your_api_key_here":
    print("Error: GEMINI_API_KEY is missing.")
    print("Copy .env.example to .env and paste your real key into it.")
    sys.exit(1)

# A small, cheap model is plenty for learning tasks.
MODEL = os.getenv("MODEL_NAME", "gemini-3.5-flash-lite")

# The system prompt shapes how the assistant behaves.
SYSTEM_PROMPT = (
    "You are a friendly learning assistant that runs in a terminal. "
    "Explain concepts simply, using plain language and short examples. "
    "Keep answers concise. "
    "If you are not sure about something, say so clearly. "
    "Never invent facts, names, numbers, or sources."
)

EXIT_COMMANDS = {"exit", "quit"}

client = genai.Client(api_key=API_KEY)


def main():
    print(f"Terminal AI Assistant (model: {MODEL})")
    print("Type your question and press Enter. Type 'exit' or 'quit' to leave.\n")

    # A chat object remembers the conversation, so follow up questions work.
    # If a request fails, nothing is added to its history.
    chat = client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not question:
            continue
        if question.lower() in EXIT_COMMANDS:
            print("Goodbye!")
            break

        # Basic error handling around the API call.
        try:
            response = chat.send_message(question)
        except errors.ClientError as error:
            if error.code == 429:
                print("Rate limit reached. Wait a moment and try again.\n")
            elif error.code in (400, 401, 403) and "api key" in str(error).lower():
                print("Authentication failed. Check the key in your .env file.")
                sys.exit(1)
            else:
                print(f"Request problem ({error.code}): {error}\n")
            continue
        except errors.ServerError as error:
            print(f"The Gemini service had a problem ({error.code}). Try again soon.\n")
            continue
        except Exception as error:
            print(f"Unexpected error: {error}\n")
            continue

        answer = response.text or "(The model returned no text. Try rephrasing.)"
        print(f"\nAssistant: {answer}\n")

        # Show the model name and token usage when available.
        model_name = response.model_version or MODEL
        usage = response.usage_metadata
        if usage:
            print(
                f"[model: {model_name} | "
                f"input tokens: {usage.prompt_token_count} | "
                f"output tokens: {usage.candidates_token_count} | "
                f"total: {usage.total_token_count}]\n"
            )
        else:
            print(f"[model: {model_name}]\n")


if __name__ == "__main__":
    main()
