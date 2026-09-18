# 🧮 MCP Math AI Agent

An AI-powered mathematical reasoning agent built with **LangChain, Groq, and Model Context Protocol (MCP)**.

The agent understands a user's natural-language request, extracts the mathematical expression, and delegates the actual calculation to a dedicated **MCP Math Server**. This demonstrates how LLM agents can interact with external tools through MCP rather than performing every task directly inside the language model.

---

## 🚀 Overview

This project demonstrates a simple **tool-using AI agent architecture** using MCP.

Instead of asking the LLM to directly calculate a mathematical expression, the workflow separates **reasoning** from **execution**:

```text
User Query
    │
    ▼
┌─────────────────────┐
│   LLM Agent         │
│  Groq / Llama 3.1   │
└──────────┬──────────┘
           │
           │ Extract mathematical expression
           ▼
┌─────────────────────┐
│    MCP Client       │
│ LangChain MCP       │
│     Adapter         │
└──────────┬──────────┘
           │
           │ stdio
           ▼
┌─────────────────────┐
│    MCP Server       │
│      Math           │
└──────────┬──────────┘
           │
           ▼
 mathematical_expression_solver
           │
           ▼
      Calculation
           │
           ▼
      Final Answer
```

---

## ✨ Features

* 🤖 **LLM-powered agent** using Groq's Llama 3.1 model
* 🔧 **Custom MCP server** for mathematical computation
* 🔌 **Tool calling through MCP**
* 🔄 **Agent → tool → result workflow**
* ⚡ **Asynchronous execution** using Python `asyncio`
* 🧩 **LangChain MCP Adapter** for connecting the agent to MCP tools
* 🖥️ **stdio transport** for communication between the agent and MCP server
* 🔐 Environment-variable based API key configuration

---

## 🛠️ Tech Stack

| Technology                 | Purpose                                   |
| -------------------------- | ----------------------------------------- |
| **Python**                 | Core programming language                 |
| **LangChain**              | AI agent orchestration                    |
| **Groq**                   | LLM inference                             |
| **Llama 3.1 8B Instant**   | Language model                            |
| **MCP**                    | Tool integration protocol                 |
| **FastMCP**                | MCP server implementation                 |
| **LangChain MCP Adapters** | MCP ↔ LangChain integration               |
| **python-dotenv**          | Environment variable management           |
| **asyncio**                | Asynchronous execution                    |
| **uv**                     | Python package and environment management |

---

## 📁 Project Structure

```text
MCP-Math-AI-Agent/
│
├── main.py              # AI agent and MCP client
├── mcp_server.py        # MCP math server and tool
├── pyproject.toml       # Project configuration and dependencies
├── uv.lock              # Locked dependency versions
├── .python-version      # Python version configuration
├── .gitignore
└── README.md
```

---

## 🔄 How It Works

### 1. User provides a mathematical query

The user sends a natural-language request containing a mathematical expression.

Example:

```text
Calculate (25 + 15) * 2
```

### 2. The LLM interprets the request

The Groq-hosted Llama model receives the query and is instructed to identify the mathematical expression.

The agent is configured with a system prompt that tells it to extract the expression and send it to the math tool in string format.

### 3. MCP client connects to the server

The LangChain `MultiServerMCPClient` launches the MCP server using:

```text
stdio
```

The MCP server is started as a separate Python process:

```text
python mcp_server.py
```

### 4. MCP exposes the math tool

The server registers a mathematical tool:

```python
@mcp.tool()
def mathematical_expression_solver(a: str) -> int:
    """solve the mathematical equation"""
    return int(eval(a))
```

The tool receives the mathematical expression as a string and returns the calculated result.

### 5. Agent receives the tool result

The agent automatically executes the tool and receives the result.

The final response is then printed to the terminal.

---

## ⚙️ Installation

### Prerequisites

Make sure you have:

* Python **3.13+**
* A **Groq API key**
* `uv` installed

