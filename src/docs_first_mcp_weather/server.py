import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from mcp.types import PromptMessage, TextContent

# Initialize FastMCP Server
mcp = FastMCP("docs-first-mcp-weather")

# Resolve package data directory containing Markdown documentation files
DATA_DIR = Path(__file__).parent / "data"

@mcp.tool()
def search_docs_index(query: str, technology: str) -> str:
    """
    Search the documentation index for a specific technology and query.
    Returns the high-level documentation skeleton.

    Args:
        query: The search term or topic (e.g. "scrape website data", "current weather by name").
        technology: The technology name (e.g. "firecrawl" or "weather_api").
    """
    tech_clean = technology.lower().strip()
    tech_dir = DATA_DIR / tech_clean
    skeleton_path = tech_dir / "skeleton.md"
    
    if not tech_dir.exists():
        available = [d.name for d in DATA_DIR.iterdir() if d.is_dir()]
        return f"Technology '{technology}' not found. Available technologies: {', '.join(available)}"
        
    if not skeleton_path.exists():
        return f"Skeleton documentation not found for technology '{technology}'."
        
    return skeleton_path.read_text(encoding="utf-8")


@mcp.tool()
def get_api_reference(class_or_method: str, technology: str) -> str:
    """
    Retrieve the detailed API reference (anatomy/contract) for a specific class or method.

    Args:
        class_or_method: The specific class or method name (e.g. "app.extract" or "current").
        technology: The technology name (e.g. "firecrawl" or "weather_api").
    """
    tech_clean = technology.lower().strip()
    tech_dir = DATA_DIR / tech_clean
    
    if not tech_dir.exists():
        available = [d.name for d in DATA_DIR.iterdir() if d.is_dir()]
        return f"Technology '{technology}' not found. Available technologies: {', '.join(available)}"
        
    ref_file = tech_dir / f"{class_or_method}.md"
    if not ref_file.exists():
        ref_file = tech_dir / f"{class_or_method.lower()}.md"
        
    if not ref_file.exists():
        # List other available references in the directory (excluding skeleton.md)
        refs = [f.stem for f in tech_dir.glob("*.md") if f.name != "skeleton.md"]
        return f"Reference for '{class_or_method}' not found in technology '{technology}'. Available references: {', '.join(refs)}"
        
    return ref_file.read_text(encoding="utf-8")


@mcp.resource("docs://{technology}/skeleton")
def get_skeleton_resource(technology: str) -> str:
    """
    Get the documentation skeleton for a specific technology as a resource.
    """
    tech_clean = technology.lower().strip()
    skeleton_path = DATA_DIR / tech_clean / "skeleton.md"
    
    if not skeleton_path.exists():
        raise ValueError(f"Skeleton documentation not found for technology '{technology}'")
        
    return skeleton_path.read_text(encoding="utf-8")


@mcp.resource("docs://{technology}/reference/{class_or_method}")
def get_reference_resource(technology: str, class_or_method: str) -> str:
    """
    Get the detailed API reference for a specific class or method as a resource.
    """
    tech_clean = technology.lower().strip()
    ref_file = DATA_DIR / tech_clean / f"{class_or_method}.md"
    if not ref_file.exists():
        ref_file = DATA_DIR / tech_clean / f"{class_or_method.lower()}.md"
        
    if not ref_file.exists():
        raise ValueError(f"Reference for '{class_or_method}' not found in technology '{technology}'")
        
    return ref_file.read_text(encoding="utf-8")


@mcp.prompt(
    name="bridge-technologies",
    description="Help agents integrate two technologies (like Firecrawl and Weather API) with strict context isolation."
)
def bridge_technologies(
    tech_a_name: str = "firecrawl",
    tech_a_context: str = "",
    tech_b_name: str = "weather_api",
    tech_b_context: str = "",
    integration_goal: str = "Scrape location names from a blog using Firecrawl and print the weather condition for each using the Weather API."
) -> list[PromptMessage]:
    """
    Prompt template to guide the integration of two technologies, ensuring strict contract compliance and zero context pollution.
    """
    # If contexts are empty, we try to load them from our local data to be helpful!
    if not tech_a_context:
        tech_a_clean = tech_a_name.lower().strip()
        ref_path = DATA_DIR / tech_a_clean / "app.extract.md"
        if ref_path.exists():
            tech_a_context = ref_path.read_text(encoding="utf-8")
        else:
            skeleton_path = DATA_DIR / tech_a_clean / "skeleton.md"
            if skeleton_path.exists():
                tech_a_context = skeleton_path.read_text(encoding="utf-8")
                
    if not tech_b_context:
        tech_b_clean = tech_b_name.lower().strip()
        ref_path = DATA_DIR / tech_b_clean / "current.md"
        if ref_path.exists():
            tech_b_context = ref_path.read_text(encoding="utf-8")
        else:
            skeleton_path = DATA_DIR / tech_b_clean / "skeleton.md"
            if skeleton_path.exists():
                tech_b_context = skeleton_path.read_text(encoding="utf-8")
                
    prompt_text = f"""You are an expert developer building an integration script.

You have been provided with documentation for two technologies:

=== Technology A: {tech_a_name} ===
{tech_a_context}

=== Technology B: {tech_b_name} ===
{tech_b_context}

Your goal is to build a robust Python integration script that achieves the following:
{integration_goal}

STRICT CONSTRAINTS:
1. Keep the data structures of each technology completely isolated from each other in your code until data transformation is explicitly required.
2. Adhere strictly to the input and output contracts shown in the documentation. Do not pass complex structures or lists where simple strings or queries are expected.
3. Handle any required data mapping explicitly (e.g. converting a dict item field to a query parameter).
4. Output a clean, robust, and well-commented Python script implementing the complete workflow.
"""
    return [
        PromptMessage(
            role="user",
            content=TextContent(type="text", text=prompt_text)
        )
    ]


def main():
    mcp.run()


if __name__ == "__main__":
    main()
