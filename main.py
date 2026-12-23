import os

LINE = "You post the bounty; I ship the code and collect the prize before your coffee cools."


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 140, len(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
