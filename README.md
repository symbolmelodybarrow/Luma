# LumaDesk

A local AI chat app for Windows with Ollama integration, conversation context and plain-text export.

## Quick start

1. Install Python 3.10+ for Windows with Tk and add Python to PATH.
2. Extract all files into one directory.
3. Double-click `Start.bat` or run `python app.py` from that directory.

Russian interface · Windows 10/11 · No pip packages required

## Usage

Install Ollama and run `ollama pull qwen2.5:3b` once. Keep Ollama running. You can enter another installed local model. Type in the bottom box and press Ctrl+Enter. Requests go to localhost port 11434. The last six exchanges provide context. Clear the chat when switching models. Only exported transcripts are saved by this app.
