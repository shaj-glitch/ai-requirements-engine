# AI Requirements Engineer — Version 1

A simple Streamlit application that uses the OpenAI Agents SDK to transform a rough business requirement into:

- Business summary
- Stakeholders / actors
- Functional requirements
- Non-functional requirements
- Business rules
- Assumptions
- Open questions
- Epic → Feature → User Story
- Acceptance criteria
- Technical specification
- Test scenarios
- Traceability
- Downloadable JSON

## Architecture

```text
User
  |
  v
Streamlit UI
  |
  v
AI Requirements Engineer Agent
  |
  v
Pydantic structured output
  |
  +--> Overview
  +--> Backlog
  +--> Technical Spec
  +--> QA
  +--> JSON
```

## Setup

### 1. Install Python

Use Python 3.10+.

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install packages

```bash
pip install -r requirements.txt
```

### 4. Set your API key

Copy `.env.example` to `.env`, then set your key.

For a local terminal, you can also set:

Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="your_key"
```

macOS/Linux:
```bash
export OPENAI_API_KEY="your_key"
```

The Agents SDK reads `OPENAI_API_KEY` from the environment.

### 5. Run

```bash
streamlit run app.py
```

Open the local URL shown by Streamlit.

## Model

The project defaults to `gpt-5.4-mini` for a relatively efficient first prototype.

To change it:

```bash
export OPENAI_MODEL="your-model"
```

or change it in `.env`.

## Important design choice

The agent uses a Pydantic `RequirementsAnalysis` model as its `output_type`. This means the model must return a structured object matching the schema instead of an arbitrary block of text.

That makes the output usable by software: the next version can send the resulting epics/stories to Jira, Confluence, a database, or another agent.

## What to build next

1. Add a requirements-review agent.
2. Add a company BA standards knowledge base.
3. Add document upload.
4. Add Jira integration with human approval.
5. Add export to Excel/CSV/Word.
6. Add requirement versioning and traceability.
7. Add a Technical Architect reviewer.
8. Add a QA/Test Analyst reviewer.
9. Add evaluation datasets to measure story quality.
