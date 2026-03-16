#!/usr/bin/env python3
"""URL percent encoding/decoding."""
import urllib.parse,sys,argparse
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("encode");a.add_argument("text",nargs="?")
    a=sub.add_parser("decode");a.add_argument("text",nargs="?")
    a=sub.add_parser("parse");a.add_argument("url")
    args=p.parse_args()
    if args.cmd=="encode": print(urllib.parse.quote(args.text or sys.stdin.read().strip(),safe=""))
    elif args.cmd=="decode": print(urllib.parse.unquote(args.text or sys.stdin.read().strip()))
    elif args.cmd=="parse":
        r=urllib.parse.urlparse(args.url)
        for f in["scheme","netloc","path","params","query","fragment"]:
            v=getattr(r,f)
            if v: print(f"  {f}: {v}")
        if r.query:
            for k,v in urllib.parse.parse_qs(r.query).items(): print(f"    {k}={v}")
if __name__=="__main__": main()
