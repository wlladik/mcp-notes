from mcp.server.fastmcp import FastMCP
import os

# Створюємо сервер
mcp = FastMCP("NotesServer")

# НОВИЙ КОД: Отримуємо абсолютний шлях до папки, де лежить server.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NOTES_DIR = os.path.join(BASE_DIR, "notes")

# Створюємо папку за абсолютним шляхом
os.makedirs(NOTES_DIR, exist_ok=True)

# 1. TOOL: Створення нотатки (з REQUIRED аргументами)
@mcp.tool()
async def create_note(title: str, content: str) -> str:
    """Створити нову нотатку"""
    filepath = os.path.join(NOTES_DIR, f"{title}.txt")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Нотатку '{title}' успішно збережено."

# 2. TOOL: Читання нотатки (з OPTIONAL аргументом)
@mcp.tool()
async def list_notes(folder_path: str = None) -> list[str]:
    """Список всіх нотаток (опціональний аргумент - шлях до папки)"""
    target_dir = folder_path if folder_path else NOTES_DIR
    try:
        return os.listdir(target_dir)
    except FileNotFoundError:
        return []

# 3. RESOURCE: Читання конкретної нотатки як контенту
@mcp.resource("note://{filename}")
def read_note(filename: str) -> str:
    """Прочитати вміст нотатки"""
    filepath = os.path.join(NOTES_DIR, f"{filename}.txt")
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Помилка: Нотатку '{filename}' не знайдено."

if __name__ == "__main__":
    mcp.run()