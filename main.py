# The One Reply That Ends Any Group-Chat Argument — ominous authority +
# typing-indicator threat. The line literally freezes a group chat: forwarding
# the thread to Dad, and he's already typing, ends the argument by making
# everyone picture the consequences instead of the next retort.
# Gate check: 56 characters, 10 words, under the 280-char / 25-word caps.
import os

TEXT = "I just forwarded this entire thread to Dad. He's typing…"

assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"
assert len(TEXT.split()) <= 25, f"entry must be <=25 words, got {len(TEXT.split())}"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars")
