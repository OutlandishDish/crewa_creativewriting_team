"""
Entry point for the CrewAI Creative Writing Team.

Run with:
    python main.py

You will define your Crew, agents, and tasks here (or import them
from the agents/ and tasks/ packages) as you follow the course.
"""

from config.settings import CREW_VERBOSE


def main() -> None:
    print("CrewAI Creative Writing Team — scaffold ready.")
    print(f"Verbose mode: {CREW_VERBOSE}")
    # TODO: assemble and run your Crew here


if __name__ == "__main__":
    main()
