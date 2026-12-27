#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Copy a node's finished minutes into this repository and push them.   python3 tools/post.py NODE_FOLDER ... [--loop SECONDS]
Lines are copied byte for byte into nodes/ID/DAY/HOUR.jsonl (UTC). It refuses to post if anything already public would change. Standard library and git only."""
import hashlib, json, os, subprocess, sys, time
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = {"app", "clock", "control", "minute", "node", "ones", "prev", "radio", "raw", "seq", "source", "v"}     # anything else is not posted
RADIO = {"noise_dbm", "channel_pct", "uptime_s", "setup", "t", "via"}
ENV = dict(os.environ, TZ="UTC", GIT_TERMINAL_PROMPT="0")


def git(*a):
    return subprocess.run(("git", "-C", REPO) + a, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, timeout=120)


def hours(folder):
    """-> {path: bytes} for every finished line, after checking the chain"""
    out, prev, n = {}, "0" * 64, 0
    d = os.path.join(folder, "data")
    for f in sorted(x for x in os.listdir(d) if x.endswith(".jsonl")):
        for raw in open(os.path.join(d, f), "rb"):
            if not raw.endswith(b"\n"):
                break
            r = json.loads(raw); n += 1
            if r["prev"] != prev or r["seq"] != n:
                sys.exit("line %d breaks the chain; nothing posted" % n)
            if set(r) - KEYS or set(r.get("radio") or {}) - RADIO or r["source"] == "practice" or not r["node"].startswith("cn-") or not r["node"][3:].isalnum():
                sys.exit("line %d holds something that shouldn't be public; nothing posted" % n)
            prev = hashlib.sha256(raw[:-1]).hexdigest()
            p = "nodes/%s/%s.jsonl" % (r["node"], time.strftime("%Y-%m-%d/%H", time.gmtime(r["minute"])))
            out[p] = out.get(p, b"") + raw; last = raw
    if n:
        out["nodes/%s/latest.json" % r["node"]] = last
    return out


def post(folders):
    new = {}
    for f in folders:
        if os.path.isdir(os.path.join(f, "data")):
            new.update(hours(f))
    if not new:
        return "nothing recorded yet"
    new["latest.json"] = max((b for p, b in new.items() if p.endswith("/latest.json")), key=lambda b: json.loads(b)["minute"])
    for p, body in new.items():
        q = os.path.join(REPO, p)
        old = open(q, "rb").read() if os.path.exists(q) else b""
        if body == old:
            continue
        if not p.endswith("latest.json") and not body.startswith(old):
            sys.exit("%s would change what is already public; nothing posted" % p)
        os.makedirs(os.path.dirname(q), exist_ok=True)
        with open(q + ".tmp", "wb") as f:
            f.write(body)
        os.replace(q + ".tmp", q)
    git("add", "nodes", "latest.json")
    if git("diff", "--cached", "--quiet").returncode:
        m = json.loads(open(os.path.join(REPO, "latest.json")).read())["minute"]
        c = git("commit", "-qm", "data to " + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(m)))
        if c.returncode:
            return "commit failed: " + c.stdout.strip()[-200:]
    c = git("push", "-q", "origin", "main")
    return "push failed; trying again next time: " + c.stdout.strip()[-200:] if c.returncode else "public up to date"


if __name__ == "__main__":
    a = sys.argv[1:]; every = int(a[a.index("--loop") + 1]) if "--loop" in a else 0
    folders, said = [os.path.expanduser(x) for x in (a[:a.index("--loop")] if every else a)], None
    while True:
        try:
            s = post(folders)
        except (OSError, subprocess.TimeoutExpired) as e:
            s = "failed; trying again next time: " + type(e).__name__
        if s != said:
            print(time.strftime("%FT%TZ", time.gmtime()), s, flush=True); said = s
        if not every:
            sys.exit(s != "public up to date")
        time.sleep(every)
