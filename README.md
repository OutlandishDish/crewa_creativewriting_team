# CrewAI Creative Writing Team

A **3-agent multi-agent system** built with [CrewAI](https://github.com/joaomdmoura/crewAI), developed while following the **FreeAcademy.AI multi-agent course**.

The team specialises in creative writing tasks:

| Agent | Role |
|---|---|
| **Worldbuilder** | Designs settings, lore, geography, cultures, and history |
| **Narrative Analyst** | Critiques story structure, pacing, themes, and character arcs |
| **Prose Writer** | Generates polished, stylistically consistent prose from outlines |

---

## Folder Structure

```
crewa_creativewriting_team/
├── agents/          # CrewAI Agent definitions (one file per agent)
├── tasks/           # CrewAI Task definitions
├── tools/           # Custom tools the agents can use
├── config/          # Project-wide settings (loaded from .env)
│   ├── __init__.py
│   └── settings.py
├── src/             # Shared utility modules
├── notebooks/       # Jupyter notebooks for experiments & prototyping
├── docs/            # Extended documentation, diagrams, design notes
├── tests/           # Unit & integration tests
├── main.py          # Entry point — assemble and run the Crew here
├── pyproject.toml   # Project metadata and dependencies
├── requirements.txt # Pinned dependency snapshot (generated)
├── .env.example     # Template for required environment variables
└── README.md
```

---

## Prerequisites

- Python 3.10 or newer
- An OpenAI API key (or a compatible LLM provider)

---

## Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/crewa_creativewriting_team.git
cd crewa_creativewriting_team

# 2. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -e .

# 4. Configure environment variables
copy .env.example .env          # Windows
# cp .env.example .env          # macOS / Linux
# Then open .env and fill in your OPENAI_API_KEY
```

---

## Running the Crew

```bash
python main.py
```

---

## Development Workflow

### Adding a new agent
1. Create `agents/<agent_name>.py` and define a `crewai.Agent` instance.
2. Import it in `main.py` and add it to the `Crew`.

### Adding a new task
1. Create `tasks/<task_name>.py` and define a `crewai.Task` instance.
2. Assign an agent and add the task to the `Crew`.

### Adding a custom tool
1. Create `tools/<tool_name>.py` and subclass `crewai.tools.BaseTool` (or use the `@tool` decorator).
2. Pass the tool to the relevant agent's `tools=` list.

### Running tests
```bash
pytest tests/
```

---

## Extending the System

- **Add more agents** — CrewAI supports any number of agents; just define them and add to the crew list.
- **Swap the LLM** — Change the `llm` parameter on any `Agent` to use Anthropic, Ollama, Azure OpenAI, etc.
- **Add memory** — Enable `memory=True` on the `Crew` for cross-task context retention.
- **Add a process** — Switch `process=Process.hierarchical` for a manager-delegated workflow.
- **Persist outputs** — Set `output_file` on tasks to automatically save results to disk.

---

## License

MIT