### Clone the repository

```bash
git clone https://github.com/Rishabh23-Codes/MCP-Math-AI-Agent.git

cd MCP-Math-AI-Agent
```

### Install dependencies

If you are using `uv`:

```bash
uv sync
```

The project dependencies include LangChain, LangChain Groq, LangChain MCP Adapters, MCP CLI, and python-dotenv.

---

## 🔑 Environment Setup

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace:

```text
your_groq_api_key
```

with your actual Groq API key.

> ⚠️ Never commit your `.env` file or expose your API key publicly.

---

## ▶️ Running the Agent

Run the main application:

```bash
uv run main.py
```

The application will start the MCP server automatically through the configured stdio connection.

You do **not** need to manually start `mcp_server.py` separately when running `main.py`.

---

## 🧪 Example

The agent can process a mathematical expression such as:

```text
Calculate (10 + 20) * 3
```

The internal workflow is:

```text
Natural Language Query
        ↓
      LLM
        ↓
Extract Expression
        ↓
   MCP Client
        ↓
    MCP Server
        ↓
Math Solver Tool
        ↓
      Result
        ↓
   Final Response
```

Example result:

```text
90
```

---

## 🧠 Key Concepts Demonstrated

### Model Context Protocol (MCP)

MCP provides a standardized way for an AI application to interact with external tools and services.

In this project:

```text
AI Agent
   │
   ▼
MCP Client
   │
   ▼
MCP Server
   │
   ▼
Math Tool
```

The mathematical computation is therefore separated from the LLM itself.

### Tool-Based AI Agents

The project demonstrates an important agent pattern:

```text
Reason → Select Tool → Execute Tool → Observe Result → Respond
```

Rather than relying solely on the model's generated answer, the agent can delegate a specific operation to an external tool.

### Separation of Responsibilities

The project separates:

**Agent**

* Understands the user request
* Extracts the mathematical expression
* Determines when the math tool should be used

**MCP Server**

* Provides the mathematical capability
* Executes the expression
* Returns the result

This separation makes it easier to add additional tools in the future.

---

## 🔮 Future Improvements

Possible extensions include:

* [ ] Add more mathematical tools such as `add`, `subtract`, `multiply`, and `divide`
* [ ] Add support for algebraic equation solving
* [ ] Add symbolic mathematics using SymPy
* [ ] Add step-by-step mathematical explanations
* [ ] Add multiple MCP servers
* [ ] Add additional tools such as web search or database access
* [ ] Improve error handling for invalid expressions
* [ ] Replace `eval()` with a safer mathematical expression parser
* [ ] Add a web interface using Streamlit
* [ ] Add conversation memory
* [ ] Add automated tests

---

## ⚠️ Security Note

The current MCP server evaluates the received expression using Python's `eval()`.

```python
return int(eval(a))
```

This implementation is intended as a **learning/demo project** and should not be exposed directly to untrusted user input in a production environment.

For production use, replace `eval()` with a restricted mathematical expression parser such as a safe AST-based evaluator or a symbolic mathematics library.

---

## 📚 Learning Goals

This project was built to explore:

* AI agents
* LLM tool calling
* Model Context Protocol (MCP)
* MCP client/server architecture
* LangChain agent development
* External tool integration
* Asynchronous Python
* Agentic workflows

---

## 👨‍💻 Author

**Rishabh**

Physics → AI/ML | AI Engineer

Interested in:

* Generative AI
* LLM Applications
* AI Agents
* MCP
* RAG
* Multimodal AI
* AI Product Engineering

### Connect

* GitHub: https://github.com/Rishabh23-Codes
* LeetCode: https://leetcode.com/u/Rishabh3297/

---

## ⭐ If You Find This Useful

If this project helps you understand MCP-based AI agents, consider giving the repository a ⭐.

**Repository:**
https://github.com/Rishabh23-Codes/MCP-Math-AI-Agent
