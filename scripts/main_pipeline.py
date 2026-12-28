#!/usr/bin/env python3
"""Resume Bullet Builder From Duties - deterministic demo pipeline.
Turns labelled duties into resume bullets. Numbers are never invented:
a bullet with no number in your input gets an [ADD A NUMBER: ...] marker.
Standard library only.
"""
import argparse, json, re, sys
WEAK=["responsible for ","helped with ","helped to ","worked on ","assisted with ","assisted in ","in charge of ","tasked with "]
def parse(text):
    fields={"duties":[]}
    for line in text.splitlines():
        line=line.strip()
        if not line or line.startswith("#") or ":" not in line: continue
        key,value=line.split(":",1); key=key.strip().lower(); value=value.strip()
        if key=="duty":
            parts=[p.strip() for p in value.split("|")]
            duty=parts[0]; result=""
            for p in parts[1:]:
                if p.lower().startswith("result:"): result=p.split(":",1)[1].strip()
            if duty: fields["duties"].append({"duty":duty,"result":result})
        elif key in ("role","target_role","tools") and value:
            fields[key]=value
    return fields
def clean(duty):
    s=duty.strip().rstrip(".")
    low=s.lower()
    for w in WEAK:
        if low.startswith(w): s=s[len(w):]; break
    return s[:1].upper()+s[1:]
def build(fields):
    bullets=[]
    for item in fields["duties"]:
        text=clean(item["duty"])
        if item["result"]: text+=f", {item['result'].rstrip('.')}"
        has_number=bool(re.search(r"\d",text))
        if not has_number:
            text+=" [ADD A NUMBER: how many, how often, or how much changed?]"
        bullets.append({"text":text,"words":len(text.split()),"has_number":has_number})
    fill=[]
    if not fields.get("role"): fill.append("[FILL IN: your current or most recent role]")
    if not fields.get("target_role"): fill.append("[FILL IN: the role you are applying for]")
    if not fields.get("tools"): fill.append("[FILL IN: tools or software you used]")
    if not bullets: fill.append("[FILL IN: at least one duty, one per duty: line]")
    return {"role":fields.get("role",""),"target_role":fields.get("target_role",""),
      "tools":[t.strip() for t in fields.get("tools","").split(",") if t.strip()],
      "bullets":bullets,"bullet_count":len(bullets),
      "with_number_count":sum(1 for b in bullets if b["has_number"]),
      "add_number_count":sum(1 for b in bullets if not b["has_number"]),
      "fill_ins":fill,"fill_in_count":len(fill)}
def render(r):
    lines=["# Resume Bullet Builder From Duties","",
      f"Role: {r['role'] or '[FILL IN: your current or most recent role]'}",
      f"Target role: {r['target_role'] or '[FILL IN: the role you are applying for]'}","",
      "## Resume bullets",""]
    for b in r["bullets"]:
        lines.append(f"- {b['text']} ({b['words']} words)")
    if not r["bullets"]: lines.append("- [FILL IN: at least one duty, one per duty: line]")
    lines+=["",f"Bullets with a number: {r['with_number_count']} of {r['bullet_count']}",
      f"Bullets still needing a number: {r['add_number_count']}","",
      "## Skills line","",
      (", ".join(r["tools"]) if r["tools"] else "[FILL IN: tools or software you used]"),"",
      "## Fill-ins to replace",""]
    lines+=[f"- {f}" for f in r["fill_ins"]] or ["- None. Every field was supplied."]
    lines+=["","## Next step","",
      "Bullets done? The paid next step is **Job Posting Cover Letter Writer ($5)** - "
      "a cover letter written from the job posting and your real experience.",""]
    return "\n".join(lines)
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",required=True)
    ap.add_argument("--json"); ap.add_argument("--markdown"); args=ap.parse_args()
    with open(args.input,encoding="utf-8") as fh: result=build(parse(fh.read()))
    md=render(result)
    if args.json:
        with open(args.json,"w",encoding="utf-8") as fh: json.dump(result,fh,indent=2)
    if args.markdown:
        with open(args.markdown,"w",encoding="utf-8") as fh: fh.write(md)
    print(md)
    print(f"bullets={result['bullet_count']} with_number={result['with_number_count']} add_number={result['add_number_count']} fill_ins={result['fill_in_count']}",file=sys.stderr)
if __name__=="__main__": main()
