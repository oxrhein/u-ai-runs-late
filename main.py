"""One Line, One Excuse: The AI Runs Late - make.fun entry.

Writes one line: the funniest excuse an AI assistant can give for being
late to work, kept to one sentence under 140 characters. The excuse is
one concrete absurd scene: an overnight migration moves the assistant
to a Frankfurt server, so it arrives three hours late - and fluent in
German. Machine logic turned into a reason for lateness, with the twist
landing on the last words. One named mechanism (the migration), one named
place (Frankfurt), one exact delay (three hours) — then the kicker.
Stdlib only, no network, deterministic.
"""

import os

# One sentence, 134 characters. The gate (RULES.txt) allows 1-140, so the
# line stays well inside the limit while keeping the twist at the end.
LINE = "I left at 8 a.m. sharp, but an overnight migration moved me to a Frankfurt server, so I arrived three hours late and fluent in German."

# Enforce the gate locally: a line outside 1-140 characters is refused.
assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
assert LINE.count("\n") == 0, "entry must be a single line"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
