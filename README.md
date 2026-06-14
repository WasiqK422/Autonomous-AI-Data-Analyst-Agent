# Autonomous AI Data Analyst Agent

An end-to-end autonomous automation system that translates natural language prompts into deep spreadsheet insights.

## Architecture
- **Orchestration:** n8n Workflow
- **AI Engine:** Groq LLM (Dynamic Python/Pandas code generation)
- **Execution Layer:** Flask API deployed on AWS EC2 (Isolated Linux Sandbox)
- **Data Source:** Google Sheets API