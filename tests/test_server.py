import pytest
from docs_first_mcp_weather.server import (
    search_docs_index,
    get_api_reference,
    get_skeleton_resource,
    get_reference_resource,
    bridge_technologies,
)

def test_search_docs_index_success():
    # Test valid technology firecrawl
    res = search_docs_index(query="scrape website data", technology="firecrawl")
    assert "FIRECRAWL SDK" in res
    assert "app.scrape_url" in res
    assert "app.extract" in res

    # Test valid technology weather_api
    res_weather = search_docs_index(query="current weather by name", technology="weather_api")
    assert "WEATHER API" in res_weather
    assert "api.weather.com" in res_weather

def test_search_docs_index_not_found():
    # Test invalid technology
    res = search_docs_index(query="anything", technology="unknown_tech")
    assert "Technology 'unknown_tech' not found" in res
    assert "firecrawl" in res
    assert "weather_api" in res

def test_get_api_reference_success():
    # Test valid technology and method
    res = get_api_reference(class_or_method="app.extract", technology="firecrawl")
    assert "FIRECRAWL EXTRACT" in res
    assert "LocationSchema" in res

    # Test case insensitivity and lower-case lookup
    res_lower = get_api_reference(class_or_method="APP.EXTRACT", technology="firecrawl")
    assert "FIRECRAWL EXTRACT" in res_lower

def test_get_api_reference_not_found():
    res = get_api_reference(class_or_method="app.non_existent", technology="firecrawl")
    assert "Reference for 'app.non_existent' not found" in res
    assert "app.extract" in res

def test_resources():
    # Test skeleton resource
    res = get_skeleton_resource(technology="firecrawl")
    assert "FIRECRAWL SDK" in res

    # Test reference resource
    res_ref = get_reference_resource(technology="firecrawl", class_or_method="app.extract")
    assert "FIRECRAWL EXTRACT" in res_ref

    # Test exceptions for non-existent resources
    with pytest.raises(ValueError):
        get_skeleton_resource(technology="non_existent")

    with pytest.raises(ValueError):
        get_reference_resource(technology="firecrawl", class_or_method="non_existent")

def test_bridge_technologies_prompt():
    messages = bridge_technologies(
        tech_a_name="firecrawl",
        tech_b_name="weather_api",
        integration_goal="Test integration goal"
    )
    assert len(messages) == 1
    assert messages[0].role == "user"
    
    prompt_text = messages[0].content.text
    assert "Technology A: firecrawl" in prompt_text
    assert "Technology B: weather_api" in prompt_text
    assert "Test integration goal" in prompt_text
    assert "STRICT CONSTRAINTS" in prompt_text
    # Should automatically load the context since it's empty
    assert "FIRECRAWL EXTRACT" in prompt_text
    assert "WEATHER API" in prompt_text
