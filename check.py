#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check every record here: the chain, the control numbers, and that the raw bits match the counts.   python3 check.py"""
import base64, glob, hashlib, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bad = 0
for node in sorted(glob.glob("nodes/*")):
    prev, n = "0" * 64, 0
    for f in sorted(glob.glob(node + "/*/*.jsonl")):
        for raw in open(f, "rb"):
            r = json.loads(raw); n += 1; why = []
            if r["prev"] != prev or r["seq"] != n:
                why.append("the chain breaks")
            if r["control"] != [bin(int.from_bytes(hashlib.sha256(b"common-noise/control/1|%s|%d" % (r["node"].encode(), r["minute"] + i)).digest()[:25], "big")).count("1") for i in range(60)]:
                why.append("the control numbers don't match the formula")
            if r.get("raw") and [None if b is None else bin(int.from_bytes(base64.b64decode(b), "big")).count("1") for b in r["raw"]] != r["ones"]:
                why.append("the raw bits don't match the counts")
            if why:
                bad += 1; print("%s line %d: %s" % (f, n, "; ".join(why)))
            prev = hashlib.sha256(raw.rstrip(b"\n")).hexdigest()
    print("%s: %d minutes, last line sha256 %s" % (os.path.basename(node), n, prev))
print("all good" if not bad else "%d problems" % bad); sys.exit(bool(bad))
