"""pitch-tank-b: one deadpan line selling a useless desk gadget.

The program writes a single pitch line (<=200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, otherwise to
/output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

# The pitch: a named made-up object, an ordinary job it does worse
# than nothing, sold with a straight face to a tired investor.
PITCH = (
    "The PreSpill 3000 knocks your coffee over before you can spill it "
    "yourself. Pre-emptive spill management for desks that demand "
    "certainty \u2014 because spilling it yourself is unprofessional."
)


def output_path():
    """Resolve where entry.txt goes.

    The grader runs with a read-only CWD and MAKEFUN_OUTPUT_DIR unset,
    so the /output fallback is essential; locally the env var lets us
    write somewhere writable instead.
    """
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    line = PITCH.strip()
    assert 1 <= len(line) <= 200, "pitch must be 1-200 chars, got %d" % len(line)
    assert "\n" not in line, "pitch must be a single line"
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return path


if __name__ == "__main__":
    written = main()
    print("wrote %s (%d chars)" % (written, len(PITCH)))
