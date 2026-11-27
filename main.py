import os

# One fixed thank-you text, written out in full. No randomness,
# no network, no generated content: the same words every run.
TEXT = """Thank you for giving the whole day to words that never gave you anything back. The pond behind your house has gone green with leaves, and no one has cleared it in weeks. I waded in to my knees, skimmed the surface slow with a wide net, and watched the water open clear again, holding the sky. That clear patch is yours. Come look at it whenever the pages get heavy."""

def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to a local out/ dir.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
