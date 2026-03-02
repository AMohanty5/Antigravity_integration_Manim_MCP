# Manim MCP Server — Installation & Setup

## Changes Performed

### 1. Cloned the Repository
```
git clone https://github.com/abhiemj/manim-mcp-server.git
```
Cloned into `c:\Users\user\Desktop\mcp\gemini\manim-mcp-server\`

### 2. Installed Python Dependencies
```
pip install manim mcp
```
- **`manim`** (v0.20.1) — the animation engine
- **`mcp`** — the Model Context Protocol SDK

### 3. Configured `mcp_config.json`
Updated `c:\Users\user\.gemini\antigravity\mcp_config.json` with:

```json
{
    "mcpServers": {
        "manim-server": {
            "command": "C:\\Users\\user\\AppData\\Local\\Programs\\Python\\Python312\\python.exe",
            "args": [
                "C:\\Users\\user\\Desktop\\mcp\\gemini\\manim-mcp-server\\src\\manim_server.py"
            ],
            "env": {
                "MANIM_EXECUTABLE": "manim"
            }
        }
    }
}
```

- Uses Python 3.12 at `C:\Users\user\AppData\Local\Programs\Python\Python312\python.exe`
- Points to `manim-mcp-server\src\manim_server.py`
- Sets `MANIM_EXECUTABLE` to `manim` (uses system PATH)
- Uses **stdio** transport

## Available MCP Tools

| Tool | Description |
|------|-------------|
| `execute_manim_code` | Executes Manim Python scripts and generates animation videos |
| `cleanup_manim_temp_dir` | Cleans up temporary directories created during execution |

## Post-Setup

> **Restart Antigravity** for the new MCP server configuration to take effect.
