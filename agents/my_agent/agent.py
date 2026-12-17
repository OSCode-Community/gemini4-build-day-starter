from google.adk.agents import Agent


def word_count(text: str) -> dict:
    """Counts the words in a piece of text.

    Args:
        text: The text to count.

    Returns:
        A dict with the number of words.
    """
    return {"words": len(text.split())}


# Change the name, instruction and tools to build your own agent.
# Any Python function with a docstring can be a tool.
root_agent = Agent(
    name="my_agent",
    model="gemini-4-hydrogen",
    description="A blank starter agent. Make it yours.",
    instruction=(
        "You are a helpful assistant. Answer clearly and briefly. "
        "Use the word_count tool when someone asks how long a text is."
    ),
    tools=[word_count],
)
