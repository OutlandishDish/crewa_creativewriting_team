"""
Project-wide settings loaded from environment variables.
Add your configuration keys here as you build out the agents.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ── LLM / API keys ────────────────────────────────────────────────────────────
OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

# ── CrewAI runtime ────────────────────────────────────────────────────────────
# Verbose mode: set to True during development to see agent reasoning steps.
CREW_VERBOSE: bool = os.getenv("CREW_VERBOSE", "true").lower() == "true"
