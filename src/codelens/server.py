"""My first MCP server: lets an AI assistant look at a code folder."""
from pathlib import Path

from mcp.server.mcpserver import MCPServer

mcp = MCPServer("codelens")
SKIP = {".git", "node_modules", "__pycache__", ".venv"}


def code_files(folder: str):
    """All .py / .js files in a folder, ignoring junk folders."""
    for p in Path(folder).rglob("*"):
        if p.suffix in (".py", ".js","html") and not set(p.parts) & SKIP:
            yield p


@mcp.tool()
def count_lines(folder: str = ".") -> dict:
    """Count lines of code in Python and JavaScript files."""
    totals = {}
    for p in code_files(folder):
        totals[p.suffix] = totals.get(p.suffix, 0) + len(p.read_text(errors="ignore").splitlines())
    return totals


@mcp.tool()
def find_todos(folder: str = ".") -> list[str]:
    """Find TODO comments, returned as 'file:line: text'."""
    found = []
    for p in code_files(folder):
        for n, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            if "TODO" in line and ("#" in line or "//" in line):
                found.append(f"{p}:{n}: {line.strip()}")
    return found


def main():
    mcp.run()  # talks to the AI app over stdio


if __name__ == "__main__":
    main()
