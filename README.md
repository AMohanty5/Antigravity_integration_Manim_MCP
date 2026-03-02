# 🎬 Antigravity × Manim MCP Integration

An integration that connects **[Antigravity](https://antigravity.google)** (Google DeepMind's agentic AI coding assistant) with **[Manim](https://www.manim.community/)** (the mathematical animation engine) via the **Model Context Protocol (MCP)**.

This allows Antigravity to generate and render mathematical animations on-the-fly using natural language instructions.

---

## 📂 Project Structure

```
├── manim-mcp-server/        # Manim MCP server (stdio transport)
│   └── src/
│       └── manim_server.py  # MCP tool definitions
├── vector_transform.py      # Example: Linear algebra transformation animation
├── mcp_manim_installation.md # Setup & installation notes
└── media/                   # Rendered animation outputs
    └── videos/
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.12+**
- **Manim Community v0.20.1+** — `pip install manim`
- **MCP SDK** — `pip install mcp`
- **LaTeX distribution** (e.g. MiKTeX or TeX Live) for math rendering
- **Antigravity** — [Download](https://antigravity.google/download)

### Installation

1. **Clone this repository**
   ```bash
   git clone https://github.com/AMohanty5/Antigravity_integration_Manim_MCP.git
   cd Antigravity_integration_Manim_MCP
   ```

2. **Install Python dependencies**
   ```bash
   pip install manim mcp
   ```

3. **Configure Antigravity MCP**

   Add the following to your Antigravity MCP config (`~/.gemini/antigravity/mcp_config.json`):
   ```json
   {
     "mcpServers": {
       "manim-server": {
         "command": "python",
         "args": ["<path-to-repo>/manim-mcp-server/src/manim_server.py"],
         "env": {
           "MANIM_EXECUTABLE": "manim"
         }
       }
     }
   }
   ```

4. **Restart Antigravity** to load the new MCP server.

---

## 🛠️ Available MCP Tools

| Tool | Description |
|------|-------------|
| `execute_manim_code` | Accepts a Manim Python script as a string, renders the animation, and returns the result |
| `cleanup_manim_temp_dir` | Cleans up temporary directories created during rendering |

---

## 🎥 Demo — Vector Transformation

The included `vector_transform.py` demonstrates a **linear algebra matrix transformation**:

1. A 2D coordinate grid appears
2. Basis vectors **î** (red) and **ĵ** (blue) are drawn at the origin
3. The transformation matrix is displayed:

$$A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$$

4. The grid warps smoothly as both vectors transform to their new positions
5. New labels show **î′ = (2, 1)** and **ĵ′ = (1, 1)**

### Render it yourself

```bash
# Low quality (fast preview)
manim render -ql vector_transform.py VectorTransformationDemo

# High quality (1080p @ 60fps)
manim render -qh vector_transform.py VectorTransformationDemo
```

Output will be saved to `media/videos/vector_transform/`.

---

## 🧩 How It Works

```
┌────────────────┐    MCP (stdio)    ┌──────────────────┐    subprocess    ┌───────┐
│   Antigravity  │ ◄──────────────► │  manim_server.py  │ ──────────────► │ Manim │
│   (AI Agent)   │   JSON-RPC 2.0   │   (MCP Server)    │   CLI render    │  CLI  │
└────────────────┘                   └──────────────────┘                  └───────┘
```

1. **Antigravity** sends a Manim script to the `execute_manim_code` MCP tool
2. The **MCP server** writes the script to a temp file and invokes `manim render`
3. **Manim** renders the animation and saves the video to the `media/` directory
4. The server returns the result status back to Antigravity

---

## 📄 License

This project uses the [MIT License](manim-mcp-server/LICENSE.txt).
