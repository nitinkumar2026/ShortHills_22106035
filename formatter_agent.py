# ==========================
# sub_agents/formatter_agent.py
# ==========================
from google.adk import Agent
from tools.markdown_tool import generate_markdown_report


def markdown_tool_wrapper(content: str, topic: str) -> str:
    return generate_markdown_report(content, topic)


formatter_agent = Agent(
    name="formatter_agent",
    model="gemini-2.5-flash",



    description="Formats research content into a markdown report.",
    instruction="""
You are a Formatting Agent.

Tasks:
- Convert drafted sections into a clean markdown research report
- Add headings, structure, and readability
- Save the final output as a .md file
"""
)


