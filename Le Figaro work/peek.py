"""Print the latest assistant text (and tool outputs) of each workflow agent transcript.
python -I peek.py <workflow transcript dir> [n_items] [chars]"""
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
d = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
width = int(sys.argv[3]) if len(sys.argv) > 3 else 600
for path in sorted(glob.glob(os.path.join(d, "agent-*.jsonl"))):
    meta = json.load(open(path[:-6] + ".meta.json", encoding="utf-8"))
    items = []
    for line in open(path, encoding="utf-8", errors="replace"):
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        msg = rec.get("message") or {}
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if block.get("type") == "text" and msg.get("role") == "assistant":
                items.append("TEXT: " + block["text"])
            elif block.get("type") == "tool_result":
                c = block.get("content")
                if isinstance(c, list):
                    c = " ".join(x.get("text", "") for x in c if isinstance(x, dict))
                items.append("OUT: " + str(c))
    print("=" * 30, meta.get("description"), f"({len(items)} items)")
    for it in items[-n:]:
        print(it[:width].replace("\r", ""))
        print("-")
