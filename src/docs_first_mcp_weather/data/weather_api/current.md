### API REFERENCE: WEATHER API CURRENT WEATHER
[SYSTEM NOTE: This endpoint uses standard HTTP GET. It accepts city or location names as a string query parameter.]

```python
import requests

# Target Endpoint
url = "https://api.weather.com/v2/current"
params = {"q": "LOCATION_NAME", "key": "YOUR_API_KEY"}
response = requests.get(url, params=params).json()

# Expected JSON Input Contract:
# Expects a single string for 'q'. Does not accept lists or raw objects.
```
