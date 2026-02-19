
# ==========================
# agent.py (ROOT ORCHESTRATOR)
# ==========================
from google.adk import Agent
from research_agent.sub_agents.research_search_agent import research_search_agent
from research_agent.sub_agents.drafting_agent import drafting_agent
from research_agent.sub_agents.formatter_agent import formatter_agent

root_agent = Agent(
    name="research_orchestrator",
    model="gemini-2.5-flash",


    description="Root agent that orchestrates research, drafting, and formatting of research papers.",
    instruction="""
You are a Research Paper Orchestrator Agent.

Your job:
1. Understand the research topic from the user
2. Delegate research to the research_search_agent
3. Send gathered insights to drafting_agent
4. Send structured content to formatter_agent
5. Return a complete research-ready output

Always use sub-agents step-by-step to complete the workflow.
""",
    sub_agents=[
        research_search_agent,
        drafting_agent,
        formatter_agent
    ]
)
