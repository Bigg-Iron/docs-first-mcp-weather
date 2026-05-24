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
