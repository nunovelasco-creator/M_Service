#!/usr/bin/env python3
import hashlib, json, subprocess
from pathlib import Path
app=Path("apps/service")
s=json.loads((app/"app.json").read_text())
assert s["id"]=="service" and s["title"]=="M_Service"
assert s["screens"][0]["title"]=="M_Service"
assert s["texts"]["zh-CN"]["title"]=="M_Service"
assert subprocess.check_output(["git","hash-object",str(app/"icon.png")],text=True).strip()=="20d15433c352a4850a13a1bd982afd9dbc4ac71c"
assert (app/"icon.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
