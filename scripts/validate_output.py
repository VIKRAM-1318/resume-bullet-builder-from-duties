#!/usr/bin/env python3
"""Independent validator: recomputes bullets and checks for invented numbers."""
import argparse, json, re, sys
sys.path.insert(0,__file__.rsplit("/",1)[0])
from main_pipeline import parse, build
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",required=True); ap.add_argument("--json",required=True)
    args=ap.parse_args()
    fields=parse(open(args.input,encoding="utf-8").read())
    result=json.load(open(args.json,encoding="utf-8")); errors=[]
    if result!=build(fields): errors.append("output does not match recomputation from input")
    raw=" ".join([fields.get("role",""),fields.get("target_role",""),fields.get("tools","")]+
                 [x["duty"]+" "+x["result"] for x in fields["duties"]])
    for b in result["bullets"]:
        if b["words"]!=len(b["text"].split()): errors.append("word count wrong")
        if b["has_number"]!=bool(re.search(r"\d",b["text"].split("[ADD A NUMBER")[0])):
            errors.append("has_number flag wrong")
        for token in re.findall(r"\d+",b["text"]):
            if token not in raw: errors.append(f"invented number in output: {token}")
    if errors:
        print("VALIDATION FAILED"); [print("-",e) for e in errors]; sys.exit(1)
    print(f"0 errors: bullets={result['bullet_count']} with_number={result['with_number_count']} add_number={result['add_number_count']} fill_ins={result['fill_in_count']}")
if __name__=="__main__": main()
