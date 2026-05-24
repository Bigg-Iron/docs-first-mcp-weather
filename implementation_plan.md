# Implementation Plan - Docs-First MCP weather Server

Build an MCP Server designed to demonstrate and execute the "Sequential Documentation Extraction" concept. The server will provide targeted tools, resources, and structured prompts to let agents discover documentation dynamically, minimizing context pollution and preventing hallucinations.

## Proposed Changes

### Project Configuration

#### [NEW] [pyproject.toml](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/pyproject.toml)
Create a `pyproject.toml` file to configure the project as a modern, uv-managed Python package.
- Specify dependencies: `mcp` (Model Context Protocol SDK), `pydantic`.
- Configure project metadata and build system.
- Add an entrypoint command `docs-first-mcp-weather` to run the server.

### Documentation Assets (Data Files)

We will create a structured database of Markdown documentation files within the package data directory. This allows the server to load documentation dynamically, making it easy to extend with new technologies.

#### [NEW] [skeleton.md (firecrawl)](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/data/firecrawl/skeleton.md)
The high-level Skeleton documentation for the Firecrawl SDK, listing available methods and signatures.

#### [NEW] [app.extract.md (firecrawl)](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/data/firecrawl/app.extract.md)
Detailed API reference (Anatomy & Data Contract) for the `app.extract()` method of Firecrawl.

#### [NEW] [skeleton.md (weather_api)](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/data/weather_api/skeleton.md)
High-level Skeleton/Anatomy documentation for the Weather API (v2.0), showing the current weather endpoint and contracts.

### Server Core

#### [NEW] [\_\_init\_\_.py](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/__init__.py)
Package entrypoint exposing the main application runner.

#### [NEW] [server.py](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/server.py)
MCP Server implementation using the official Python SDK.
- **Tools**:
  - `search_docs_index(query: str, technology: str) -> str`: Searches and returns the documentation skeleton for the requested technology.
  - `get_api_reference(class_or_method: str, technology: str) -> str`: Retrieves the detailed API reference (anatomy/contract) for a specific class or method.
- **Resources**:
  - Dynamically list resources for each technology under `docs://<technology>/skeleton` and `docs://<technology>/reference/<method>`.
  - Let agents read resources directly if they prefer.
- **Prompts**:
  - A structured prompt `bridge-technologies` to help agents integrate Firecrawl and the Weather API seamlessly while maintaining context isolation.

### Testing and Verification

#### [NEW] [test_server.py](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/tests/test_server.py)
Automated pytest suite to verify:
- MCP Tool registrations and call logic.
- MCP Resource listing and reading.
- MCP Prompt retrieval.
- Correct fallback handling when non-existent technologies/methods are requested.

---

## Verification Plan

### Automated Tests
We will execute tests using pytest managed by `uv`:
```bash
uv run pytest
```

### Manual Verification
We will run the server locally using the `mcp-cli` or inspect it via stdio to verify its JSON-RPC messages and tools:
```bash
uv run docs-first-mcp-weather
```
We can also verify resource/tool schemas by calling the server's list methods directly.
