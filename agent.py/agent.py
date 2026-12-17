"""ANiMExANiME Universe TECH - Safe AI Agent Bot Toolkit.
Runs locally with no API key. Optional Ollama via env vars. No secrets in code.
Stdlib only, Python 3.10+.
"""
import ast, json, os, sys, urllib.request
from datetime import datetime
from pathlib import Path
DATA = Path.home() / ".animex_agent"; DATA.mkdir(exist_ok=True)
TODO_FILE = DATA / "todos.json"
def safe_calc(expr):
    ops={ast.Add:lambda a,b:a+b,ast.Sub:lambda a,b:a-b,ast.Mult:lambda a,b:a*b,ast.Div:lambda a,b:a/b,ast.Pow:lambda a,b:a**b,ast.Mod:lambda a,b:a%b}
    def ev(n):
        if isinstance(n,ast.Expression): return ev(n.body)
        if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)): return n.value
        if isinstance(n,ast.BinOp) and type(n.op) in ops: return ops[type(n.op)](ev(n.left),ev(n.right))
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub): return -ev(n.operand)
        raise ValueError("Only numbers and + - * / ** % allowed")
    return ev(ast.parse(expr,mode="eval"))
def todos(action,text=""):
    items=json.loads(TODO_FILE.read_text()) if TODO_FILE.exists() else []
    if action=="add" and text: items.append(text)
    if action=="done" and text.isdigit() and 1<=int(text)<=len(items): items.pop(int(text)-1)
    TODO_FILE.write_text(json.dumps(items,indent=2))
    return "\n".join(f"{i+1}. {t}" for i,t in enumerate(items)) or "No todos yet. Try: todo add learn Python"
def ollama(prompt):
    host=os.environ.get("OLLAMA_HOST","http://localhost:11434")
    model=os.environ.get("OLLAMA_MODEL","llama3.2")
    req=urllib.request.Request(host+"/api/generate",data=json.dumps({"model":model,"prompt":prompt,"stream":False}).encode(),headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=120) as r: return json.loads(r.read())["response"].strip()
def handle(msg):
    m=msg.strip(); low=m.lower()
    if low in ("help","?"): return "Commands: calc 12*8 | todo add <text> | todo list | todo done 1 | time | ai <prompt> | quit"
    if low=="time": return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if low.startswith("calc "): return str(safe_calc(m[5:]))
    if low.startswith("todo add "): return todos("add",m[9:])
    if low.startswith("todo done "): return todos("done",m[10:].strip())
    if low in ("todo","todo list"): return todos("list")
    if low.startswith("ai "):
        try: return ollama(m[3:])
        except Exception as e: return f"Local AI not reachable ({e}). Install Ollama: ollama pull llama3.2 && ollama serve"
    return "Local agent bot. Type help. For open chat: ai <prompt>"
def main():
    if len(sys.argv)>1: print(handle(" ".join(sys.argv[1:]))); return
    print("ANiMExANiME Agent Bot - type help, quit to exit")
    while True:
        try: msg=input("you> ")
        except EOFError: break
        if msg.strip().lower() in ("quit","exit"): break
        try: print("bot>",handle(msg))
        except Exception as e: print("bot> Error:",e)
if __name__=="__main__": main()
