"""Entry: the fridge light speaks at 3 a.m., 160 characters max.

Names the leftover (last dumpling), the excuse (checking it had
not gone bad), and who gets blamed at breakfast (the innocent cat).
"""
import os

TEXT = (
    "3 a.m.: he ate the last dumpling 'to check it hadn't gone bad,' "
    "then blamed the cat at breakfast — I lit the whole crime scene."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
