import gradio as gr
import json
import os
import re
from groq import Groq
from dotenv import load_dotenv
from mcp_server import discover_tools, execute_tool, get_tool_names
from memory import ConversationMemory
from tools.web_search import web_search
from tools.calculator import calculator
from tools.file_manager import write_file, read_file, list_files

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
memory = ConversationMemory()

SYSTEM_PROMPT = """You are a helpful AI assistant.
Answer clearly and concisely.
When given search results or data, summarize them helpfully.
When given calculator results, explain them clearly."""

def chat(user_message, history):
    if not user_message.strip():
        return "", history, memory.get_tool_log_display()

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.append({"role": "user", "content": user_message})

    try:
        msg_lower = user_message.lower()
        tool_result = ""
        tool_used = ""

        # Web Search
        if any(word in msg_lower for word in ["search", "news", "latest", "find", "look up", "what is", "who is", "current"]):
            tool_result = web_search(user_message)
            tool_used = "web_search"
            memory.log_tool_use("web_search", {"query": user_message}, tool_result)
            messages.append({
                "role": "user",
                "content": f"Use this search data to answer the question:\n\n{tool_result}\n\nQuestion: {user_message}\n\nGive a clear summarized answer."
            })

        # Calculator
        elif any(word in msg_lower for word in ["calculate", "math", "compute", "percent", "%", "sqrt", "multiply", "divide", "add", "subtract", "plus", "minus", "times"]):
            numbers = re.findall(r'\d+\.?\d*', user_message)

            if ("percent" in msg_lower or "%" in msg_lower) and "of" in msg_lower:
                if len(numbers) >= 2:
                    expression = f"{numbers[0]}/100*{numbers[1]}"
                else:
                    expression = ""
            elif "multiply" in msg_lower or "times" in msg_lower:
                if len(numbers) >= 2:
                    expression = f"{numbers[0]}*{numbers[1]}"
                else:
                    expression = ""
            elif "divide" in msg_lower:
                if len(numbers) >= 2:
                    expression = f"{numbers[0]}/{numbers[1]}"
                else:
                    expression = ""
            elif "add" in msg_lower or "plus" in msg_lower:
                if len(numbers) >= 2:
                    expression = f"{numbers[0]}+{numbers[1]}"
                else:
                    expression = ""
            elif "subtract" in msg_lower or "minus" in msg_lower:
                if len(numbers) >= 2:
                    expression = f"{numbers[0]}-{numbers[1]}"
                else:
                    expression = ""
            elif "sqrt" in msg_lower:
                if len(numbers) >= 1:
                    expression = f"sqrt({numbers[0]})"
                else:
                    expression = ""
            else:
                expression = re.sub(r'[^0-9+\-*/().]', '', user_message)

            if expression.strip():
                tool_result = calculator(expression)
            else:
                tool_result = f"Numbers found: {numbers}. Please type like: 'calculate 15% of 85000'"

            tool_used = "calculator"
            memory.log_tool_use("calculator", {"expression": expression}, tool_result)
            messages.append({
                "role": "user",
                "content": f"Calculator result: {tool_result}\n\nExplain this result clearly and simply."
            })

        # List Files
        elif "list" in msg_lower and "file" in msg_lower:
            tool_result = list_files()
            tool_used = "list_files"
            memory.log_tool_use("list_files", {}, tool_result)
            messages.append({
                "role": "user",
                "content": f"Files in workspace:\n{tool_result}\n\nPresent this to the user."
            })

        # Read File
        elif "read" in msg_lower and "file" in msg_lower:
            words = user_message.split()
            filename = ""
            for word in words:
                if "." in word:
                    filename = word
                    break
            if filename:
                tool_result = read_file(filename)
                tool_used = "read_file"
                memory.log_tool_use("read_file", {"filename": filename}, tool_result)
                messages.append({
                    "role": "user",
                    "content": f"File content:\n{tool_result}\n\nSummarize this for the user."
                })

        # Save/Write File
        elif "save" in msg_lower or "write to file" in msg_lower:
            words = user_message.split()
            filename = "output.txt"
            for word in words:
                if "." in word:
                    filename = word
                    break
            content = user_message
            tool_result = write_file(filename, content)
            tool_used = "write_file"
            memory.log_tool_use("write_file", {"filename": filename}, tool_result)
            messages.append({
                "role": "user",
                "content": f"File save result: {tool_result}"
            })

        # Get AI Response
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=1000
        )

        assistant_message = response.choices[0].message.content

        if tool_used:
            assistant_message = f"🔧 Tool: `{tool_used}`\n\n{assistant_message}"

        memory.add_message("user", user_message)
        memory.add_message("assistant", assistant_message)

        history = history or []
        history.append({"role": "user", "content": user_message})
        history.append({"role": "assistant", "content": assistant_message})

        return "", history, memory.get_tool_log_display()

    except Exception as e:
        history = history or []
        history.append({"role": "user", "content": user_message})
        history.append({"role": "assistant", "content": f"❌ Error: {str(e)}"})
        return "", history, memory.get_tool_log_display()


def clear_chat():
    memory.clear()
    return [], "Chat cleared."


css = """
* {font-family: 'Segoe UI', sans-serif !important;}
footer {display: none !important;}
.gradio-container {max-width: 1200px !important; margin: auto !important;}
"""

