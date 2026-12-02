# Terminal AI Assistant

A small Python program that lets you chat with a Gemini model from your terminal. It loads the API key from a `.env` file, uses a system prompt, keeps the conversation going in a loop, and prints the answer along with the model name and token usage.

## Setup

1. Create and activate a virtual environment (optional but recommended):

   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, activate with `.venv\Scripts\activate`.

2. Install the requirements:

   ```
   pip install -r requirements.txt
   ```

3. Get a free API key from Google AI Studio (aistudio.google.com), then copy the example file and put your key in it:

   ```
   cp .env.example .env
   ```

   Open `.env` and replace `your_api_key_here` with your real key. The real key lives only in `.env`, and `.gitignore` keeps that file out of Git. Never commit it.

## Run

```
python main.py
```

Type a question and press Enter. Type `exit` or `quit` to leave.

To try a different model, add `MODEL_NAME=some_model_name` to your `.env` file.

## Example interaction

```
Terminal AI Assistant (model: gemini-3.5-flash-lite)
Type your question and press Enter. Type 'exit' or 'quit' to leave.

You: What is an API?

Assistant: An API is a menu that lets one program ask another program to do
something. You send a request, like ordering a dish, and the other program
sends back a result, without you needing to know how it works inside.

[model: gemini-3.5-flash-lite | input tokens: 58 | output tokens: 49 | total: 107]

You: quit
Goodbye!
```

Your token numbers and wording will differ.

## What the program handles

1. Missing or placeholder API key: prints a clear message and stops.
2. Authentication problems: tells you to check your key and stops.
3. Rate limits: tells you to wait, then lets you ask again.
4. Server problems and any other unexpected error: prints a message and keeps running.

## Files

1. `main.py`: the assistant.
2. `.env`: your real API key (ignored by Git).
3. `.env.example`: a safe template to copy.
4. `.gitignore`: keeps secrets and clutter out of Git.
5. `requirements.txt`: the two packages needed, `google-genai` and `python-dotenv`.
