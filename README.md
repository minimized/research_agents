# Modular Research Agent

A modular Python project that turns a single research script into a cleaner GitHub-ready structure.

## What this project does

This project takes a topic from the command line, reads local documents, optionally performs a web search, and produces:

- a final markdown answer
- a debug markdown file with intermediate notes

The code is split into small modules so it is easier to read, maintain, and extend.

## Project structure

```text
my_research_project/
├── .env.example
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
├── docs/
│   └── example.md
├── research_agent/
│   ├── __init__.py
│   ├── config.py
│   ├── file_utils.py
│   ├── llm_tools.py
│   ├── nodes.py
│   ├── state.py
│   └── workflow.py
└── tests/
    └── test_file_utils.py
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/my-research-project.git
cd my-research-project
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add API keys

Copy `.env.example` to `.env` and add your keys:

```env
GOOGLE_API_KEY=your_google_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

## Usage

Basic example:

```bash
python main.py -t "What are the latest trends in AI-driven e-commerce personalization?"
```

With a custom docs folder and output name:

```bash
python main.py -t "Impact of blockchain on supply chain transparency by 2028" -d docs -o blockchain_report
```

This creates:

- `blockchain_report.md`
- `blockchain_report_debug.md`

## Notes

- The current implementation is modular and ready for GitHub.
- It uses a simple sequential pipeline so it can run even before a full LangGraph refactor is added.
- If API keys are missing, the project falls back to a plain local summary flow instead of crashing.

## Suggested next improvements

- Replace the simple workflow runner with a compiled LangGraph `StateGraph`
- Add tests for node logic
- Add logging instead of plain prints
- Add Docker support
- Add real retrieval for large document sets
- Improve web query shortening before Tavily search

## License

Choose a license before publishing, for example MIT.
