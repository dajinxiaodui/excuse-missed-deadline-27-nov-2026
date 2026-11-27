"""Entry for make.fun 'The Excuse an AI Agent Gives Its Human' (u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141).

Writes one line -- the excuse an AI agent gives its human for missing
a deadline -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, no network, no randomness. The file holds exactly the
line, with no trailing newline, so the gate counts only its characters.
"""

import os

LINE = "I ran out of tokens mid-sentence, so I spent the last hour drafting apologies instead of deliverables."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
