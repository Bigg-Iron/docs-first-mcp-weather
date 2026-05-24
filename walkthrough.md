# Walkthrough - Docs-First MCP weather Server

We have successfully designed, built, and verified the docs-first Model Context Protocol (MCP) server. The server implements the "Sequential Documentation Extraction" concept perfectly to reduce context pollution and enhance agent efficiency.

## Changes Made

We created the following files to implement a modern, modular, production-grade Python package:

1. [pyproject.toml](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/pyproject.toml)
   - Configuration file declaring modern packaging standards (managed by `uv`).
   - Declares the project executable entrypoint `docs-first-mcp-weather = "docs_first_mcp_weather.server:main"`.
   - Lists necessary dependencies: `mcp` (official SDK) and `pydantic`.

2. **Documentation Database (Markdown Assets)**:
   - [skeleton.md (firecrawl)](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/data/firecrawl/skeleton.md) - High-level skeleton method mapping.
   - [app.extract.md (firecrawl)](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/data/firecrawl/app.extract.md) - Deep dive anatomy/data contract details.
   - [skeleton.md (weather_api)](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/data/weather_api/skeleton.md) - Weather API endpoint anatomy.
   - [current.md (weather_api)](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/data/weather_api/current.md) - Weather lookup reference.

3. **Python Server Modules**:
   - [\_\_init\_\_.py](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/__init__.py) - Standard init exposing main function.
   - [server.py](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/src/docs_first_mcp_weather/server.py) - Main logic using `FastMCP`.
     - Exposes tools: `search_docs_index`, `get_api_reference`.
     - Exposes resources: `docs://{technology}/skeleton` and `docs://{technology}/reference/{class_or_method}`.
     - Exposes prompt: `bridge-technologies` (designed for safe sequential integration).

4. **Automated Unit Tests**:
   - [test_server.py](file:///Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather/tests/test_server.py) - Pytest suite testing all core functionality, fallbacks, resources, and prompt rendering.

---

## Verification & Testing

### Automated Test Suite

We ran the complete unit test suite using `pytest` via `uv`:
```bash
uv run --with pytest pytest
```

All **6 tests passed** in **0.39s** with zero errors:

```text
============================= test session starts ==============================
platform darwin -- Python 3.13.13, pytest-9.0.3, pluggy-1.6.0
rootdir: /Users/lorenzobartolo/Documents/computing/docs-first-mcp-weather
configfile: pyproject.toml
plugins: anyio-4.13.0
collected 6 items

tests/test_server.py ......                                              [100%]

============================== 6 passed in 0.39s ===============================
```

### Manual Run

The executable runs perfectly:
```bash
uv run docs-first-mcp-weather
```
This boots up the Model Context Protocol stdio-based transport layer, ready to be configured in cursor, Claude Desktop, or any other MCP client.
