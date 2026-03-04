# Claude Code Headless

Call Claude programmatically using your **Claude Max subscription** via Claude Code CLI - no API key required.

## Overview

This project provides a Python wrapper around Claude Code's headless mode, allowing you to integrate Claude into your Python scripts without paying for API credits. It uses your existing Claude Max subscription.

## Requirements

- Python 3.10+
- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) installed
- Claude Max subscription (logged in via `claude login`)
- WSL (Windows Subsystem for Linux) if running on Windows

## Installation

1. Install Claude Code CLI:
```bash
npm install -g @anthropic-ai/claude-code
```

2. Login to Claude:
```bash
claude login
```

3. Clone or copy `claude_code_headless.py` to your project.

## Usage

### Basic Call

```python
from claude_code_headless import call_claude

response = call_claude("What is the capital of France?")
print(response)  # Paris
```

### With System Prompt

```python
from claude_code_headless import call_claude_with_system

response = call_claude_with_system(
    prompt="Explain quantum computing",
    system="You are a teacher explaining to a 10-year-old."
)
print(response)
```

### JSON Output

```python
from claude_code_headless import call_claude_json

response = call_claude_json("What is 2 + 2? Reply with just the number.")
print(response["result"])  # 4
```

### Streaming Output

```python
from claude_code_headless import call_claude_streaming

# Print as it streams
call_claude_streaming("Write a poem about coding")

# Or use a callback
def my_callback(chunk):
    # Process each chunk
    print(f"Got: {chunk}")

call_claude_streaming("Write a poem", callback=my_callback)
```

### With Allowed Tools

```python
from claude_code_headless import call_claude

# Allow Claude to read files
response = call_claude(
    "Summarize the contents of README.md",
    allowed_tools=["Read"]
)
```

Available tools: `Read`, `Edit`, `Write`, `Bash`, `Glob`, `Grep`, `WebSearch`, `WebFetch`

## API Reference

### `call_claude(prompt, allowed_tools=None) -> str`

Basic call to Claude.

| Parameter | Type | Description |
|-----------|------|-------------|
| `prompt` | str | The message to send to Claude |
| `allowed_tools` | list | Optional list of tools to allow |

**Returns:** Text response from Claude

### `call_claude_with_system(prompt, system) -> str`

Call with a system prompt to set Claude's behavior.

| Parameter | Type | Description |
|-----------|------|-------------|
| `prompt` | str | The message to send to Claude |
| `system` | str | System prompt to set behavior |

**Returns:** Text response from Claude

### `call_claude_json(prompt, allowed_tools=None) -> dict`

Get full JSON response including metadata.

| Parameter | Type | Description |
|-----------|------|-------------|
| `prompt` | str | The message to send to Claude |
| `allowed_tools` | list | Optional list of tools to allow |

**Returns:** Dictionary with full response including:
- `result`: The text response
- `usage`: Token usage statistics
- `duration_ms`: Response time
- `session_id`: Session identifier

### `call_claude_streaming(prompt, allowed_tools=None, callback=None) -> str`

Stream response with real-time output.

| Parameter | Type | Description |
|-----------|------|-------------|
| `prompt` | str | The message to send to Claude |
| `allowed_tools` | list | Optional list of tools to allow |
| `callback` | function | Optional function called with each text chunk |

**Returns:** Complete response text

## Platform Support

| Platform | Support |
|----------|---------|
| Windows (CMD) | Via WSL |
| Windows (PowerShell) | Via WSL |
| Windows (Git Bash) | Via WSL |
| WSL | Native |
| Linux | Native |
| macOS | Native |

## How It Works

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  Python Script  │────▶│  Claude Code    │────▶│  Claude API     │
│                 │     │  CLI (-p mode)  │     │  (Max Sub)      │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

On Windows, commands are routed through WSL:
```
Python ──▶ WSL ──▶ bash ──▶ claude CLI ──▶ Claude
```

## Comparison: API vs Claude Code Headless

| Feature | Claude API | Claude Code Headless |
|---------|------------|---------------------|
| Cost | Pay per token | Included in Max subscription |
| Setup | API key required | Just login |
| Streaming | Native support | Via CLI flags |
| Tools | Manual implementation | Built-in (Read, Edit, Bash, etc.) |
| Best for | Production apps | Scripts, automation, testing |

## Limitations

- Streaming may buffer on Windows terminals due to WSL layer
- Requires Claude Code CLI to be installed and logged in
- Not suitable for high-throughput production use (use API instead)

## Troubleshooting

### "claude: command not found"

Make sure Claude Code is installed and in your PATH:
```bash
npm install -g @anthropic-ai/claude-code
claude --version
```

### WSL errors on Windows

Ensure WSL is installed and has a default distribution:
```powershell
wsl --install
wsl --set-default Ubuntu
```

### Encoding errors

The script handles UTF-8 encoding automatically. If you still see issues, ensure your terminal supports UTF-8.

## License

MIT
