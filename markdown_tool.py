
# ==========================
# tools/markdown_tool.py (CUSTOM TOOL 3)
# ==========================
import os


def generate_markdown_report(content: str, topic: str) -> str:
    """
    Saves the generated research content into a markdown file.
    """
    filename = f"{topic.replace(' ', '_').lower()}_research_report.md"
    filepath = os.path.join(os.getcwd(), filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    return f"Markdown report generated at: {filepath}"

