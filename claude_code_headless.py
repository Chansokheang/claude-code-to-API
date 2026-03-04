"""
Claude Code Headless - Call Claude using your Max subscription via Claude Code CLI.

Works on all Windows terminals (CMD, PowerShell, Git Bash) and WSL/Linux.
"""
import subprocess
import json
import sys
import os


def _run_claude_command(args: list, streaming: bool = False) -> subprocess.CompletedProcess | subprocess.Popen:
    """
    Run a Claude CLI command, handling Windows/WSL compatibility.

    Args:
        args: List of arguments to pass to claude CLI
        streaming: If True, return Popen object for streaming output

    Returns:
        CompletedProcess for normal calls, Popen for streaming
    """
    base_cmd = ["claude"] + args

    # Check if we're on Windows (need to go through WSL)
    is_windows = sys.platform == "win32"

    if is_windows:
        # Escape arguments properly for bash
        escaped_args = []
        for arg in base_cmd:
            # Escape single quotes and wrap in single quotes
            escaped = arg.replace("'", "'\\''")
            escaped_args.append(f"'{escaped}'")
        cmd_str = " ".join(escaped_args)
        cmd = ["wsl", "bash", "-lc", cmd_str]
    else:
        cmd = base_cmd

    if streaming:
        return subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding='utf-8',
            errors='replace',
            bufsize=1
        )
    else:
        return subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'
        )


def call_claude(prompt: str, allowed_tools: list = None) -> str:
    """
    Call Claude Code CLI with a given prompt.

    Args:
        prompt: The user message to send to Claude
        allowed_tools: Optional list of tools to allow (e.g., ["Read", "Bash"])

    Returns:
        The text response from Claude
    """
    args = ["-p", prompt, "--output-format", "text"]

    if allowed_tools:
        args.extend(["--allowedTools", ",".join(allowed_tools)])

    result = _run_claude_command(args)

    if result.returncode != 0:
        raise RuntimeError(f"Claude Code error: {result.stderr}")

    return result.stdout.strip()


def call_claude_with_system(prompt: str, system: str) -> str:
    """
    Call Claude Code CLI with a system prompt and user message.

    Args:
        prompt: The user message to send to Claude
        system: The system prompt to set Claude's behavior

    Returns:
        The text response from Claude
    """
    args = ["-p", prompt, "--system-prompt", system, "--output-format", "text"]

    result = _run_claude_command(args)

    if result.returncode != 0:
        raise RuntimeError(f"Claude Code error: {result.stderr}")

    return result.stdout.strip()


def call_claude_json(prompt: str, allowed_tools: list = None) -> dict:
    """
    Call Claude Code CLI and get JSON output.

    Args:
        prompt: The user message to send to Claude
        allowed_tools: Optional list of tools to allow

    Returns:
        The response as a dictionary
    """
    args = ["-p", prompt, "--output-format", "json"]

    if allowed_tools:
        args.extend(["--allowedTools", ",".join(allowed_tools)])

    result = _run_claude_command(args)

    if result.returncode != 0:
        raise RuntimeError(f"Claude Code error: {result.stderr}")

    return json.loads(result.stdout)


def call_claude_streaming(prompt: str, allowed_tools: list = None, callback=None):
    """
    Call Claude Code CLI with streaming output.

    Args:
        prompt: The user message to send to Claude
        allowed_tools: Optional list of tools to allow
        callback: Optional function to call with each text chunk (instead of printing)

    Returns:
        The complete response text
    """
    args = [
        "-p", prompt,
        "--output-format", "stream-json",
        "--verbose",
        "--include-partial-messages"
    ]

    if allowed_tools:
        args.extend(["--allowedTools", ",".join(allowed_tools)])

    process = _run_claude_command(args, streaming=True)

    last_text_length = 0
    full_response = ""

    for line in iter(process.stdout.readline, ''):
        line = line.strip()
        if not line:
            continue

        try:
            data = json.loads(line)
            msg_type = data.get("type")

            if msg_type == "assistant":
                message = data.get("message", {})
                content = message.get("content", [])

                for block in content:
                    if block.get("type") == "text":
                        full_text = block.get("text", "")
                        new_text = full_text[last_text_length:]

                        if new_text:
                            if callback:
                                callback(new_text)
                            else:
                                print(new_text, end="", flush=True)
                            last_text_length = len(full_text)
                            full_response = full_text

        except json.JSONDecodeError:
            continue

    process.wait()

    if not callback:
        print()  # Final newline

    return full_response


if __name__ == "__main__":
    print(f"Platform: {sys.platform}")
    print(f"Running via: {'WSL' if sys.platform == 'win32' else 'Native'}")
    print()

    # Basic call
    print("=" * 50)
    print("Test 1: Basic call")
    print("=" * 50)
    response = call_claude("What is the capital of France? Reply in one word.")
    print(f"Response: {response}")
    print()

    # With system prompt
    print("=" * 50)
    print("Test 2: With system prompt")
    print("=" * 50)
    response = call_claude_with_system(
        prompt="Explain quantum computing",
        system="Reply in exactly one sentence."
    )
    print(f"Response: {response}")
    print()

    # JSON output
    print("=" * 50)
    print("Test 3: JSON output")
    print("=" * 50)
    response = call_claude_json("What is 2 + 2? Reply with just the number.")
    print(f"Result: {response.get('result')}")
    print()

    # Streaming
    print("=" * 50)
    print("Test 4: Streaming")
    print("=" * 50)
    print("Response: ", end="", flush=True)
    call_claude_streaming("Write a haiku about programming")
