# Viral AI One-Line Jokes
# One original one-line joke, plain text on a single line.
# Revision: a concrete everyday twist instead of the AI-meta ticket joke.
# The AI taking the request literally is the joke, in one line.
import os

TEXT = "I asked the AI to write my out-of-office reply, and it has been on holiday ever since."
LIMIT = 280

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
