"""
Query a local LLM through the Ollama API.

The model runs entirely on your own machine (no external API, no cloud).
Ollama exposes a local HTTP endpoint at http://localhost:11434.
This script sends several prompts, prints each answer, measures how long
generation takes, and saves everything to results.md.
"""

import time
import requests

# Local Ollama API endpoint (text generation)
OLLAMA_URL = "http://localhost:11434/api/generate"

# Which local model to use.
# "qwen3:4b" gives higher quality but is slow on CPU.
# Change to "llama3.2:3b" for much faster answers.
MODEL = "qwen3:4b"

# The prompts to send, one per line, covering different task types.
PROMPTS = [
    "Summarize in one sentence: Running language models locally lets companies "
    "process data on their own devices without sending it to the cloud, which "
    "reduces external service costs and improves confidentiality but requires "
    "powerful hardware.",
    "Come up with one creative advertising tagline for a travel agency about a "
    "seaside vacation.",
    "How many planets are in the Solar System? List them in order from the Sun.",
]


def ask_model(prompt):
    """Send a prompt to the local model and return its text response."""
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,  # return the full answer at once, not token by token
    }
    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()  # stop with an error if the request failed
    return response.json()["response"].strip()


def main():
    results = []  # collect (prompt, answer, seconds) to save later

    for i, prompt in enumerate(PROMPTS, start=1):
        print(f"\n=== Prompt {i}/{len(PROMPTS)} ===")
        print(prompt)
        print("Waiting for the model... (can be slow on CPU)")

        start = time.time()
        answer = ask_model(prompt)
        seconds = round(time.time() - start, 1)

        print(f"\nResponse ({seconds}s):\n{answer}")
        results.append((prompt, answer, seconds))

    # Save all results to a Markdown file
    with open("results.md", "w", encoding="utf-8") as f:
        f.write(f"# Local LLM results\n\n**Model:** {MODEL}\n\n")
        for i, (prompt, answer, seconds) in enumerate(results, start=1):
            f.write(f"## Prompt {i}\n\n")
            f.write(f"**Prompt:** {prompt}\n\n")
            f.write(f"**Response ({seconds}s):** {answer}\n\n")

    print("\nSaved all answers to results.md")


if __name__ == "__main__":
    main()
