# AI_Analyze_Agent

Small CSV analysis agent that loads `sales_data.csv`, sends a prompt to Anthropic Claude, and writes a `Sales_Analysis_Report.txt`.

How to run

1. Create a local `.env` file with your Anthropic API key (do not commit this file):

```bash
printf 'ANTHROPIC_API_KEY="sk-your-anthropic-api-key"\n' > .env
chmod 600 .env
```

2. (Optional) Use the bundled virtual environment and run:

```bash
./.venv/bin/python CSV_agent.py
```

Or with system Python:

```bash
python3 CSV_agent.py
```

Notes
- `.env` is ignored by `.gitignore`; keep secrets out of git and rotate any keys if they may have been exposed.
- Use the provided `.env.example` as a template for required environment variables.
