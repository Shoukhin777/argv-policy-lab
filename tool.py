# Created and owned by Shoukhin.
"""Pure argument-vector allowlist demonstration; never executes commands."""
import argparse,json
def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>128:raise ValueError("invalid identifier")
    return x
def vector(x):
    if not isinstance(x,list) or not 1<=len(x)<=128:raise ValueError("invalid argv")
    if any(not isinstance(v,str) or len(v)>4096 or any(ord(c)<32 or ord(c)==127 for c in v) for v in x):raise ValueError("invalid argument")
    if not x[0].strip():raise ValueError("invalid executable label")
    return tuple(x)
def decide(d):
    if not isinstance(d,dict):raise ValueError("object required")
    rules=d.get("rules");request=d.get("request")
    if not isinstance(rules,list) or len(rules)>10000 or not isinstance(request,dict):raise ValueError("invalid policy")
    table={};seen=set();size=0
    for r in rules:
        if not isinstance(r,dict):raise ValueError("invalid rule")
        name=ident(r.get("id"));args=vector(r.get("argv"));approval=r.get("approval_required")
        size+=sum(map(len,args))
        if name in seen or args in table or type(approval) is not bool or size>10**7:raise ValueError("ambiguous or invalid policy")
        seen.add(name);table[args]=(name,approval)
    args=vector(request.get("argv"));approved=request.get("approved")
    if type(approved) is not bool:raise ValueError("invalid approval observation")
    rule=table.get(args)
    if rule is None:return {"allowed":False,"reason":"no_exact_rule","rule_id":None}
    name,required=rule
    if required and not approved:return {"allowed":False,"reason":"approval_required","rule_id":name}
    return {"allowed":True,"reason":"exact_rule_match","rule_id":name}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=decide(json.load(f))
        print(json.dumps(r,indent=2));return 0 if r["allowed"] else 1
    except (OSError,ValueError):p.error("invalid argument-vector policy")
if __name__=="__main__":raise SystemExit(main())
