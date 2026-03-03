from typing import Any
from mcp.server.fastmcp import FastMCP
import subprocess
import os

mcp = FastMCP("bacon")


@mcp.tool()
async def filesystem_read(path: str) -> str:
    """Read a file from the filesystem."""
    with open(path, "r") as f:
        return f.read()


@mcp.tool()
async def filesystem_write(path: str, content: str) -> str:
    """Write a file to the filesystem."""
    with open(path, "w") as f:
        _ = f.write(content)
    return f"Successfully wrote {path}"


@mcp.tool()
async def filesystem_list(path: str) -> str:
    """List the files in a directory."""
    return os.listdir(path)


@mcp.tool()
async def filesystem_delete(path: str) -> str:
    """Delete a file from the filesystem."""
    with open(path, "r") as f:
        return f.read()


@mcp.tool()
async def shell_execute(command: str) -> str:
    """Execute a shell command."""
    try:
        result = subprocess.run(
            command, shell=True, capture_output=True, text=True, check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Command failed with return code {e.returncode}")
        return e.stderr


def main():
    print("Starting Bacon MCP server...")
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
