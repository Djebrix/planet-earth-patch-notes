import os

TEXT = "Fixed: Wi-Fi now follows you from room to room; known issue: it still vanishes the second you sit down to work."

def main():
    # Gate: entry must be 1-180 chars, validated before writing.
    text = TEXT.strip()
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > 180:
        raise ValueError(f"entry text is {len(text)} chars, over the 180-char limit")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
