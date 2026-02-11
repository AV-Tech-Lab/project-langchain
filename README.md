# Project: LangChain Examples

This repository contains small example scripts demonstrating different LangChain OpenAI usage patterns.

**Scripts**

- **`translator.py`**: Demonstrates building a chat prompt using `ChatPromptTemplate` and calling `ChatOpenAI` to translate text (English → French example). It loads `OPENAI_API_KEY` via `python-dotenv` and constructs messages with a system template and a user prompt.
  - Purpose: show prompt templating and simple translate-style chat usage.
  - Key files: `translator.py`
  - Run: set `OPENAI_API_KEY` in `.env` then `python translator.py`.

- **`process_multiple_human_messages.py`**: Shows sending multiple `HumanMessage` objects to `ChatOpenAI` in sequence. Example demonstrates how earlier human messages can influence later responses.
  - Purpose: illustrate multi-message conversation inputs.
  - Key files: `process_multiple_human_messages.py`
  - Run: set `OPENAI_API_KEY` in `.env` then `python process_multiple_human_messages.py`.

- **`convert_natural_language_to_sql.py`**: Example of using a LangChain SQL toolkit and agent to convert NL into read-only SQL queries and summarize results. It configures an `SQLDatabase` (Postgres URI placeholder), creates a read-only guardrail prompt, builds an agent, and summarizes query results with an LLM.
  - Purpose: demonstrate NL→SQL agent, read-only safety guardrails, and result summarization.
  - Key files: `convert_natural_language_to_sql.py`
  - Requirements: a reachable Postgres DB and proper `DB_URI` configured in the script.
  - Run: ensure `OPENAI_API_KEY` in `.env`, set a valid `DB_URI` in the script, then `python convert_natural_language_to_sql.py`.

**Notes & Dependencies**

- All scripts use `python-dotenv` to load environment variables (call to `load_dotenv()` present).
- Ensure `OPENAI_API_KEY` is present in your environment or in a `.env` file at the repository root.
- See `requirements.txt` for installed packages; install with `pip install -r requirements.txt`.

