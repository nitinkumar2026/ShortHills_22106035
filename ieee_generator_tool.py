
# ==========================
# tools/ieee_generator_tool.py (CUSTOM TOOL 2)
# ==========================
def generate_ieee_sections(topic: str, research_summary: str) -> str:
    """
    Generates IEEE-style research paper sections.
    """
    sections = f"""
# Title: {topic}

## Abstract
This paper explores {topic}. {research_summary[:300]}

## Introduction
The field of {topic} has gained significant attention in recent years.

## Methodology
This study analyzes existing research trends and methodologies related to {topic}.

## Results and Discussion
Key insights derived from the research summary:
{research_summary}

## Conclusion
This research highlights the importance and future scope of {topic}.
"""
    return sections
