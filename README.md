# DataOps AI Agent — Intelligent Pipeline Failure Investigation

An AI-powered agent that investigates data pipeline failures using execution logs, pipeline dependencies, table metadata and troubleshooting information.

The project explores how LLMs can use Python tools to retrieve real information, investigate technical problems and generate evidence-based explanations.

> **Project status:** In development — Day 1: Synthetic data environment and basic LLM tool calling.

## 1. Problem Statement

Data engineers often spend time investigating pipeline failures by manually checking execution logs, upstream dependencies, table schemas and troubleshooting documentation.

This project aims to build an AI agent that can assist with this investigation.

For example:

**User query:**

"Why did the customer_transactions pipeline fail, and which downstream pipelines are affected?"

The intended agent workflow is to:
1. Inspect pipeline execution logs.
2. Identify upstream and downstream dependencies.
3. Inspect table schemas and schema history.
4. Retrieve relevant troubleshooting documentation.
5. Correlate the available evidence.
6. Identify a likely root cause.
7. Explain its findings and recommend corrective actions.

The agent must distinguish verified facts from hypotheses and recommendations. It should not invent evidence.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Groq API | LLM inference |
| LangChain | LLM integration and tool calling |
| LangGraph | Planned agent orchestration |
| NetworkX | Planned dependency graph representation |
| HuggingFace Embeddings | Planned document embeddings |
| FAISS | Planned vector storage |
| Pydantic | Planned structured incident reports |
| JSON / TXT | Synthetic logs, metadata and runbooks |

## 3. Current Implementation

### A. Synthetic Data Environment

A miniature data engineering environment has been created using synthetic data.

**Pipeline execution logs**

Location: `data/logs/`

Currently includes execution records for `customer_transactions`, covering:
- Successful execution.
- Missing-column failure.
- Database connection timeout.

**Pipeline dependencies**

Location: `data/metadata/pipeline_dependencies.json`

The dependency definitions cover five pipelines:

- `customer_master`
- `transaction_source`
- `customer_transactions`
- `daily_revenue`
- `customer_analytics`

The dependency relationships allow the application to retrieve direct upstream and downstream dependencies.

**Table metadata**

Location: `data/metadata/table_metadata.json`

Contains:
- Table names.
- Column names.
- Data types.
- Schema versions.
- Schema change history.

**Troubleshooting documentation**

Location: `data/runbooks/`

Contains synthetic troubleshooting documentation for:
- Schema mismatch.
- Missing columns.
- Database connection timeout.
- Upstream pipeline failure.
- Data quality failure.

### B. Python Investigation Tools

Independent Python functions have been implemented to retrieve information from the synthetic environment.

| Tool module | Responsibility |
|---|---|
| `log_analyzer.py` | Retrieve pipeline execution logs |
| `dependency_analyzer.py` | Retrieve upstream and downstream dependencies |
| `metadata_inspector.py` | Retrieve table metadata and schema history |

### C. LLM Integration

The project uses Groq through LangChain's `ChatGroq` integration.

Current implementation includes:
- Loading API credentials using `python-dotenv`.
- Initializing the LLM.
- Defining Python functions as LangChain tools using `@tool`.
- Binding multiple tools to the LLM.
- Allowing the LLM to select tools and generate their arguments.
- Executing selected tools through Python.
- Returning tool results using LangChain's `ToolMessage`.
- Passing tool results back to the LLM for interpretation.

### D. Tool Registry

A central tool registry maps tool names returned by the LLM to their corresponding Python functions.

This allows the application to execute the requested tool dynamically rather than assuming that the LLM will always select the same function.

The current tool set includes:

- `inspect_pipeline_logs`
- `inspect_upstream_dependencies`
- `inspect_downstream_dependencies`
- `inspect_table_metadata`
- `inspect_schema_history`

### E. Current Agent Workflow

The basic tool-calling workflow is:

1. User submits an investigation request.
2. LLM receives the available tool definitions.
3. LLM selects a tool and generates its arguments.
4. Python executes the selected tool.
5. Tool output is returned as a `ToolMessage`.
6. LLM receives the tool results and generates a response.

The next implementation step is an automatic execution loop that allows the LLM to request additional tools across multiple rounds of investigation.

## 4. Project Structure

Current working structure (subject to evolution):

```text
dataops-ai-agent/
│
├── data/
│   ├── logs/
│   │   └── customer_transactions.json
│   │
│   ├── metadata/
│   │   ├── pipeline_dependencies.json
│   │   └── table_metadata.json
│   │
│   ├── runbooks/
│   │   ├── schema_mismatch.txt
│   │   ├── missing_column.txt
│   │   ├── database_connection_timeout.txt
│   │   ├── upstream_pipeline_failure.txt
│   │   └── data_quality_failure.txt
│   │
│   └── test_cases/
│
├── tools/
│   ├── log_analyzer.py
│   ├── dependency_analyzer.py
│   └── metadata_inspector.py
│
├── utils/
│   └── agent_tools.py
│
├── llm_setup.py
├── tool_calling.py
├── main.py
├── .env
├── .gitignore
└── README.md
```

## 5. Setup

### Prerequisites

- Python 3.10+
- A Groq API key

### Install dependencies

```bash
pip install langchain langchain-groq python-dotenv
```

### Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Do not commit `.env` or expose API credentials.

Add the following to `.gitignore`:

```gitignore
.env
__pycache__/
*.py[cod]
```

### Run the current implementation

The current standalone scripts can be executed directly:

```bash
python llm_setup.py
```

```bash
python tool_calling.py
```

Run them from the project root so that Python imports and relative data paths resolve correctly.

## 6. Upcoming Development

The following components are planned but not yet implemented:

- [ ] Automatic multi-round tool execution loop.
- [ ] LangGraph agent state management.
- [ ] Agent and tool execution nodes.
- [ ] Conditional routing and investigation workflow.
- [ ] Evidence correlation across multiple tools.
- [ ] Runbook retrieval using RAG and FAISS.
- [ ] Structured incident reports using Pydantic.
- [ ] Error handling and validation.
- [ ] Human approval before simulated remediation.
- [ ] Evaluation against known pipeline failure scenarios.

## 7. Learning Objectives

This project is also a practical learning exercise in AI Engineering.

Key concepts being explored:

1. LLM API integration.
2. Function and tool calling.
3. Dynamic tool selection.
4. Agent execution loops.
5. LangGraph orchestration.
6. State management and conditional routing.
7. Retrieval-Augmented Generation.
8. Embeddings and vector search.
9. Structured outputs with Pydantic.
10. Human-in-the-Loop workflows.
11. Error handling and agent evaluation.

## 8. Project Scope

This is an educational MVP built using synthetic data.

It does not connect to real enterprise infrastructure, production pipeline logs or internal company systems.

The immediate priority is to understand and implement the agentic workflow before adding production-level refinements or additional infrastructure.

**End goal:** Build an AI agent capable of investigating data pipeline failures through dynamically selected tools, evidence-based reasoning and structured investigation reports.