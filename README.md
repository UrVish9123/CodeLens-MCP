# CodeLens MCP (learning project)

While studying modern AI tooling I wanted to understand **MCP (Model Context Protocol)**, the standard way AI assistants like Claude connect to tools. So I built a tiny MCP server.

It gives an AI assistant two tools:
- `count_lines`: counts lines of Python/JavaScript code in a folder
- `find_todos`: lists TODO comments with file and line number

## Run it
```bash
pip install -e ".[dev]"
pytest
python -m codelens
```

To use it in Claude Desktop, add this to the config file:
```json
{ "mcpServers": { "codelens": { "command": "python", "args": ["-m", "codelens"] } } }
```
Then ask Claude: "Use codelens to find the TODOs in /path/to/my/project".

## What I learned
- MCP lets you write a tool once and use it from any AI app that supports the standard.
- In Python, a normal function with type hints and a docstring becomes a tool; the AI reads the docstring to decide when to call it.
- The server talks to the AI app over stdio (standard input/output).
- I wrote unit tests with pytest and used `tmp_path` to test on temporary fake projects.

## Ideas to improve
- Stop the AI from reading folders outside the project (security)
- Add more languages, and a complexity checker
