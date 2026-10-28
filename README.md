# AgentBridge

**AgentBridge** is an **LLM-powered integration layer** that enables AI agents to safely and reliably interact with **enterprise backend systems** through structured tools and clean APIs.

It bridges **natural language intent** and **enterprise-grade services** (CRM, ticketing, ERP, etc.) while enforcing **clear boundaries, control, and decoupling**.

> Think of AgentBridge as the glue between LLM agents and real-world enterprise systems.

---

# Folder Structure

```
AGENTBRIDGE/
│
├── app/
│   ├──__init__.py
│   ├── main.py
│   ├── lifespan.py
│   │
│   ├── api/
│   │   ├── health.py
│   │   ├── agent.py
│   │   └── admin.py
│   │
│   ├── schemas/
│   │   ├── agent.py
│   │   ├── tool.py
│   │   └── messages.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── logging.py
│   │   ├── tracing.py
│   │   └── exceptions.py
│   │
│   ├── llm/
│   │   ├── base.py
│   │   ├── openai_client.py
│   │   ├── ollama_client.py
│   │   └── hf_client.py
│   │
│   ├── agents/
│   │   ├── base.py
│   │   ├── planner.py
│   │   ├── executor.py
│   │   └── router.py
│   │
│   ├── tools/
│   │   ├── base.py
│   │   ├── registry.py
│   │   ├── crm_tool.py
│   │   └── mock_tool.py
│   │
│   ├── orchestration/
│   │   ├── controller.py
│   │   ├── state.py
│   │   └── policies.py
│   │
│   └── utils/
│       ├── ids.py
│       └── timing.py
│
├── tests/
│   ├── test_agent_api.py
│   ├── test_planner.py
│   └── test_tool_registry.py
│
├── ui/
│   ├── gradio_app.py
│   └── README.md
│
├── docker-compose.yml
├── Dockerfile
│
├── README.md
├── pyproject.toml          ← ⭐ UV-managed
├── uv.lock                 ← ⭐ UV lockfile
│
├── .gitignore
└── .env
```