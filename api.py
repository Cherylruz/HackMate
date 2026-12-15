from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import subprocess

# Input validation rules for the tool endpoint
VALID_TOOLS = {"nmap", "ping", "whois", "dns"}
TARGET_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.-]{0,252}$")  # hostname or IPv4 only

app = Flask(__name__)
CORS(app)  # enable CORS for frontend ↔ backend

# Prompt template for HackMate
PROMPT_TEMPLATE = """
You are HackMate, an AI penetration testing assistant.
Always reply in this format:

Command: <only the correct command>
Explanation: <1-2 simple beginner-friendly sentences>

If tool output is given, explain it briefly in 2-3 lines.
User Query: {query}
"""

# Chat Endpoint (AI interaction)
@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message', '')

    prompt = PROMPT_TEMPLATE.format(query=user_input)

    # Run Ollama with TinyLlama or Gemma
    result = subprocess.run(
        ["ollama", "run", "tinyllama"],  # change "tinyllama" to "gemma:2b" if needed
        input=prompt,
        text=True,
        capture_output=True
    )

    return jsonify({"response": result.stdout.strip()})

# Tool Execution Endpoint (C++ tools)
@app.route('/run_tool', methods=['POST'])
def run_tool():
    data = request.json
    tool = data.get('tool', '')
    target = data.get('target', '')

    # Reject unknown tools and any target that is not a plain hostname / IPv4 address
    # (blocks characters such as ; | & $ ` and spaces, and values starting with "-")
    if (tool not in VALID_TOOLS or not isinstance(target, str)
            or not TARGET_RE.fullmatch(target)):
        return jsonify({"error": "Invalid tool or target"}), 400

    try:
        result = subprocess.run(
            ["./tool_executor", tool, target],
            text=True,
            capture_output=True,
            check=True
        )
        return jsonify({"output": result.stdout.strip()})
    except subprocess.CalledProcessError as e:
        return jsonify({"error": f"Tool execution failed: {e.stderr}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
