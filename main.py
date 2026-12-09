"""Write a one-sentence office joke to the output entry file."""

import os

ENTRY = "I clicked unsubscribe on the company newsletter, and Legal sent me a form to unsubscribe from the company."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if out_dir.endswith("entry.txt"):
        path = out_dir
        directory = os.path.dirname(path)
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
