#!/usr/bin/env python3
"""Generate data/beans.json and window.BEANS in data/shots.js from the beans in menu/data.js.

    python3 scripts/beans.py

menu/data.js is the master for beans. Each bean's key is the name the shot log uses
(data/shots.json "bean"): logName if set, otherwise "<roaster short> <name>".
sync_shots.py runs this on every sync, so the two never drift.
"""
import json, os, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHORT = {"A Hill of Beans Coffee Roasters": "Hill of Beans", "Stories Coffee Co.": "Stories"}
FIELDS = ["id", "key", "name", "status", "left", "bagOz", "roaster", "roasterCity", "type", "origin",
          "process", "roastLevel", "roastDate", "roastNote", "opened", "elevation", "cert", "roasterNotes", "recipe"]


def load_beans():
    js = ("global.window={};require(process.argv[1]);"
          "process.stdout.write(JSON.stringify(window.FOREUNDER.beans))")
    out = subprocess.run(["node", "-e", js, os.path.join(REPO, "menu/data.js")],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def build():
    beans = []
    for b in load_beans():
        b = dict(b)
        b["key"] = b.get("logName") or f'{SHORT.get(b["roaster"], b["roaster"])} {b["name"]}'
        beans.append({k: b.get(k) for k in FIELDS if b.get(k) is not None})
    open(os.path.join(REPO, "data/beans.json"), "w").write(json.dumps(beans, indent=2, ensure_ascii=False) + "\n")
    sp = os.path.join(REPO, "data/shots.js")
    js = open(sp).read()
    i = js.index("window.BEANS = ")
    j = js.index(";\n", i) if ";\n" in js[i:] else len(js)
    open(sp, "w").write(js[:i] + "window.BEANS = " + json.dumps(beans, ensure_ascii=False) + ";\n" + js[j + 2:])
    return len(beans)


if __name__ == "__main__":
    print(build(), "beans written")
