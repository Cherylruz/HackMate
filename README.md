# HackMate

A beginner-friendly, AI-assisted penetration testing helper with a browser chat interface. Ask in plain English and a **local TinyLlama model (via Ollama)** suggests a command with a short explanation. Run Nmap, Ping, Whois and DNS lookups against a target from the same page. No external AI API is used.

> **Note:** HackMate is for learning and for testing systems you own or have written permission to test.

## Screenshots

![HackMate chat interface](screenshots/chat_interface.png)

TinyLlama running locally through Ollama:

![TinyLlama in Ollama](screenshots/ollama_tinyllama.png)

## How it works

```
Browser chat page (HTML/JS)  ->  Flask API (Python)  ->  Ollama (TinyLlama)    : command suggestions
                                                      ->  C++ tool executor     : Nmap / Ping / Whois / DNS
```

- `/chat` sends your message to the local TinyLlama model and returns a suggested command plus a one-line explanation.
- `/run_tool` runs the selected tool through the C++ executor and returns the output.
- Tool and target inputs are validated: only the four supported tools are accepted, and a target must be a plain hostname or IPv4 address.

## Tech stack

Python (Flask, Flask-CORS), C++, HTML/CSS/JavaScript, Ollama (TinyLlama), Linux

## Requirements

- Linux (developed on Arch Linux; also works on Debian/Ubuntu)
- Python 3.8+
- `g++`, `nmap`, `whois`, `dig` (from `dnsutils` / `bind-tools`)
- [Ollama](https://ollama.com) with the TinyLlama model

## Setup

```bash
# 1. Install Ollama and pull the model
curl -fsSL https://ollama.com/install.sh | sh
ollama pull tinyllama

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Build the C++ tool executor
g++ tool_executor.cpp -o tool_executor

# 4. Start the API (listens on port 5000)
python3 api.py
```

Then open `webpg.html` in your browser.

## Usage

- **Chat:** type a request such as "how do I scan for open ports on a host?" to get a suggested command and explanation.
- **Run a tool:** choose Nmap, Ping, Whois or DNS Lookup, enter a hostname or IP address, and click **Run Tool**.

## Project structure

| File | Purpose |
|------|---------|
| `api.py` | Flask API: chat endpoint (Ollama) and tool endpoint (C++ executor) |
| `tool_executor.cpp` | Runs Nmap, Ping, Whois and DNS lookups |
| `webpg.html` | Browser chat interface |
| `requirements.txt` | Python dependencies |

## Using the API without the web page

The backend works on its own, so you can also use HackMate from the terminal:

```bash
# Ask the AI for a command suggestion
curl -s -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "how do I scan for open ports?"}'

# Run a tool (use only targets you are allowed to test, e.g. scanme.nmap.org)
curl -s -X POST http://127.0.0.1:5000/run_tool \
  -H "Content-Type: application/json" \
  -d '{"tool": "nmap", "target": "scanme.nmap.org"}'
```

## Limitations

- No authentication yet: anyone who can reach the API can use it, so run it only on a trusted network.
- The chat history is lost when the page is refreshed.
- TinyLlama is a very small model, so its answers are not always accurate. Check suggested commands before running them.
- Input validation limits targets to plain hostnames and IPv4 addresses, but the tool executor still runs commands through the shell (see Roadmap).

## Roadmap

- Replace the shell call in the C++ executor with a direct process launch
- API key and restricted access for the API
- Rate limiting and request logging

## Related

HackMate Mobile, an Android (Flutter) version of this project: *[link to repo]*

## Disclaimer

For educational use and authorized security testing only. You are responsible for how you use this tool and for complying with applicable laws.
