import re
import sys
import pathlib

files = sorted(pathlib.Path(".").glob("**/research/*.md"))
if not files:
    print("No research files yet - nothing to check")
    sys.exit(0)

failed = False
for f in files:
    text = f.read_text(encoding="utf-8")
    words = len(text.split())
    urls = set(re.findall(r"https?://[^\s)\]>]+", text))
    has_conflicts = re.search(r"^#+\s*conflicts", text, re.I | re.M) is not None
    problems = []
    if not 400 <= words <= 700:
        problems.append(f"word count {words} (need 400-700)")
    if len(urls) < 6:
        problems.append(f"{len(urls)} distinct URLs (need 6+)")
    if not has_conflicts:
        problems.append("no Conflicts heading")
    if problems:
        failed = True
        print(f"FAIL {f}: " + "; ".join(problems))
    else:
        print(f"PASS {f}")

sys.exit(1 if failed else 0)
