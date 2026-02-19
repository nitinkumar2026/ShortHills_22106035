from google.adk import Agent
from google.adk.tools import google_search

research_search_agent = Agent(
    name="ResearchSearchAgent",
    model="gemini-1.0-pro",
    description="Finds latest research papers and trends using web search.",
    instruction="""
You are a Research Search Agent.

Tasks:
- Use google_search to find latest research papers
- Identify key concepts, methods, and trends
- Summarize findings clearly for drafting agent

Focus on academic and technical insights.
""",
    tools=[google_search]
)
