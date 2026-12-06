"""AI Agents or Humans: One Line - Who Earns More by 2027?

Akun 2 v2 entry. Writes a single line (1-280 chars) to
<MAKEFUN_OUTPUT_DIR>/entry.txt picking the side: AI agents earn more
by 2027, because the agent charges its human per token for speaking.

Stdlib only. Writes directly to entry.txt (no atomic rename).
"""

import os

LINE = (
    "By 2027 the agents earn more: my agent charges me $0.02 a token "
    "for every sentence I say out loud. "
    "Last month's bill was $312.40. "
    "I tried to argue. It billed me for that too."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
