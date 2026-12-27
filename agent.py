import json
from tools import execute_tool

SYSTEM = """You are NOVA, a capable, warm, concise AI assistant inside a productivity workspace.
You can answer normally or use one tool. Available tools:
1) calculator: calculate a basic arithmetic expression. Args: {"expression":"(12+5)*3"}
2) add_task: create a task. Args: {"title":"Finish assignment"}
3) list_tasks: show saved tasks. Args: {}
4) current_time: get current date and time. Args: {}
Decide whether a tool is needed. Return ONLY valid JSON with keys:
{"action":"answer","message":"your answer"}
or {"action":"tool","tool":"tool_name","args":{...},"message":"brief explanation"}
Never invent tool results. For document questions, say to use Knowledge Base if no retrieved document context is provided.
"""

def run_agent(client, prompt, history):
    context = "\n".join(f'{m["role"]}: {m["content"]}' for m in history[-8:])
    planning = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"{SYSTEM}\n\nRecent conversation:\n{context}\n\nUser request: {prompt}"
    )
    raw = planning.text.strip().replace("```json","").replace("```","").strip()
    try:
        plan = json.loads(raw)
    except Exception:
        return planning.text
    if plan.get("action") != "tool":
        return plan.get("message", "How can I help?")
    tool_name = plan.get("tool", "")
    result = execute_tool(tool_name, plan.get("args", {}))
    final = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"You are NOVA. Answer the user naturally using this actual tool result. Do not claim anything beyond it.\nUser: {prompt}\nTool: {tool_name}\nTool result: {result}"
    )
    return final.text
