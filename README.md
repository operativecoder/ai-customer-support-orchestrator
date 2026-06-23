
# AI Customer Support Orchestrator

An intelligent multi-agent customer support workflow built using LangGraph, LangChain, and structured LLM outputs.

This project demonstrates how Large Language Models can be orchestrated using workflow engineering rather than relying on a single prompt.

---

## Problem Statement

Traditional customer support bots treat every customer query in the same way.

A customer may:

* Request a refund
* Ask for a return
* Submit a complaint
* Leave a product review
* Request a reorder

Routing every request through a single generic agent often produces poor results.

This project solves the problem by dynamically classifying customer intent and routing requests to specialized AI agents.

---

## Architecture

```text
                    ┌────────────────┐
                    │  User Query    │
                    └───────┬────────┘
                            │
                            ▼
                 ┌────────────────────┐
                 │ Classifier Agent   │
                 │ Intent Extraction  │
                 └─────────┬──────────┘
                           │
          ┌────────────────┼────────────────┐
          │                │                │
          ▼                ▼                ▼

    Refund Agent     Return Agent    Review Agent
          │                │                │
          ▼                ▼                ▼

   Structured      Structured      Structured
     Output          Output          Output

          └────────────────┬────────────────┘
                           ▼
                        Final State
```

---

## Features

### Intent Classification

The classifier identifies customer intent using structured outputs.

Supported categories:

* Refund
* Return
* Review
* Complaint
* Reorder

---

### Conditional Routing

The workflow dynamically routes requests to specialized agents using LangGraph conditional edges.

Example:

```text
Customer Query
       │
       ▼
Classifier
       │
       ├── Refund Agent
       ├── Return Agent
       ├── Review Agent
       ├── Complaint Agent
       └── Reorder Agent
```

---

### Structured Outputs

Each agent produces validated outputs using Pydantic schemas.

Example:

```python
class RefundSchema(BaseModel):
    refund_reason: str
    refund_summary: str
```

This ensures predictable and reliable responses.

---

### Context Extraction

The classifier extracts important context from customer queries and forwards only the relevant information to specialized agents.

This reduces token usage and improves agent performance.

---

## Example Query

Input:

```text
The product quality is terrible.
The screen is damaged.
I want to return the product.
```

Classifier Output:

```json
{
  "problem": "return",
  "extracted_context": "Customer received a damaged product and wants to return it due to poor quality."
}
```

Return Agent Output:

```json
{
  "return_reason": "Damaged product",
  "return_time": "Within return eligibility period"
}
```

---

## Tech Stack

* Python
* LangGraph
* LangChain
* Pydantic
* Gemini / OpenAI Models

---

## Skills Demonstrated

* Workflow Engineering
* Agent Orchestration
* State Management
* Conditional Routing
* Structured LLM Outputs
* Prompt Engineering
* Multi-Agent Systems

---

## Future Improvements

* Multi-intent Classification
* Parallel Agent Execution
* Response Aggregation Layer
* Human Escalation Workflow
* Customer History Memory
* FastAPI Backend
* Frontend Dashboard

---

## Why This Project Matters

Most AI projects stop at building a chatbot.

This project focuses on orchestrating specialized AI agents through a controlled workflow, bringing LLM applications closer to real-world customer support systems used in enterprises.

---

Built with LangGraph and a strong focus on workflow-driven AI systems.

<img width="692" height="456" alt="image" src="https://github.com/user-attachments/assets/d778d7bc-f521-4a1e-adf6-22cda1c8aef0" />

