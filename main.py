"""Just One More Dependency — make.fun entry generator (stdlib only).

Writes one line (<=200 chars, gate limit): the funniest excuse for adding
one more dependency. Plain English, no brands or links. The joke turns
the transitive-dependency bloat every developer knows into a benefit.
"""
import os

ENTRY = "One more dependency? Relax — it only pulls in 214 others, and at that point deleting node_modules counts as cardio, so technically it's a wellness feature."


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 200, len(entry)  # gate limit
    assert entry.strip() == entry and "\n" not in entry
    # Excuse framing plus the concrete bloat punchline must both land.
    assert entry.startswith("One more dependency?")
    assert "214 others" in entry and "node_modules" in entry
    assert entry.endswith("wellness feature.")
    assert "http" not in entry.lower() and "www." not in entry.lower()
    entry.encode("utf-8")  # gate requires UTF-8 text
    return True


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    return path


if __name__ == "__main__":
    main()
