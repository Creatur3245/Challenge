#!/usr/bin/env python3
"""Static Jupyter notebook validator; does not execute cells."""
import ast, json, re, sys
from pathlib import Path
import nbformat

ROOT=Path(__file__).resolve().parents[1]
paths=sorted(p for p in ROOT.rglob("*.ipynb") if not any(x in p.parts for x in (".git",".venv","venv","node_modules")))
secret_patterns=[re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b"),re.compile(r"(?i)YOUR_(?:OPENAI|API)_API_KEY")]
errors=[]
for path in paths:
    raw=path.read_text(encoding="utf-8")
    try:
        obj=json.loads(raw)
        nb=nbformat.reads(raw,as_version=4)
        nbformat.validate(nb)
    except Exception as e:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON/nbformat: {e}")
        continue
    ids=[c.get("id") for c in obj.get("cells",[]) if c.get("id")]
    if len(ids)!=len(set(ids)): errors.append(f"{path.relative_to(ROOT)}: duplicate cell IDs")
    for i,c in enumerate(obj.get("cells",[])):
        if c.get("cell_type")!="code": continue
        s=c.get("source",""); s="".join(s) if isinstance(s,list) else str(s)
        lines=s.splitlines()
        if next((x.strip() for x in lines if x.strip()),"").startswith("%%"): continue
        cleaned="\n".join(x for x in lines if not x.lstrip().startswith(("!","%")))
        if cleaned.strip():
            try: ast.parse(cleaned)
            except SyntaxError as e: errors.append(f"{path.relative_to(ROOT)} cell {i}: syntax line {e.lineno}: {e.msg}")
    for pat in secret_patterns:
        if pat.search(raw): errors.append(f"{path.relative_to(ROOT)}: possible credential/placeholder {pat.pattern}")
    print(("FAIL" if any(str(path.relative_to(ROOT)) in x for x in errors) else "PASS"),path.relative_to(ROOT))
print(f"Static notebook validation: {len(paths)} file(s), {len(errors)} issue(s).")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("PASS: static structure/syntax only; runtime execution is not implied.")