with gr.Blocks(title="MCP AI Assistant") as app:

    gr.HTML("""
    <div style="background:linear-gradient(135deg,#0d1117,#161b22);
    border:1px solid #30363d; padding:28px; border-radius:12px;
    text-align:center; margin-bottom:16px;">
        <h1 style="color:#e6edf3; margin:0; font-size:26px;">
            🤖 MCP-Powered AI Assistant
        </h1>
        <p style="color:#8b949e; margin:8px 0 0 0;">
            Dynamic Tool Discovery • Web Search • Calculator • File Manager
        </p>
    </div>
    <div style="display:flex; gap:8px; justify-content:center; margin-bottom:20px; flex-wrap:wrap;">
        <span style="background:#0f3460; color:#4cc9f0; padding:5px 14px;
        border-radius:20px; font-size:12px; border:1px solid #4cc9f0;">✅ MCP Protocol</span>
        <span style="background:#0f3460; color:#4cc9f0; padding:5px 14px;
        border-radius:20px; font-size:12px; border:1px solid #4cc9f0;">✅ Auto Tool Discovery</span>
        <span style="background:#0f3460; color:#4cc9f0; padding:5px 14px;
        border-radius:20px; font-size:12px; border:1px solid #4cc9f0;">✅ Conversation Memory</span>
        <span style="background:#0f3460; color:#4cc9f0; padding:5px 14px;
        border-radius:20px; font-size:12px; border:1px solid #4cc9f0;">✅ Tool Logging</span>
    </div>
    """)

    with gr.Tabs():

        with gr.Tab("💬 Chat"):
            with gr.Row():
                with gr.Column(scale=2):
                    chatbot = gr.Chatbot(
                        label="Conversation",
                        height=450
                    )
                    with gr.Row():
                        msg_input = gr.Textbox(
                            placeholder="e.g. 'Search latest AI news' or 'Calculate 15% of 85000'",
                            label="Your Message",
                            lines=2,
                            scale=4
                        )
                        send_btn = gr.Button("Send 🚀", variant="primary", scale=1)
                    clear_btn = gr.Button("🗑️ Clear Chat", variant="secondary")

                with gr.Column(scale=1):
                    gr.Markdown("### 🔧 Tool Activity Log")
                    tool_log = gr.Textbox(
                        label="Tools Used (Real-time)",
                        lines=15,
                        interactive=False,
                        placeholder="Tool usage will appear here..."
                    )

        with gr.Tab("🛠️ Available Tools"):
            gr.HTML("""
            <div style="background:#0d1117; border:1px solid #21262d;
            border-radius:10px; padding:20px;">
                <div style="border:1px solid #21262d; border-radius:8px;
                padding:15px; margin-bottom:12px;">
                    <h3 style="color:#79c0ff; margin:0 0 8px 0;">🔍 Web Search</h3>
                    <p style="color:#8b949e; margin:0;">Searches internet for real-time info</p>
                    <p style="color:#3fb950; font-size:13px; margin:4px 0 0 0;">
                    Try: "Search latest Python AI libraries"</p>
                </div>
                <div style="border:1px solid #21262d; border-radius:8px;
                padding:15px; margin-bottom:12px;">
                    <h3 style="color:#79c0ff; margin:0 0 8px 0;">🧮 Calculator</h3>
                    <p style="color:#8b949e; margin:0;">Performs math calculations</p>
                    <p style="color:#3fb950; font-size:13px; margin:4px 0 0 0;">
                    Try: "Calculate 15% of 85000"</p>
                </div>
                <div style="border:1px solid #21262d; border-radius:8px;
                padding:15px; margin-bottom:12px;">
                    <h3 style="color:#79c0ff; margin:0 0 8px 0;">📁 File Manager</h3>
                    <p style="color:#8b949e; margin:0;">Read, write, list workspace files</p>
                    <p style="color:#3fb950; font-size:13px; margin:4px 0 0 0;">
                    Try: "List my files" or "Save this to notes.txt"</p>
                </div>
            </div>
            """)

        with gr.Tab("ℹ️ Architecture"):
            gr.HTML("""
            <div style="background:#0d1117; border:1px solid #21262d;
            border-radius:10px; padding:20px; color:#8b949e;">
                <h3 style="color:#e6edf3;">🏗️ How It Works</h3>
                <pre style="color:#79c0ff; font-size:13px;">
User Query
    ↓
Intent Detection (keyword matching)
    ↓
Tool Selected:
    ├── web_search → DuckDuckGo
    ├── calculator → Python math
    ├── write_file → Save to disk
    ├── read_file  → Read from disk
    └── list_files → Show workspace
    ↓
Result passed to Llama 3.3 70B
    ↓
Clear answer generated
    ↓
Tool usage logged
                </pre>
                <h3 style="color:#e6edf3;">🔧 Tech Stack</h3>
                <p>• AI: Llama 3.3 70B (Groq — Free)</p>
                <p>• Search: DuckDuckGo (Free)</p>
                <p>• Protocol: MCP (Model Context Protocol)</p>
                <p>• Memory: Sliding window</p>
                <p>• UI: Gradio</p>
            </div>
            """)

    send_btn.click(
        fn=chat,
        inputs=[msg_input, chatbot],
        outputs=[msg_input, chatbot, tool_log]
    )

    msg_input.submit(
        fn=chat,
        inputs=[msg_input, chatbot],
        outputs=[msg_input, chatbot, tool_log]
    )

    clear_btn.click(
        fn=clear_chat,
        inputs=None,
        outputs=[chatbot, tool_log]
    )

app.launch()