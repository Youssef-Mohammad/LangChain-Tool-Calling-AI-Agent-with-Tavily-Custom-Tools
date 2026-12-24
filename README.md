# LangChain Tool-Calling AI Agent with Tavily & Custom Tools

A Python project that builds a tool-calling **AI Agent** using **LangChain** capable of reasoning through user requests, searching the live web with **Tavily**, and executing **custom Python tools** to complete multi-step tasks.

## Overview

Instead of generating a single static completion from parametric memory, this agent runs a **thought → tool call → observation → response** loop:

1. **Web Search (`Tavily`):** Searches the live web for up-to-date facts, documentation, news, and verifiable references.
2. **Custom Python Tools:** Wraps domain-specific Python functions as LangChain tools (with typed schemas and docstrings) so the agent knows when and how to invoke them.
3. **LLM Reasoning & Tool Orchestration (`LangChain`):** Connects an LLM (such as Groq's `llama-3.3-70b-versatile` or `openai/gpt-oss-20b` via `langchain-groq`) to registered tools, decides which tool(s) to call, inspects outputs, and synthesizes a final answer.

## Project Structure

```text
.
├── .env.example          # API key template
├── requirements.txt      # Python dependencies
├── tools.py              # Custom LangChain tool definitions & Tavily search setup
├── agent.py              # Agent initialization, prompt/memory config, and CLI chat loop
└── README.md
