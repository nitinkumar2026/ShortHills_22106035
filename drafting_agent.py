# ==========================
# sub_agents/drafting_agent.py
# ==========================
from google.adk import Agent
from tools.ieee_generator_tool import generate_ieee_sections


def ieee_tool_wrapper(topic: str, research_summary: str) -> str:
    return generate_ieee_sections(topic, research_summary)


drafting_agent = Agent(
    name="drafting_agent",
    model="gemini-2.5-flash",



    description="Generates structured research paper sections.",
    instruction="""
You are a Research Drafting Agent.

Based on the research summary provided:
- Generate Abstract
- Introduction
- Methodology
- Results (conceptual)
- Conclusion

Follow academic tone and IEEE-style structure.
"""

)