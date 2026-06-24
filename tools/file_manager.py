import os

WORKSPACE = "workspace"
os.makedirs(WORKSPACE, exist_ok=True)

def write_file(filename: str, content: str) -> str:
    try:
        filepath = os.path.join(WORKSPACE, filename)
        with open(filepath, 'w') as f:
            f.write(content)
        return f"✅ File '{filename}' saved successfully!"
    except Exception as e:
        return f"Write error: {str(e)}"

def read_file(filename: str) -> str:
    try:
        filepath = os.path.join(WORKSPACE, filename)
        with open(filepath, 'r') as f:
            content = f.read()
        return f"📄 Content of '{filename}':\n\n{content}"
    except Exception as e:
        return f"Read error: {str(e)}"

def list_files() -> str:
    try:
        files = os.listdir(WORKSPACE)
        if not files:
            return "📁 Workspace is empty."
        output = "📁 Files in workspace:\n"
        for f in files:
            size = os.path.getsize(os.path.join(WORKSPACE, f))
            output += f"  • {f} ({size} bytes)\n"
        return output
    except Exception as e:
        return f"List error: {str(e)}"