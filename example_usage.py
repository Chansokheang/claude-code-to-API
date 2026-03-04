"""
Example usage of claude-code-headless package.

Install from PyPI:
    pip install claude-code-headless

Requirements:
    - Claude Code CLI installed (npm install -g @anthropic-ai/claude-code)
    - Logged in (claude login)
    - WSL on Windows
"""
from claude_code_headless import call_claude, call_claude_json, ClaudeClient


# # Example 1: Simple question
# print("Example 1: Simple question")
# response = call_claude("What is Python?", model="haiku")
# print(f"Answer: {response}\n")


# # Example 2: Using ClaudeClient with custom settings
# print("Example 2: ClaudeClient with system prompt")
# client = ClaudeClient(
#     model="sonnet",
#     default_system="You are a helpful coding assistant. Be concise."
# )
# response = client.ask("How do I read a file in Python?")
# print(f"Answer: {response}\n")


# Example 3: Get JSON response with metadata
print("Example 3: JSON response with usage stats")
data = call_claude_json("What is 10 * 5?", model="haiku")
print(f"Result: {data['result']}")
print(f"Tokens used: {data['usage']['output_tokens']} output tokens")
print(f"Duration: {data['duration_ms']}ms\n")


# Example 4: Use tools (e.g., read files)
print("Example 4: Using Bash tool")
response = call_claude(
    "What is today's date? Use the date command.",
    allowed_tools=["Bash"],
    model="haiku"
)
print(f"Answer: {response}\n")


print("Done!")
