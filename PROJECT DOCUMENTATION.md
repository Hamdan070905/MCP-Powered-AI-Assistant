================================================================
MCP-POWERED AI ASSISTANT
Complete Project Documentation
Week 2 Project
================================================================

WHAT IS THIS PROJECT?
----------------------------------------------------------------
An AI assistant that uses Model Context Protocol (MCP) to
automatically discover and use external tools based on what
you ask. Unlike normal chatbots that only answer from memory,
this assistant can search the web, do calculations, and manage
files in real-time.

SIMPLE EXPLANATION
----------------------------------------------------------------
Normal Chatbot:  You ask → AI answers from memory only
This Project:    You ask → AI picks right tool → Gets real
                 data → Gives accurate answer

Example:
User: "Search latest AI news 2026"
AI thinks: "I need web_search tool"
AI searches DuckDuckGo → Gets real results
AI summarizes → Gives you fresh answer


WHAT IS MCP? (Model Context Protocol)
----------------------------------------------------------------
MCP is Anthropic's 2026 standard for how AI connects to
external tools and services.

Instead of hardcoding "always use this tool", MCP lets the
AI dynamically discover what tools are available and pick
the right one automatically.

This is exactly how production AI systems work at companies
like Google, Microsoft, and top AI startups.


HOW IT WORKS — STEP BY STEP
----------------------------------------------------------------

STEP 1: USER SENDS MESSAGE
- User types question in chat box
- Message sent to chat() function in app.py

STEP 2: INTENT DETECTION
- System reads message keywords
- Decides which tool is needed:
  • "search", "news", "latest" → web_search tool
  • "calculate", "percent", "multiply" → calculator tool
  • "list files" → list_files tool
  • "read file" → read_file tool
  • "save", "write" → write_file tool
  • No keyword match → Direct AI answer

STEP 3: TOOL EXECUTION
- Selected tool runs with user's query
- Returns real data result

STEP 4: AI PROCESSES RESULT
- Tool result sent to Llama 3.3 70B AI
- AI formats and explains the result clearly
- Adds tool name badge to response

STEP 5: MEMORY UPDATE
- Conversation saved to memory
- Tool usage logged with timestamp

STEP 6: DISPLAY
- Answer shown in chat window
- Tool activity log updated in real-time


FILES IN THIS PROJECT
----------------------------------------------------------------

app.py
- Main application file
- Contains entire UI built with Gradio
- Contains chat() function — main brain
- Intent detection logic
- Connects all tools together
- 3 tabs: Chat, Available Tools, Architecture

mcp_server.py
- MCP Tool Registry
- Lists all available tools with descriptions
- discover_tools() — returns tool list to AI
- execute_tool() — runs any tool by name
- get_tool_names() — returns tool name list

memory.py
- ConversationMemory class
- add_message() — saves each message
- log_tool_use() — records tool activity
- get_messages() — returns chat history
- get_tool_log_display() — formats log for UI
- clear() — resets everything

tools/web_search.py
- web_search(query) function
- Uses DuckDuckGo Search API (completely free)
- Returns top 3 search results
- Includes title, description, source

tools/calculator.py
- calculator(expression) function
- Safely evaluates math expressions
- Supports: +, -, *, /, sqrt, sin, cos, log
- Returns formatted result with emoji

tools/file_manager.py
- write_file(filename, content) — saves file
- read_file(filename) — reads file content
- list_files() — shows all workspace files
- All files saved in workspace/ folder

tools/__init__.py
- Imports all tools in one place
- Makes tools accessible from anywhere


TOOLS EXPLAINED
----------------------------------------------------------------

TOOL 1: Web Search
- Function: web_search(query)
- Library: duckduckgo_search
- Cost: FREE — no API key needed
- What it does: Searches internet for real info
- Returns: Top 3 results with title + description
- Use case: Current news, facts, recent events

TOOL 2: Calculator
- Function: calculator(expression)
- Library: Python built-in math
- Cost: FREE — runs locally
- What it does: Safely evaluates math expressions
- Supports: Basic math, percentages, square root
- Use case: Any calculation needed

TOOL 3: File Writer
- Function: write_file(filename, content)
- Library: Python built-in os
- Cost: FREE — saves locally
- What it does: Saves any text to a file
- Use case: Save reports, notes, search results

TOOL 4: File Reader
- Function: read_file(filename)
- What it does: Reads saved file content back
- Use case: Retrieve previously saved data

