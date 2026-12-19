# Project: DataOps AI Agent

## Objective

Build an interview-worthy Agentic AI system that investigates ETL pipeline failures using synthetic operational data, dynamically selects investigation tools, correlates evidence, identifies likely root causes, assesses downstream impact and recommends corrective actions.

The developer has approximately three years of data engineering experience and is transitioning into AI Engineering.

The primary objective is learning Agentic AI engineering through practical implementation, not merely completing the application.

## Technology stack

- Python
- Groq LLM (openai/gpt-oss-20b)
- LangChain
- LangGraph
- HuggingFace embeddings
- FAISS
- Pydantic
- Synthetic JSON and text data

Prefer free or locally available models.

## Study plan

### Day 1 — Agentic AI foundations (Completed)

- Synthetic operational data environment
- Python investigation functions
- LangChain tool decorators
- LLM tool binding
- Dynamic tool selection
- Manual multi-step execution loop
- Basic tool error recovery

### Day 2 — LangGraph (Current)

- State and state reducers
- Nodes
- Edges
- Conditional routing
- Graph compilation and execution
- Multi-step investigation using LangGraph

### Day 3 — Advanced capabilities

- RAG-based troubleshooting runbook retrieval
- Pydantic structured incident reports
- Reliability and evidence grounding
- Human-in-the-loop approval
- Agent evaluation
- Documentation and interview preparation

## Development instructions

- Implement only the feature explicitly requested.
- Do not independently implement future study plan topics.
- Inspect existing code before making changes.
- Reuse existing functions and tools wherever possible.
- Preserve tool_calling.py as a reference implementation of manual orchestration.
- Keep implementations simple, readable and modular.
- Avoid unnecessary abstractions and premature optimization.
- Explain important engineering decisions.
- Summarize modified files and reasons after implementation.
- Test changes wherever practical.
- Report known limitations and unresolved issues.
- Do not commit or push changes without explicit approval.
- Never expose API keys or confidential information.

## Learning methodology

ChatGPT is used for conceptual learning, architecture discussions and interview preparation.

Codex is used for repository inspection, code implementation, testing and debugging.

Implement concepts incrementally. Do not generate an entire feature when only one component has been requested.

## Agent reliability principles

- Never fabricate investigation evidence.
- Distinguish verified facts from hypotheses.
- Clearly communicate unavailable evidence.
- Treat tool failures as investigation observations where appropriate.
- Do not perform remediation without human approval.

## Scope restrictions

Do not introduce frontend frameworks, cloud deployment, Kubernetes, multi-agent architecture or real enterprise integrations unless explicitly requested.

Use synthetic data only.
