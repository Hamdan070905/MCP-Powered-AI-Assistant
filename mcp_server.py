import json
from tools import web_search, calculator, write_file, read_file, list_files

# ============================================
# TOOL REGISTRY — MCP discovers tools from here
# ============================================
TOOL_REGISTRY = {
    "web_search": {
        "name": "web_search",
        "description": "Search the internet for current information, news, facts",
        "parameters": {
            "query": "Search query string"
        },
        "function": web_search
    },
    "calculator": {
        "name": "calculator",
        "description": "Perform math calculations, equations, numerical operations",
        "parameters": {
            "expression": "Math expression like '2+2' or 'sqrt(16)'"
        },
        "function": calculator
    },
    "write_file": {
        "name": "write_file",
        "description": "Save content, reports, notes to a file",
        "parameters": {
            "filename": "Name of file",
            "content": "Content to write"
        },
        "function": write_file
    },
    "read_file": {
        "name": "read_file",
        "description": "Read content from a saved file",
        "parameters": {
            "filename": "Name of file to read"
        },
        "function": read_file
    },
    "list_files": {
        "name": "list_files",
        "description": "List all saved files in workspace",
        "parameters": {},
        "function": list_files
    }
}

def discover_tools() -> list:
    """MCP Tool Discovery — Returns all available tools"""
    tools = []
    for tool_name, tool_info in TOOL_REGISTRY.items():
        tools.append({
            "type": "function",
            "function": {
                "name": tool_info["name"],
                "description": tool_info["description"],
                "parameters": {
                    "type": "object",
                    "properties": {
                        param: {"type": "string", "description": desc}
                        for param, desc in tool_info["parameters"].items()
                    },
                    "required": list(tool_info["parameters"].keys())
                }
            }
        })
    return tools

def execute_tool(tool_name: str, parameters: dict) -> str:
    """Execute a tool by name with given parameters"""
    if tool_name not in TOOL_REGISTRY:
        return f"❌ Tool '{tool_name}' not found in registry"
    
    tool = TOOL_REGISTRY[tool_name]
    func = tool["function"]
    
    try:
        result = func(**parameters)
        return result
    except Exception as e:
        return f"Tool execution error: {str(e)}"

def get_tool_names() -> list:
    """Get list of all available tool names"""
    return list(TOOL_REGISTRY.keys())