from datetime import datetime

class ConversationMemory:
    def __init__(self, max_history=10):
        self.messages = []
        self.max_history = max_history
        self.tool_usage_log = []
    
    def add_message(self, role: str, content: str):
        self.messages.append({
            "role": role,
            "content": content
        })
        if len(self.messages) > self.max_history:
            self.messages = self.messages[-self.max_history:]
    
    def log_tool_use(self, tool_name: str, params: dict, result: str):
        self.tool_usage_log.append({
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "tool": tool_name,
            "parameters": params,
            "result_preview": result[:100]
        })
    
    def get_messages(self) -> list:
        return self.messages
    
    def get_tool_log(self) -> list:
        return self.tool_usage_log
    
    def clear(self):
        self.messages = []
        self.tool_usage_log = []
    
    def get_tool_log_display(self) -> str:
        if not self.tool_usage_log:
            return "No tools used yet."
        output = ""
        for log in self.tool_usage_log:
            output += f"[{log['timestamp']}] 🔧 {log['tool']}\n"
            output += f"  Result: {log['result_preview']}...\n\n"
        return output