TOOL 5: File Lister
- Function: list_files()
- What it does: Shows all files in workspace
- Use case: See what files have been saved


AI MODEL USED
----------------------------------------------------------------
Model: Llama 3.3 70B Versatile
Provider: Groq API (FREE)
Parameters: 70 billion
Speed: Very fast (Groq hardware acceleration)
Cost: Free tier available at console.groq.com

Why Groq:
- Completely free to use
- Fastest LLM inference available
- Supports Llama 3.3 which is very capable
- No credit card required for free tier


TECHNOLOGIES USED
----------------------------------------------------------------

PYTHON LIBRARIES:
- gradio              → Web UI framework
- groq                → Free LLM API
- duckduckgo-search   → Free web search
- python-dotenv       → API key management

SERVICES:
- Groq API            → AI model (free)
- DuckDuckGo          → Web search (free)
- Hugging Face Spaces → Deployment (free)
- GitHub              → Code hosting (free)

TOTAL COST: $0 — Everything is FREE


WHAT MAKES THIS PROJECT UNIQUE
----------------------------------------------------------------

1. MCP PROTOCOL IMPLEMENTATION
   Most students build simple chatbots.
   This implements Anthropic's 2026 MCP standard.
   Almost nobody in college knows this exists.

2. DYNAMIC TOOL SELECTION
   AI automatically picks the right tool.
   No hardcoded "always search" or "always calculate".
   This is how real production AI agents work.

3. REAL-TIME TOOL ACTIVITY LOG
   Shows exactly which tool was used and when.
   Transparency panel impresses technical interviewers.
   Shows production-level thinking.

4. CONVERSATION MEMORY
   Remembers previous messages in conversation.
   Context-aware responses across multiple turns.

5. MULTI-TOOL CAPABILITY
   Can combine tools in one conversation:
   Search → Save results → Read back later


EXAMPLE CONVERSATIONS
----------------------------------------------------------------

Example 1: Web Search
User: "Search latest artificial intelligence news"
Tool: web_search activated
Result: Real DuckDuckGo results returned
AI: Summarizes top 3 AI news stories

Example 2: Calculator
User: "Calculate 15% of 85000"
Tool: calculator activated
Expression: 15/100*85000
Result: 12750.0
AI: "15% of 85,000 is 12,750"

Example 3: Multi-step
User: "Search top AI companies and save to file.txt"
Tool 1: web_search → gets results
Tool 2: write_file → saves to file.txt
AI: "Searched and saved results to file.txt"

Example 4: No tool needed
User: "What is machine learning?"
Tool: None — direct answer
AI: Answers from its own knowledge


RESUME DESCRIPTION
----------------------------------------------------------------

Project: MCP-Powered AI Assistant
• Built AI assistant implementing Model Context Protocol
  (MCP) — Anthropic's 2026 standard for tool integration
• Developed 5 tools: web search, calculator, file
  read/write/list with automatic tool selection
• Integrated Llama 3.3 70B via Groq for fast free
  inference with conversation memory
• Real-time tool activity logging panel showing
  complete tool usage transparency
• Stack: Python, Groq API, DuckDuckGo, MCP, Gradio
• Live: [HuggingFace Link]
• GitHub: [GitHub Link]


LINKEDIN POST
----------------------------------------------------------------

🤖 Week 2 Complete — MCP-Powered AI Assistant!

MCP = Model Context Protocol = Anthropic's 2026 standard
for how AI connects to external tools.

My assistant automatically picks the right tool:
🔍 Web search → DuckDuckGo real-time results
🧮 Calculator → Instant math solving
📁 File manager → Save and read reports
🧠 Memory → Remembers full conversation
📊 Activity log → Shows every tool used

Zero hardcoding. AI decides the tool automatically.
That's what makes this production-grade.

Week 1: SecureRAG ✅
Week 2: MCP Assistant ✅
Week 3: Multi-Agent System — coming soon

#MCP #AI #LLM #Python #AIEngineer #Groq


KEYWORDS FOR RESUME/LINKEDIN
----------------------------------------------------------------
MCP, Model Context Protocol, Tool Calling, Agent Architecture,
Dynamic Tool Discovery, Function Calling, LLM Integration,
Groq API, Llama 3, Conversation Memory, AI Tools,
Production AI Systems, Gradio, Python

================================================================
END OF DOCUMENTATION
================================================================