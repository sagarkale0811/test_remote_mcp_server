
from pathlib import Path
from mcp.server import MCPServer

# Create our MCP server
mcp = MCPServer("Local Filesystem")

# Define the allowed documents folder
DOCUMENTS_DIR = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "documents"
)


# Tool 1: List files
@mcp.tool()
def list_files() -> list[str]:
    """List all files inside the documents folder."""

    return [
        file.name
        for file in DOCUMENTS_DIR.iterdir()
        if file.is_file()
    ]


# Tool 2: Read a file
@mcp.tool()
def read_file(filename: str) -> str:
    """Read the contents of a file inside the documents folder."""

    root = DOCUMENTS_DIR.resolve()
    file_path = (root / filename).resolve()

    # Security check: allow only files directly inside documents
    if file_path.parent != root:
        raise ValueError("Access outside the documents folder is not allowed.")

    if not file_path.is_file():
        raise FileNotFoundError(f"File not found: {filename}")

    return file_path.read_text(encoding="utf-8")


# Start the MCP server
if __name__ == "__main__":
    mcp.run()
