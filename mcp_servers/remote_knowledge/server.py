
from pathlib import Path
from fastmcp import FastMCP

# 1. Initialize MCP server
mcp = FastMCP("Remote Knowledge Server")

# 2. Define documents directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DOCUMENTS_DIR = PROJECT_ROOT / "data" / "documents"


# 3. Tool: List knowledge files
@mcp.tool()
def list_knowledge_files() -> list[str]:
    """List all available knowledge documents."""

    files = []

    for file in DOCUMENTS_DIR.glob("*.txt"):
        files.append(file.name)

    return files


# 4. Tool: Search knowledge
@mcp.tool()
def search_knowledge(query: str) -> list[dict]:
    """Search for a keyword inside knowledge documents."""

    results = []

    for file in DOCUMENTS_DIR.glob("*.txt"):
        content = file.read_text(encoding="utf-8")

        if query.lower() in content.lower():
            results.append({
                "filename": file.name,
                "content": content
            })

    return results


# 5. Start HTTP MCP server
if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000
    )
