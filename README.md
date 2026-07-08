# Blog Writing Agent

A modular LLM-driven blog generation pipeline built using `langgraph` and Google Gemini.

## Project Purpose

This repository orchestrates a multi-stage blog creation workflow:
- decide whether web research is needed
- optionally perform search-based research
- generate a structured blog plan
- write individual blog sections
- merge content into final markdown
- optionally generate images for the blog

## Main entrypoint

- `build.py` — compiles the graph and invokes the pipeline.

## Key folders

- `graph/` — pipeline node implementations
- `schemas/` — typed state and model schemas
- `prompts/` — system prompt templates for each node
- `src/` — shared configuration
- `chatbot/`, `extra/` — auxiliary experiments and notebooks

## Core graph nodes

- `router.py` — decides `mode`, `needs_research`, and produces search queries
- `research.py` — optionally searches via Tavily and extracts evidence
- `orchestrator.py` — builds a blog plan using the selected mode and evidence
- `worker.py` — writes one section per task in the plan
- `reducer_subgraph.py` — merges sections, decides images, and produces final output
- `reducer_image.py` — generates and places images using Google Gemini

## Requirements

The repository currently lists:
- `langchain-tavily`

But the code also depends on:
- `langgraph`
- `langchain_core`
- `langchain_google_genai`
- `google-genai`
- `python-dotenv`
- `pydantic`

Install dependencies with:

```bash
python -m pip install -r requirements.txt
python -m pip install langgraph langchain-core langchain-google-genai google-genai python-dotenv pydantic
```

## Environment variables

Create a `.env` file in the repo root with:

```env
LANGCHAIN_PROJECT=blog-writing-agent
TAVILY_API_KEY=your_tavily_api_key
GEMINI_API_KEY=your_google_genai_api_key
# or
GOOGLE_API_KEY=your_google_genai_api_key
```

## Run

From the project root:

```bash
python build.py
```

This runs the graph and prints the final generated blog markdown.

## Notes

- The file `build.py` currently handles only in-memory pipeline execution and prints the result.
- Image generation is optional and requires Google Gemini credentials.
- `chatbot/` and `extra/` contain experimental code and notebooks, and are ignored by git.

## Suggestions

- Add missing dependencies to `requirements.txt` for easier setup.
- Keep the state model and router decision field names consistent.
- Consider adding a dedicated command-line interface or config file for topic input.
