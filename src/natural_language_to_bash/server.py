from mcp.server.mcpserver import MCPServer

from natural_language_to_bash.llm import translate

server = MCPServer("nl-to-bash")


@server.tool()
def suggest_command(task: str) -> str:
    """Suggest one bash command for a plain-English task. Does not run it."""
    return translate(task)


if __name__ == "__main__":
    server.run(transport="streamable-http", port=8100)