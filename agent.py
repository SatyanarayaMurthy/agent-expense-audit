from agent_core import Tool, execute, tokens, require_rows, number
from pathlib import Path
import argparse, json


from collections import Counter
def ingest(s):
    rows=require_rows(s["input"],"claims",["id","category","amount","receipt"])
    if len({r["id"] for r in rows})!=len(rows):raise ValueError("Duplicate claim ID")
    return [dict(r,amount=number(r["amount"])) for r in rows]
def policies(s):
    limits=s["input"]["limits"];counts=Counter(r["receipt"] for r in s["ingest"] if r["receipt"]);out=[]
    for r in s["ingest"]:
        flags=[]
        if r["category"] not in limits:flags.append("unknown category")
        elif r["amount"]>number(limits[r["category"]]):flags.append("over limit")
        if not r["receipt"]:flags.append("missing receipt")
        elif counts[r["receipt"]]>1:flags.append("duplicate receipt")
        out.append({"id":r["id"],"amount":r["amount"],"flags":flags})
    return out
def report(s):
    rows=s["policies"];return {"review":rows,"flagged":sum(bool(r["flags"]) for r in rows),"total":sum(r["amount"] for r in rows),"payment_executed":False}
TOOLS=[Tool("ingest","Validate claims",("input",),ingest),Tool("policies","Evaluate policy and duplicate evidence",("ingest",),policies),Tool("report","Prepare review report",("policies",),report)]

GOAL='Review fictional claims against configurable policy and flag duplicates, missing receipts and limit breaches.'

ROOT=Path(__file__).resolve().parent
DEMO=json.loads((ROOT/"demo.json").read_text())
def run(case=DEMO,model=None,budget=12,planner=None):
    return execute(case,TOOLS,GOAL,model,budget,planner)
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=GOAL)
    parser.add_argument("--input",type=Path)
    parser.add_argument("--model",help="Optional installed local Ollama model; no cloud calls")
    parser.add_argument("--budget",type=int,default=12)
    parser.add_argument("--out",type=Path,default=Path("output/result.json"))
    args=parser.parse_args()
    result=run(json.loads(args.input.read_text()) if args.input else DEMO,args.model,args.budget)
    args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    print(result["status"],"—",len(result["trace"]),"tool calls")
    raise SystemExit(0 if result["status"]=="complete" else 1)
