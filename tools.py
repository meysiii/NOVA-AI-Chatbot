import ast, operator
from datetime import datetime
from database import add_task, list_tasks

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg,
       ast.Mod: operator.mod}

def safe_calculate(expression):
    def evaluate(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int,float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](evaluate(node.left), evaluate(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](evaluate(node.operand))
        raise ValueError("Only basic arithmetic is supported.")
    return evaluate(ast.parse(expression, mode="eval").body)

def execute_tool(name, args):
    if name == "calculator":
        return {"result": safe_calculate(args.get("expression",""))}
    if name == "add_task":
        add_task(args.get("title","Untitled task"))
        return {"status":"Task added", "title":args.get("title")}
    if name == "list_tasks":
        return {"tasks":list_tasks()}
    if name == "current_time":
        return {"current_time":datetime.now().astimezone().isoformat()}
    return {"error":"Unknown tool"}
