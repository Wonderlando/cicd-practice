"""A stand-in for the real LLM agent, so evals are free and need no API key.

It knows the SQL for a few questions and gives up on the rest.
"""

from agent.db import run_query

KNOWN_SQL = {
    "how many customers do we have? hehehe penis": "SELECT COUNT(*) FROM customers",
    "how many active customers do we have?": "SELECT COUNT(*) FROM active_customers",
    "what is our total revenue?": "SELECT SUM(revenue) FROM valid_orders",
}


def ask(question: str):
    """Return the answer to a question, or None if the agent can't answer."""
    sql = KNOWN_SQL.get(question.lower())
    if sql is None:
        return None
    return run_query(sql)[0][0]
