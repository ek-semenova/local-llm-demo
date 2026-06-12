# Local LLM Demo (Ollama + Python)

A small script that queries an open-source large language model running
**locally** via [Ollama](https://ollama.com) — no cloud, no external API.
It sends three prompts of different types, prints each answer, measures
generation time, and saves the results to `results.md`.

This is a companion to a local-LLM deployment feasibility report: the report
documents setting the model up, and this script shows programmatic access to it.

## Model and runtime

- **Model:** Qwen3 4B (Q4_K_M quantization, Apache 2.0 license)
- **Runtime:** Ollama
- **Inference:** runs on CPU (tested on a laptop with 8 GB RAM, Intel i5-1155G7)

## Requirements

- [Ollama](https://ollama.com) installed and running
- The model pulled locally:
  ```
  ollama pull qwen3:4b
  ```
- Python 3 and the `requests` library:
  ```
  python -m pip install requests
  ```

## How to run

```
python ask_local_llm.py
```

The script will print each prompt, wait for the model, and show the response.
All answers are also written to `results.md`.

> Note: on CPU, Qwen3 can be slow (minutes per prompt). For much faster answers,
> open `ask_local_llm.py` and set `MODEL = "llama3.2:3b"` (after `ollama pull llama3.2:3b`).

## Example output

**Prompt:** In one sentence, explain what a large language model is.

**Response:** A large language model is a computationally powerful artificial
intelligence system trained on vast amounts of text data to predict and generate
human-like language by identifying statistical patterns in the data.

## How it works

The script sends an HTTP POST request to Ollama's local endpoint
`http://localhost:11434/api/generate` with the model name and prompt, then reads
the generated text from the JSON response. Because the endpoint is local, the
data never leaves the machine.
