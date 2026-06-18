# 📝 Notes MCP Server

A local Model Context Protocol (MCP) server for managing text notes. It seamlessly connects to Claude Desktop, allowing the AI assistant to create, view, and read your notes directly from the chat interface.

## 🚀 Setup Instructions

1. Clone this repository or download the files.
2. Create a virtual environment and install the required dependencies:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install mcp
Add the server configuration to your Claude Desktop config file (located at %APPDATA%\Claude\claude_desktop_config.json on Windows):

JSON
{
  "mcpServers": {
    "notes-server": {
      "command": "C:/absolute/path/to/your/project/.venv/Scripts/python.exe",
      "args": [
        "C:/absolute/path/to/your/project/server.py"
      ]
    }
  }
}
Note: Ensure you use absolute paths with forward slashes /.

Completely restart Claude Desktop.

🛠 Tools and Resources
Tools
Notes(title: str, content: str) — [Required args] Creates a new text note in the local notes directory.

list_notes(folder_path: str = None) — [Optional args] Returns a list of all saved note files in the target directory (defaults to the notes folder).

Resources
note://{filename} — Allows Claude to securely read and extract the content of a specific note for further analysis.

💬 Dialog Examples
Example 1: Creating a note

User: Create a note named "homework" with the text "I successfully set up my first MCP server!"

Claude: [Calls Notes tool] The note 'homework' has been successfully saved.

Example 2: Listing notes

User: Show me a list of all my notes.

Claude: [Calls list_notes tool] You have the following notes in your folder: homework.txt, ideas.txt.

Example 3: Reading a resource

User: Read the content of the homework note.

Claude: [Accesses resource note://homework] The content of the note is: "I successfully set up my first MCP server!"