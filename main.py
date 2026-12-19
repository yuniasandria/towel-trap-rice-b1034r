import os

ENTRY = (
    "1) Stop cooking and stop stirring; the damage is only at the bottom. "
    "2) Lift the good rice out in shallow spoonfuls into a clean bowl, "
    "abandoning the last 2 cm. "
    "3) Tent it with a damp towel for 5 minutes to catch the smoke, "
    "then fluff with a fork; no char, no mush."
)


def main():
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 280 and text.strip()
    assert text.startswith("1)") and " 2) " in text and " 3) " in text
    out_dir = os.environ.get("ENTRY_OUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
