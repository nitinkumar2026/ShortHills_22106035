
# ==========================
# README.md
# ==========================
"""
# Multi-Agent Research Paper Assistant (Google ADK)

## Description
A multi-agent system built using Google ADK that helps users:
- Search latest research papers
- Generate structured research drafts
- Format reports into markdown

## Architecture
- Root Agent: Research Orchestrator
- Sub-Agent 1: Research Search Agent (uses google_search)
- Sub-Agent 2: Drafting Agent
- Sub-Agent 3: Formatter Agent

## Setup Instructions
1. Create virtual environment:
   python -m venv .venv
   source .venv/bin/activate  (Mac/Linux)
   .venv\\Scripts\\activate (Windows)

2. Install dependencies:
   pip install -r requirements.txt

3. Add API key in .env:
   GOOGLE_API_KEY=your_api_key_here

4. Run the agent (from parent directory):
   adk run research_agent

OR
   adk web

## Tools Implemented
- google_search (mandatory)
- extract_pdf_text (custom)
- generate_ieee_sections (custom)
- generate_markdown_report (custom)
"""}