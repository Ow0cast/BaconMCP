# Bacon MCP

this is NOT production ready. there are NO safeguards. if you use this, you are responsible for any damage it may cause.

setup instructions:

```bash
# install uv
curl -LsSf https://astral.sh/uv/install.sh | sh
# clone the repo
git clone https://github.com/Ow0cast/BaconMCP.git
cd BaconMCP
# uv magic
uv sync
```

then in your claude config, add:

```json
{
  "mcpServers": {
    "bacon": {
      "command": "uv",
      "args": ["--directory", "/absolute/path/to/BaconMCP", "run", "python", "main.py"]
    }
  }
}
```