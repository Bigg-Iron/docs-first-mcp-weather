# docs-first-mcp-weather

## What is this?
An example MCP server that reduces context pollution and enhances agent efficiency.

## Example 1: weather forecast application 

In this scenario, an AI agent wants to build a script that uses **Firecrawl** to scrape a list of outdoor location names from a website and then passes those locations to a **Weather API** to check conditions.
Here is exactly how the MCP Server orchestrates its **Tools**, **Resources**, and **Context Isolation** to handle this multi-tech workflow without suffering from attention dilution or context poisoning.

## The Workflow Archetype: Sequential Documentation Extraction
Instead of giving the LLM all information up front, the MCP server forces a strict, step-by-step discovery process.
```
[Agent Query] ──> (Step 1: Check Firecrawl Skeleton) ──> (Step 2: Get Firecrawl Anatomy)
                                                                    │
[Final Output] <── (Step 4: Isolate Weather Schema) <── (Step 3: Check Weather Skeleton)

```
## Step 1: Discovering the Firecrawl "Skeleton"
The agent realizes it needs to scrape data, so it initiates a targeted search against your MCP server.
 * **Agent Action:** Calls tool search_docs_index(query="scrape website data", technology="firecrawl")
 * **MCP Server Response:** The server filters out thousands of lines of unneeded documentation and returns *only* a high-level table of contents and available endpoints (the **Skeleton**):
```markdown
### FIRECRAWL SDK (v1.0) - AVAILABLE METHODS
| Method | Description | Return Type |
| :--- | :--- | :--- |
| `app.scrape_url(url, params)` | Scrapes a single page for text/markdown. | Dict |
| `app.extract(url, schema)` | Extracts structured LLM-ready data via JSON schema. | Dict |

```
## Step 2: Extracting the Firecrawl "Anatomy" (Data Contract)
Seeing that app.extract() is the perfect method for getting structured location data, the agent requests the exact implementation detail.
 * **Agent Action:** Calls tool get_api_reference(class_or_method="app.extract", technology="firecrawl")
 * **MCP Server Response:** The server reads from its local cache and returns a **Resource** wrapped in a strict, isolated markdown context.
```markdown
### TECHNOLOGY CONTEXT: FIRECRAWL EXTRACT
[SYSTEM NOTE: Keep this data structure isolated from external APIs until data transformation is required.]

```python
# Initialization & Extraction Schema
from firecrawl import FirecrawlApp
from pydantic import BaseModel

app = FirecrawlApp(api_key="fc-xyz")

class LocationSchema(BaseModel):
    location_name: str

# Expected JSON Output Shape:
# { "success": True, "data": [{"location_name": "Yosemite Valley"}] }

```
```

---

## Step 3: Discovering the Weather "Skeleton" & "Anatomy"

Now that the agent knows exactly how Firecrawl will hand off the data, it pivots to the second technology. It repeats the discovery process for the Weather API.

* **Agent Action:** Calls tool `search_docs_index(query="current weather by name", technology="weather_api")`
* **MCP Server Response:** Rather than returning documentation for historical data, forecast models, or radar imagery, the server fetches *only* the specific endpoint syntax for a current weather lookup:

```markdown
### TECHNOLOGY CONTEXT: WEATHER API (v2.0)
[SYSTEM NOTE: This endpoint uses standard HTTP GET. It accepts city or location names as a string query parameter.]

```python
import requests

# Target Endpoint
url = "[https://api.weather.com/v2/current](https://api.weather.com/v2/current)"
params = {"q": "LOCATION_NAME", "key": "YOUR_API_KEY"}
response = requests.get(url, params=params).json()

# Expected JSON Input Contract:
# Expects a single string for 'q'. Does not accept lists or raw objects.

```
```

---

## Step 4: The Merging Prompt (Connecting the Dots)

The agent now holds two tiny, highly accurate code context snippets in its short-term memory. Because your MCP server has kept them cleanly isolated, there is zero context poisoning (e.g., the agent isn't trying to pass a Pydantic object directly into an HTTP query string).

The client leverages your server's structured prompt environment to generate the final bridge script:

```python
# ==========================================
# STEP 1: FIRECRAWL EXTRACTION (Python SDK)
# ==========================================
from firecrawl import FirecrawlApp
from pydantic import BaseModel
import requests

app = FirecrawlApp(api_key="fc-xyz")

class LocationSchema(BaseModel):
    location_name: str

# Scrape the blog/site for locations
scraped_result = app.extract("https://example-travel-blog.com", schema=LocationSchema)
locations = scraped_result.get("data", [])

# ==========================================
# STEP 2: DATA TRANSFORMATION & WEATHER API
# ==========================================
weather_url = "https://api.weather.com/v2/current"
weather_key = "weather-xyz"

for item in locations:
    # Safely extracting the exact string required by the Weather API contract
    name = item["location_name"] 
    
    weather_params = {"q": name, "key": weather_key}
    weather_data = requests.get(weather_url, params=weather_params).json()
    
    print(f"Weather for {name}: {weather_data.get('condition')}")

```
## Why This Flow Succeeds
 1. **The LLM Context Remained Under 1,000 Tokens:** Instead of reading massive HTML pages containing setup guides, pricing plans, and deployment logs, the model only read two specific code blocks.
 2. **No Hallucinations:** Because the exact Pydantic schema syntax for Firecrawl was explicitly served to the LLM via the MCP tool right before generating the code, the model couldn't guess or invent outdated SDK parameters.
 3. **Perfect Integration:** By making the agent look at the "Expected JSON Output Shape" of Firecrawl alongside the "Expected JSON Input Contract" of the Weather API, the agent wrote a flawless data translation step (name = item["location_name"]) on the very first try.
