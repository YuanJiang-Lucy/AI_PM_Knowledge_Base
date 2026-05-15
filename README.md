# AI PM Knowledge Base

An LLM-powered personal knowledge base for AI Product Manager career preparation, inspired by Karpathy's LLM wiki workflow.

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Create `.env` from `.env.example` and set `OPENAI_API_KEY`.

3. Build the wiki:

   ```bash
   python scripts/extract.py --all
   python scripts/build_wiki.py --all
   ```

4. Ask questions:

   ```bash
   python scripts/ask.py "Compare RAG vs fine-tuning for an AI PM interview" --save
   ```
